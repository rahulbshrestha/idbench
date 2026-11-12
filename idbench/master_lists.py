"""Build the three ground-truth CSVs in data/ground_truth from a raw export of the two Google Sheets.

    estimands.csv    one row per estimand (key ATE, ATT, ...), strategy links as S-code lists
    strategies.csv   one row per strategy (S1-S64), estimand links as keys, assumption counts
    assumptions.csv  one row per (strategy, assumption), with how to violate it in a ground-truth SCM

The raw export is one CSV per sheet tab, laid out as
    <raw>/smoking_cancer_estimands/estimands.csv
    <raw>/strategy_assumptions/{by_code,assumption_detail}.csv
Every estimand-strategy link is checked against both source tabs.

Usage:  python -m idbench.master_lists <raw_dir>
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "ground_truth"
sys.path.insert(0, str(ROOT))
from estimand_items import ESTIMANDS  # noqa: E402  (row, key, group, name, definition)

LINKS = {"Main strategies": "main", "Possible with added assumptions": "added", "Bounds": "bounds"}
BY_CODE_LINKS = [("Main strategy for", "main"), ("Needs added assumptions for", "added"), ("Bounds for", "bounds")]


def _names_in(cell: str, key_by_name: dict) -> list[tuple[str, bool]]:
    """Estimand names in a by_code cell, longest match first so nested names aren't double-counted."""
    taken, found = [False] * len(cell), []
    for n in sorted(key_by_name, key=len, reverse=True):
        for m in re.finditer(re.escape(n), cell):
            if not any(taken[m.start():m.end()]):
                taken[m.start():m.end()] = [True] * (m.end() - m.start())
                found.append((key_by_name[n], cell[m.end():m.end() + 8] == " (local)"))
    return found


def build(raw: Path, out: Path = OUT):
    raw = Path(raw)
    e = pd.read_csv(raw / "smoking_cancer_estimands" / "estimands.csv", dtype=str).fillna("")
    s = pd.read_csv(raw / "strategy_assumptions" / "by_code.csv", dtype=str).fillna("")
    a = pd.read_csv(raw / "strategy_assumptions" / "assumption_detail.csv", dtype=str).fillna("")
    e.insert(0, "key", e["#"].astype(int).map({row: key for row, key, *_ in ESTIMANDS}))
    key_by_name = dict(zip(e.Estimand, e.key))

    # estimands.csv
    links, rows = [], []
    for _, r in e.iterrows():
        out_row = {"key": r.key, "row": int(r["#"]), "group": r.Group, "name": r.Estimand,
                   "causal_question": r["Causal question"], "po_equation": r["Potential outcomes equation"],
                   "scm_equation": r["SCM equation"], "rung": r.Rung, "scale": r.Scale}
        for col, link in LINKS.items():
            codes, local = [], []
            for m in re.finditer(r"\((S\d+)\)\s*([^,]+)", r[col]):
                is_local = m.group(2).strip().endswith("(local)")
                codes.append(m.group(1))
                if is_local:
                    local.append(m.group(1))
                links.append((m.group(1), r.key, link, is_local))
            out_row[f"{link}_strategies"] = ";".join(codes)
            out_row[f"{link}_local"] = ";".join(local)
        out_row["identification_note"] = r["Main strategies"] if "(S" not in r["Main strategies"] else ""
        out_row["notes"] = r.Notes
        rows.append(out_row)
    est = pd.DataFrame(rows)
    L = pd.DataFrame(links, columns=["code", "key", "link", "local"])

    # assumptions.csv
    a["n"] = a.groupby("Code").cumcount() + 1
    asm = pd.DataFrame({
        "id": a.Code + "." + a.n.astype(str), "code": a.Code, "strategy": a.Strategy, "assumption": a.Assumption,
        "status": a.Status, "can_be_falsified": a["Can be falsified?"], "test_or_check": a["Test or check"],
        "how_to_violate": a["How to violate it in the ground-truth SCM"],
        "where_violation_shows": a["Where the violation must show"],
    })

    # strategies.csv
    srows = []
    for _, r in s.iterrows():
        out_row = {"code": r.Code, "number": int(r.Code[1:]), "group": r.Group, "strategy": r.Strategy}
        for col, link in BY_CODE_LINKS:
            sub = L[(L.code == r.Code) & (L.link == link)]
            out_row[f"{link}_for"] = ";".join(sub.key)
            out_row[f"{link}_for_local"] = ";".join(sub[sub.local].key)
            sheet, mine = sorted(_names_in(r[col], key_by_name)), sorted(zip(sub.key, sub.local))
            if sheet != mine:
                raise ValueError(f"{r.Code} {link}: by_code says {sheet}, estimands says {mine}")
        ad = asm[asm.code == r.Code]
        out_row.update({"data_requirements": r["Data requirements"], "holds_by_design": r["Holds by design"],
                        "n_assumptions": len(ad),
                        **{"n_" + st.lower().replace(" ", "_"): int((ad.status == st).sum())
                           for st in ["By design", "Testable", "Untestable"]},
                        "testable_assumptions": r["Testable assumptions"],
                        "untestable_assumptions": r["Untestable assumptions"],
                        "notes": r.Notes, "key_references": r["Key references"]})
        srows.append(out_row)
    strat = pd.DataFrame(srows)

    est.to_csv(out / "estimands.csv", index=False)
    strat.to_csv(out / "strategies.csv", index=False)
    asm.to_csv(out / "assumptions.csv", index=False)
    return est, strat, asm, L


if __name__ == "__main__":
    est, strat, asm, L = build(Path(sys.argv[1]))
    print(f"estimands.csv {est.shape}, strategies.csv {strat.shape}, assumptions.csv {asm.shape}; "
          f"{len(L)} links ({int(L.local.sum())} local), all agree across both source tabs")

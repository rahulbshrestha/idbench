"""Build IDBench entries. Each version folder holds two kinds of CSV:

    data/idbench/<version>/
        <entry_id>.csv    the dataset for one entry (one row per unit)
        idbench.csv       one row per entry. What the model sees: description (the story), columns (one
                          "name: meaning" line per column), causal_question. Hidden: estimand, answer strategy,
                          accepted/failing strategies, true value, and how the entry was made and checked
                          (candidate verdicts, SCM equations, verification) as JSON strings.

A world module defines:
    WORLD, ESTIMAND, QUESTION                  names and the causal question
    variants()          -> (knobs, target)     one item per yielded setting; target = surviving S-code or None
    build_scm(knobs)    -> SCM
    assess(knobs)       -> {code: verdict}     why each strategy works or fails
    describe(knobs, n)  -> str                 story + "## Columns" markdown table (split into two columns)
    estimates(df)       -> {name: (code, fn)}  reference estimators for verification
    truth(scm, n, seed) -> {"value": ..., ...} true estimand from the SCM's potential outcomes
optional: bounds(df) -> (lo, hi), MIN_GAP, N, ITEM_INFO (extra fields stored in the info column),
          diagnostics(df) -> [{check, strategy, assumption_id, value, rule, violated, expected}]  data checks that
          must come out as expected; an estimates() entry may carry a third element "info" (reported, not required
          to miss)

Usage:  python -m idbench.build --version v1
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

from . import catalog, logs
from .estimators import bootstrap_se
from .worlds import bp_monitoring, cardiac_rehab, cgm_coverage, tutoring

VERSIONS = {"v0": {"worlds": [tutoring], "ids": "world"},       # prototype: knob sweep of one world
            "v1": {"worlds": [cardiac_rehab, bp_monitoring, cgm_coverage], "ids": "sequential"}}
ROOT = Path(__file__).resolve().parent.parent
TRUTH_N = 1_000_000  # superpopulation size for the true estimand
Z = 3.0  # target must land within Z bootstrap SEs of the truth; decoys must miss by more than Z SEs and MIN_GAP
TYPICAL, MAX_DRAWS = 2.0, 20  # v1+: redraw the dataset until the target estimate is within TYPICAL SEs


def verify(world, df, target, truth_value):
    min_gap = getattr(world, "MIN_GAP", 1.0)
    checks, ok = [], True
    for name, spec in world.estimates(df).items():
        code, fn, *flags = spec
        value = float(fn(df))
        se = bootstrap_se(fn, df)
        err = value - truth_value
        is_target = code is not None and code == target
        role = "info" if "info" in flags else ("target" if is_target else "decoy")
        passed = (True if role == "info" else
                  abs(err) <= Z * se if is_target else abs(err) > max(Z * se, min_gap))
        ok &= passed
        checks.append({"estimator": name, "strategy": code, "estimate": round(value, 3), "se": round(se, 3),
                       "error": round(err, 3), "role": role, "passed": bool(passed)})
    for c in (world.diagnostics(df) if hasattr(world, "diagnostics") else []):
        c = {**c, "violated": bool(c["violated"]), "role": "data check"}
        c["passed"] = c["violated"] == c["expected"]
        ok &= c["passed"]
        checks.append(c)
    if hasattr(world, "bounds"):
        lo, hi = world.bounds(df)
        inside = lo <= truth_value <= hi
        ok &= inside
        checks.append({"estimator": "worst-case bounds", "strategy": "S63", "bounds": [round(lo, 3), round(hi, 3)],
                       "role": "bounds", "passed": bool(inside)})
    return checks, ok


def build(version="v1", seed=2026):
    cfg = VERSIONS[version]
    out_root = ROOT / "data" / "idbench" / version
    out_root.mkdir(parents=True, exist_ok=True)
    rows, counter = [], 0
    for world in cfg["worlds"]:
        n = getattr(world, "N", 5000)
        for i, (knobs, target) in enumerate(world.variants(), start=1):
            counter += 1
            # neutral ids: no knob or answer leaks into the name
            item_id = f"{world.WORLD}_{i:02d}" if cfg["ids"] == "world" else f"idb_{counter:04d}"
            scm = world.build_scm(knobs)
            base_seed = seed * 1000 + counter if cfg["ids"] == "sequential" else seed * 1000 + i
            truth_pop = world.truth(scm, TRUTH_N, base_seed + 500_000)
            # Redraw a dataset whose target estimate is far from the truth by chance (e.g. a randomization
            # imbalance), so the correct method lands near the true value. v0 keeps its original single draw.
            for attempt in range(1, (MAX_DRAWS if cfg["ids"] == "sequential" else 1) + 1):
                item_seed = base_seed + 1_000_000 * (attempt - 1)
                data = scm.release(scm.sample(n, item_seed), getattr(world, "ID_COLUMN", "unit_id"))
                checks, verified = verify(world, data, target, truth_pop["value"])
                tgt = [c for c in checks if c["role"] == "target"]
                if verified and (not tgt or all(abs(c["error"]) <= TYPICAL * c["se"] for c in tgt)):
                    break
            truth_sample = world.truth(scm, n, item_seed)

            verdicts = world.assess(knobs)
            listed = catalog.candidates(world.ESTIMAND)
            story, columns = split_description(world.describe(knobs, n))
            undocumented = set(data.columns) - set(columns)
            if undocumented:
                raise ValueError(f"{item_id}: columns missing from the description: {sorted(undocumented)}")
            dataset_file = f"{item_id}.csv"
            data.to_csv(out_root / dataset_file, index=False)
            rows.append({
                # what the model sees
                "entry_id": item_id, "dataset_file": dataset_file, "n_rows": len(data),
                "n_variables": data.shape[1] - 1, "description": story,
                "columns": "\n".join(f"{c}: {columns[c]}" for c in data.columns),
                "causal_question": world.QUESTION,
                # hidden answer
                "estimand": world.ESTIMAND, "estimand_name": catalog.estimand(world.ESTIMAND)["name"],
                "identification": "point" if target else "bounds_only",
                "answer_strategy": target or "",
                "answer_strategy_name": catalog.strategy(target)["strategy"] if target else "",
                "accepted_strategies": ";".join(sorted(c for c, a in verdicts.items()
                                                        if a["verdict"] in ("valid", "equivalent"))),
                "failing_strategies": ";".join(c for c, a in verdicts.items() if a["verdict"] == "fails"),
                "true_value": round(truth_pop["value"], 3),
                "true_value_in_sample": round(truth_sample["value"], 3),
                "other_true_values": json.dumps({k: round(v, 3) for k, v in truth_pop.items() if k != "value"}),
                # how the entry was made and checked
                "world": world.WORLD, "knobs": json.dumps(knobs), "info": json.dumps(getattr(world, "ITEM_INFO", {})),
                "candidate_verdicts": json.dumps({c: {**listed.get(c, {"link": f"not listed for {world.ESTIMAND}"}),
                                                      **a} for c, a in verdicts.items()}, ensure_ascii=False),
                "scm": json.dumps(scm.describe(), ensure_ascii=False),
                "seed": item_seed, "dataset_draws": attempt,
                "verified": bool(verified), "verification": json.dumps(checks, ensure_ascii=False),
            })
    meta = pd.DataFrame(rows)
    meta.to_csv(out_root / "idbench.csv", index=False)
    return meta, out_root


def split_description(md: str) -> tuple[str, dict]:
    """Split a world's description into the story and a {column: meaning} dict from its '## Columns' table."""
    story, _, table = md.partition("## Columns")
    columns = {}
    for line in table.strip().splitlines()[2:]:  # skip the header and separator rows
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        columns[cells[0]] = cells[1]
    return story.strip(), columns


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--version", default="v1", choices=list(VERSIONS))
    a = p.parse_args()
    logs.start(f"build_{a.version}", outputs=str(ROOT / "data" / "idbench" / a.version))
    meta, out = build(a.version)
    logs.note(entries=len(meta), verified=int(meta.verified.sum()))
    for _, r in meta.iterrows():
        print(f"\n{r.entry_id}  {r.dataset_file}  {r.n_variables} variables  estimand={r.estimand}  "
              f"answer={r.answer_strategy or 'none'}  true={r.true_value}  verified={r.verified}")
        for c in json.loads(r.verification):
            mark = "✓" if c["passed"] else "✗ FAIL"
            if c["role"] == "data check":
                print(f"   {mark} [data check] {c['check']:<55} {c['assumption_id']:<12} value={c['value']}  "
                      f"{'violated' if c['violated'] else 'holds'} (expected {'violated' if c['expected'] else 'holds'})")
            elif "bounds" in c:
                print(f"   {mark} {c['estimator']:<50} {c['bounds']}")
            else:
                print(f"   {mark} {c['estimator']:<50} [{c['strategy'] or '-':>4} {c['role']:<6}] "
                      f"est={c['estimate']:8.2f}  err={c['error']:+7.2f}  se={c['se']:.2f}")


if __name__ == "__main__":
    main()

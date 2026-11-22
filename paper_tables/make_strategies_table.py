"""Build the multi-page LaTeX strategy catalogue table from data/ground_truth/strategies_final.csv.

    python paper_tables/make_strategies_table.py   ->  paper_tables/strategies_table.tex

Only the 38 point-identification strategies used in IDBench. Each page is a table* float ([p], own page); pages after
the first reuse the table number ("continued"). Rows are packed into pages by an estimate of their printed height, so
no page overflows. Base LaTeX plus booktabs only.
"""
import math
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
import sys
sys.path.insert(0, str(ROOT))
from idbench.det.common import POINT_STRATEGIES  # noqa: E402

PS = POINT_STRATEGIES.split() if isinstance(POINT_STRATEGIES, str) else list(POINT_STRATEGIES)
COLS = [("strategy", "Strategy", 0.10), ("data_requirements", "Data requirements", 0.16),
        ("holds_by_design", "Holds by design", 0.10), ("testable_assumptions", "Testable assumptions", 0.14),
        ("untestable_assumptions", "Untestable assumptions", 0.25), ("notes", "Notes", 0.14)]
CHARS_PER_TEXTWIDTH = 125   # \scriptsize, conservative
LINES_PER_PAGE = 58         # body lines available after caption and header, conservative

UNI = {"œ": r"\oe{}", "—": "--", "†": r"$^{\dagger}$", "′": "$'$", "≥": r"$\geq$", "≤": r"$\leq$",
       "⫫": r"$\perp\!\!\!\perp$", "→": r"$\rightarrow$", "×": r"$\times$", "–": "--"}


def esc(s: str) -> str:
    s = s.replace("\\", r"\textbackslash{}")
    for a, b in [("&", r"\&"), ("%", r"\%"), ("_", r"\_"), ("#", r"\#"), ("$", r"\$"), ("{", r"\{"), ("}", r"\}"),
                 ("^", r"\^{}"), ("~", r"\~{}")]:
        s = s.replace(a, b)
    for a, b in UNI.items():
        s = s.replace(a, b)
    return s


def cell(text: str) -> tuple[str, int]:
    """LaTeX cell and its estimated height in lines."""
    text = text.strip()
    if not text or text in ("—", "-"):
        return "--", 1
    items = [l.strip() for l in text.split("\n") if l.strip()]
    return ("\\newline ".join(("\\textbullet~" + esc(l[1:].strip())) if l.startswith("•") else esc(l)
                              for l in items), None)


def height(text: str, width: float) -> int:
    per = max(int(width * CHARS_PER_TEXTWIDTH), 10)
    items = [l.strip() for l in text.strip().split("\n") if l.strip()] or ["-"]
    return sum(math.ceil((len(l) + 2) / per) for l in items)


S = pd.read_csv(ROOT / "data/ground_truth/strategies_final.csv", dtype=str).fillna("").set_index("code").loc[PS]

rows = []  # (group, latex_row, lines)
for code, r in S.iterrows():
    cells, h = [], 1
    for key, _, w in COLS:
        txt = f"{r['strategy']} ({code})" if key == "strategy" else r[key]
        cells.append(esc(txt) if key == "strategy" else cell(txt)[0])
        h = max(h, height(txt, w))
    rows.append((r["group"], " & ".join(cells) + r" \\", h + 1))

colspec = "@{}" + "".join(f"p{{{w:.2f}\\textwidth}}" for _, _, w in COLS) + "@{}"
header = " & ".join(f"\\textbf{{{t}}}" for _, t, _ in COLS) + r" \\"
CAPTION = (r"Identification strategies in IDBench. For each strategy we list the data it requires, the assumptions "
           r"that hold by design, and its testable and untestable assumptions. Assumptions marked $^{\dagger}$ are "
           r"untestable overall, but a test can reveal a violation; passing the test does not prove the assumption.")

pages, cur, used, last_group = [], [], 0, None
for g, row, h in rows:
    need = h + (2 if g != last_group else 0)
    if cur and used + need > LINES_PER_PAGE:
        pages.append(cur)
        cur, used, last_group = [], 0, None
        need = h + 2
    if g != last_group:
        cur.append(("group", g))
        last_group = g
    cur.append(("row", row))
    used += need
pages.append(cur)

out = []
for i, page in enumerate(pages):
    out.append(r"\begin{table*}[p]")
    out.append(r"\centering")
    if i == 0:
        out.append(f"\\caption{{{CAPTION}}}")
        out.append(r"\label{tab:strategies}")
    else:
        out.append(r"\addtocounter{table}{-1}")
        out.append(r"\caption{Identification strategies in IDBench (continued).}")
    out += [r"\scriptsize", r"\setlength{\tabcolsep}{2.5pt}", r"\renewcommand{\arraystretch}{1.1}",
            f"\\begin{{tabular}}{{{colspec}}}", r"\toprule", header, r"\midrule"]
    first = True
    for kind, v in page:
        if kind == "group":
            if not first:
                out.append(r"\midrule")
            out.append(f"\\multicolumn{{{len(COLS)}}}{{@{{}}l}}{{\\textit{{{esc(v)}}}}} \\\\")
        else:
            out.append(v)
            out.append(r"\addlinespace")
        first = False
    if out[-1] == r"\addlinespace":
        out.pop()
    out += [r"\bottomrule", r"\end{tabular}", r"\end{table*}", ""]

(ROOT / "paper_tables" / "strategies_table.tex").write_text("\n".join(out))
print(f"{len(rows)} strategies on {len(pages)} pages:",
      [sum(1 for k, _ in p if k == "row") for p in pages])

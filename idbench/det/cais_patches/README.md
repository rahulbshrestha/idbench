# CAIS patch used in the IDBench runs

`idbench-routing-fixes.patch` applies to causalNLP/causal-agent at commit `182bda0`
(`git apply idbench-routing-fixes.patch`). Runs tagged `patched` used it (via `PYTHONPATH`).

- Registry routing:
  - registry feature names are filled from the typed contract;
  - unassessed candidates carry their full assumption count;
  - bounds strategies are used only as a last resort;
  - estimand cells are parsed correctly, implemented routes are preferred, and `wald_ratio` maps to IV;
  - ties fall back to decision tree v2.
- Estimand step: 17 estimand codes, mapped to registry E-ids.
- Not identified / unsupported outcomes: first-stage F and overlap checks; candidates with evidence against are dropped.
- Output: `valid_strategies`, `chosen_strategy` and `excluded_strategies`.
- Also included: the two local edits from the CauSciBench clone (cleaning fallback, no temperature for gpt-5).

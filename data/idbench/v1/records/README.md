# World records (v1)

There is one file per world. Each record has five parts:

1. the estimand that works
2. the strategies that work
3. the strategies that fail
4. the violations that were injected, and how
5. the underlying SCM

| Entry | World | Estimand | Truth | Works | Fails |
|---|---|---|---|---|---|
| [idb_0001](idb_0001_cardiac_rehab.md) | cardiac_rehab | PER_PROTOCOL | 100.717 m | S48 | S26, S1, S7, naive PP, as-treated |
| [idb_0002](idb_0002_bp_monitoring.md) | bp_monitoring | ATE | −8.009 mmHg | S7 | S1, S18, S19, S14, S63, naive; S12/S13/S15/S32/S39/S64 have no data |
| [idb_0003](idb_0003_cgm_coverage.md) | cgm_coverage | LATE (switchers) | −0.787 | S37 | S16 ×2, S34 ×2, S7 ×2 |

The source of truth is `idbench/worlds/<world>.py` (`build_scm`, `assess`, `estimates`, `diagnostics`). The verified numbers come from `idbench.csv` (column `verification`).

**When a world changes, update its record.**

Low-income households encouraged to apply for free home weatherization. The data contain 8,000 rows.

`hh_size` and `owner` were recorded at enrolment. Treatment had two stages: `applied` at the start, then `audit_score` was measured, then `weatherized`. Units were assigned by lottery (`arm`) either to a strategy (give `applied`; then give `weatherized` only if `audit_score` is below 55.2) or to no treatment at either stage. Staff could depart from the strategy at stage 2 based on how the household was doing.

A single adjustment set must either adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 confounded); and the rule itself depends on `audit_score`. `audit_score` is changed by `applied` and also drives `weatherized`.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `arm` | encouraged to apply (1 = yes) |
| `applied` | applied for weatherization (1 = yes) |
| `audit_score` | energy audit score |
| `weatherized` | home weatherized (1 = yes) |
| `kwh` | monthly energy use, kWh |

## Question

What would be the average monthly energy use if every household had "applied for weatherization" and then had "home weatherized" only when energy audit score was below 55.2, compared with no household ever having either?

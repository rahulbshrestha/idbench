A youth training programme with classroom training followed by an on-the-job internship. The data contain 8,000 rows.

`age` and `female` were recorded at enrolment. Treatment had two stages: `classroom` at the start, then `skills` was measured, then `internship`. Units were assigned by lottery (`arm`) either to a strategy (give `classroom`; then give `internship` only if `skills` is below 66.5) or to no treatment at either stage. Staff could depart from the strategy at stage 2 based on how the young adult was doing.

A single adjustment set must either adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 confounded); and the rule itself depends on `skills`. `skills` is changed by `classroom` and also drives `internship`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `arm` | randomized arm (1 = programme, 0 = control) |
| `classroom` | completed classroom training (1 = yes) |
| `skills` | skills test after classroom training |
| `internship` | completed an internship (1 = yes) |
| `wage` | monthly wage, $10s |

## Question

What would be the average monthly wage if every young adult had "completed classroom training" and then had "completed an internship" only when skills test after classroom training was below 66.5, compared with no young adult ever having either?

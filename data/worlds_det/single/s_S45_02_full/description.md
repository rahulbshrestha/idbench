A youth training programme with classroom training followed by an on-the-job internship. The data contain 8,000 rows.

`age` and `female` were recorded at enrolment. Treatment had two stages: `classroom` at the start, then `skills` was measured, then `internship`. Both stages were decided by the young adults and the staff working with them, based on `age`, `female` and, at stage 2, on `skills`.

No strategy was assigned at random; both stages were chosen by the people involved. `skills` is changed by `classroom` and also drives `internship`. Neither stage was randomized: `classroom` depends on `age`, and `internship` was given more often when `skills` was low. A single adjustment set must either adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 confounded); and the rule itself depends on `skills`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `classroom` | completed classroom training (1 = yes) |
| `skills` | skills test after classroom training |
| `internship` | completed an internship (1 = yes) |
| `wage` | monthly wage, $10s |

## Question

What would be the average monthly wage if every young adult had "completed classroom training" and then had "completed an internship" only when skills test after classroom training was below 70.5, compared with no young adult ever having either?

Unemployment-insurance claimants who could receive job-search assistance and later training. The data contain 8,000 rows.

`age` and `female` were recorded at enrolment. Treatment had two stages: `assistance` at the start, then `search_hours` was measured, then `training`. Both stages were decided by the job seekers and the staff working with them, based on `age`, `female` and, at stage 2, on `search_hours`.

Neither stage was randomized: `assistance` depends on `age`, and `training` was given more often when `search_hours` was low. `search_hours` is changed by `assistance` and also drives `training`. No strategy was assigned at random; both stages were chosen by the people involved. A single adjustment set must either adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 confounded); and the rule itself depends on `search_hours`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `assistance` | received job-search assistance (1 = yes) |
| `search_hours` | search hours per week after 3 months |
| `training` | entered training (1 = yes) |
| `earnings` | quarterly earnings, $100s |

## Question

What would be the average quarterly earnings if every job seeker had "received job-search assistance" and then had "entered training" only when search hours per week after 3 months was below 21.1, compared with no job seeker ever having either?

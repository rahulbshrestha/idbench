Unemployment-insurance claimants who could receive job-search assistance and later training. The data contain 8,000 rows.

`age` and `female` were recorded at enrolment. Treatment had two stages: `assistance` at the start, then `search_hours` was measured, then `training`. Both stages were decided by the job seekers and the staff working with them, based on `age`, `female` and, at stage 2, on `search_hours`.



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

What would be the average quarterly earnings if every job seeker had "received job-search assistance" and then had "entered training" only when search hours per week after 3 months was below 22.1, compared with no job seeker ever having either?

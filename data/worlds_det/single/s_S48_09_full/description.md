Job applicants who were offered industrial factory jobs or entrepreneurship support. The data contain 8,000 rows.

`age` and `female` were recorded at enrolment. Treatment had two stages: `took_job` at the start, then `health_6m` was measured, then `stayed`. Units were assigned by lottery (`arm`) either to a strategy (give `took_job`; then give `stayed` only if `health_6m` is below 53.0) or to no treatment at either stage. Staff could depart from the strategy at stage 2 based on how the applicant was doing.

`health_6m` is changed by `took_job` and also drives `stayed`. A single adjustment set must either adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 confounded); and the rule itself depends on `health_6m`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `arm` | randomized arm (1 = job offer, 0 = control) |
| `took_job` | took the factory job (1 = yes) |
| `health_6m` | health score after 6 months |
| `stayed` | still in the job after a year (1 = yes) |
| `income` | monthly income, $ |

## Question

What would be the average monthly income if every applicant had "took the factory job" and then had "still in the job after a year" only when health score after 6 months was below 53.0, compared with no applicant ever having either?

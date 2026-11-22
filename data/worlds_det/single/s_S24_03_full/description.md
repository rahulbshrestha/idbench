Call-centre employees at a travel agency, some of whom were allowed to work from home. The data contain 6,000 rows.

`tenure`, `married`, `commute`, `prior_wage`, `union`, `children`, `region_unemp`, `months_unemp` and `experience` were recorded at baseline, before `wfh`. `won_wfh` records whether the employee won the work-from-home lottery among volunteers. It was determined by chance. `wfh` was chosen by the employees and the staff working with them; the choice took account of `tenure`, `married`, `prior_wage`, `union`, `children` and `won_wfh`. The choice also depended on the employee's diligence, which was not recorded. `job_satisfaction` was recorded at the follow-up, at the same time as `calls`. Apart from its effect on `wfh`, `won_wfh` has no effect on `calls`.



## Variables

| Column | Meaning |
|---|---|
| `tenure` | months at the firm |
| `married` | married (1 = yes) |
| `commute` | commute, minutes |
| `prior_wage` | hourly wage at the last job, $ |
| `union` | union member before baseline (1 = yes) |
| `children` | number of children |
| `region_unemp` | regional unemployment rate, % |
| `months_unemp` | months unemployed before baseline |
| `experience` | years of work experience |
| `won_wfh` | won the work-from-home lottery among volunteers (1 = yes) |
| `wfh` | worked from home (1 = yes) |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `calls` | calls handled per week |

## Question

By how much does working from home shift the 75th percentile of calls handled per week, comparing everyone receiving it with no one receiving it?

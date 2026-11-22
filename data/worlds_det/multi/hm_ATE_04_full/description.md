Call-centre employees at a travel agency, some of whom were allowed to work from home. The data contain 1,500 rows.

`tenure`, `married`, `commute`, `prior_wage`, `union`, `experience`, `months_unemp`, `children` and `region_unemp` were recorded at baseline, before `wfh`. `rating_q1` and `rating_q2` are two separate, imperfect measurements of the employee's diligence, which itself is not recorded. `won_wfh` records whether the employee won the work-from-home lottery among volunteers. It was determined by chance. `wfh` was chosen by the employees and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `calls_before` is the same outcome as `calls`, measured once earlier; employees learned their `wfh` status before it was measured. `job_satisfaction` comes from the follow-up survey. Apart from its effect on `wfh`, `won_wfh` has no effect on `calls`. No employee is less likely to take `wfh` because of `won_wfh`. `wfh` has the same effect on `calls` for every employee. Without `wfh`, the change from `calls_before` to `calls` would on average have been the same for employees that took `wfh` as for comparable employees that did not.

`rating_q1`, the proxy meant to stand in for treatment selection, changes `calls` directly. `calls_before` was measured after `wfh` was known, and treated employees had already responded.

## Variables

| Column | Meaning |
|---|---|
| `tenure` | months at the firm |
| `married` | married (1 = yes) |
| `commute` | commute, minutes |
| `prior_wage` | hourly wage at the last job, $ |
| `union` | union member before baseline (1 = yes) |
| `experience` | years of work experience |
| `months_unemp` | months unemployed before baseline |
| `children` | number of children |
| `region_unemp` | regional unemployment rate, % |
| `rating_q1` | performance rating, quarter 1 |
| `rating_q2` | performance rating, quarter 2 |
| `won_wfh` | won the work-from-home lottery among volunteers (1 = yes) |
| `wfh` | worked from home (1 = yes) |
| `calls_before` | calls handled per week before |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `calls` | calls handled per week |

## Question

What is the average effect of working from home on calls handled per week across all employees?

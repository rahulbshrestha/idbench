Call-centre employees at a travel agency, some of whom were allowed to work from home. The data contain 1,500 rows.

`tenure`, `married`, `commute`, `months_unemp`, `prior_wage`, `experience`, `children`, `region_unemp` and `union` were recorded at baseline, before `wfh`. `rating_q1` and `rating_q2` are two separate, imperfect measurements of the employee's diligence, which itself is not recorded. `won_wfh` records whether the employee won the work-from-home lottery among volunteers. It was determined by chance. `wfh` was chosen by the employees and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the employee's diligence, which was not recorded. `calls_before` is the same outcome as `calls`, measured once earlier; employees learned their `wfh` status before it was measured. `job_satisfaction` comes from the follow-up survey. No employee is less likely to take `wfh` because of `won_wfh`. `rating_q1` and `rating_q2` have no effect on `calls` themselves.

`won_wfh` changes `calls` directly, whether or not the employee takes `wfh`. The effect differs between the kinds of employees that take `wfh` and those that do not, so the effect on the treated does not extend to the rest. The effect differs across employees (it varies with `married`), so the complier effect is not the population effect. `calls_before` was measured after `wfh` was known, and treated employees had already responded. `won_wfh` affects `calls` but not `calls_before`, and it also drives `wfh`: the outcome changed differently for treated and untreated employees.

## Variables

| Column | Meaning |
|---|---|
| `tenure` | months at the firm |
| `married` | married (1 = yes) |
| `commute` | commute, minutes |
| `months_unemp` | months unemployed before baseline |
| `prior_wage` | hourly wage at the last job, $ |
| `experience` | years of work experience |
| `children` | number of children |
| `region_unemp` | regional unemployment rate, % |
| `union` | union member before baseline (1 = yes) |
| `rating_q1` | performance rating, quarter 1 |
| `rating_q2` | performance rating, quarter 2 |
| `won_wfh` | won the work-from-home lottery among volunteers (1 = yes) |
| `wfh` | worked from home (1 = yes) |
| `calls_before` | calls handled per week before |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `calls` | calls handled per week |

## Question

What is the average effect of working from home on calls handled per week across all employees?

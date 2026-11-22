Call-centre employees at a travel agency, some of whom were allowed to work from home. The data contain 1,500 rows.

`tenure`, `married`, `commute`, `region_unemp`, `prior_wage`, `children`, `months_unemp`, `union` and `experience` were recorded at baseline, before `wfh`. `won_wfh` records whether the employee won the work-from-home lottery among volunteers. It was determined by chance. `wfh` was chosen by the employees and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the employee's diligence, which was not recorded. `job_satisfaction` comes from the follow-up survey. No employee is less likely to take `wfh` because of `won_wfh`.

`won_wfh` changes `calls` directly, whether or not the employee takes `wfh`.

## Variables

| Column | Meaning |
|---|---|
| `tenure` | months at the firm |
| `married` | married (1 = yes) |
| `commute` | commute, minutes |
| `region_unemp` | regional unemployment rate, % |
| `prior_wage` | hourly wage at the last job, $ |
| `children` | number of children |
| `months_unemp` | months unemployed before baseline |
| `union` | union member before baseline (1 = yes) |
| `experience` | years of work experience |
| `won_wfh` | won the work-from-home lottery among volunteers (1 = yes) |
| `wfh` | worked from home (1 = yes) |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `calls` | calls handled per week |

## Question

What is the average effect of working from home on calls handled per week among the employees who would receive the treatment (working from home) if they win the work-from-home lottery, and would not receive it otherwise?

Call-centre employees at a travel agency, some of whom were allowed to work from home. The data contain 6,000 rows.

`tenure`, `married`, `commute`, `union` and `experience` were recorded at baseline, before `wfh`. `rating_q1` and `rating_q2` are two separate, imperfect measurements of the employee's diligence, which itself is not recorded. `won_wfh` records whether the employee won the work-from-home lottery among volunteers. It was determined by chance. `wfh` was chosen by the employees and the staff working with them; the choice took account of `tenure`, `married` and `union`. The choice also depended on the employee's diligence, which was not recorded. `job_satisfaction` was recorded at the follow-up, at the same time as `calls`. Apart from its effect on `wfh`, `won_wfh` has no effect on `calls`. No employee is less likely to take `wfh` because of `won_wfh`.



## Variables

| Column | Meaning |
|---|---|
| `tenure` | months at the firm |
| `married` | married (1 = yes) |
| `commute` | commute, minutes |
| `union` | union member before baseline (1 = yes) |
| `experience` | years of work experience |
| `rating_q1` | performance rating, quarter 1 |
| `rating_q2` | performance rating, quarter 2 |
| `won_wfh` | won the work-from-home lottery among volunteers (1 = yes) |
| `wfh` | worked from home (1 = yes) |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `calls` | calls handled per week |

## Question

What is the average effect of working from home on calls handled per week among the employees who actually received it?

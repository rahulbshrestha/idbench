Temporary workers hired for a one-day data-entry job, some of whom received an unexpected gift. The data contain 6,000 rows.

`age`, `female`, `experience`, `prior_wage`, `region_unemp`, `children`, `married`, `union` and `months_unemp` were recorded at baseline, before `gift`. `gift` was chosen by the workers and the staff working with them; the choice took account of `age`, `female`, `prior_wage`, `region_unemp` and `children`. The choice also depended on the worker's reciprocity, which was not recorded. `output_hour1` is the same outcome as `output`, measured once earlier; it was measured before `gift` began. `job_satisfaction` was recorded at the follow-up, at the same time as `output`. `gift` has the same effect on `output` for every worker. Without `gift`, the change from `output_hour1` to `output` would on average have been the same for workers that took `gift` as for comparable workers that did not.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `experience` | months of similar work |
| `prior_wage` | hourly wage at the last job, $ |
| `region_unemp` | regional unemployment rate, % |
| `children` | number of children |
| `married` | married (1 = yes) |
| `union` | union member before baseline (1 = yes) |
| `months_unemp` | months unemployed before baseline |
| `gift` | received a gift with the wage (1 = yes) |
| `output_hour1` | entries in the first hour |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `output` | entries per hour |

## Question

What is the average effect of receiving a gift with the wage on entries per hour across all workers?

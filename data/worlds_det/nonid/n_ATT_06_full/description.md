Temporary workers hired for a one-day data-entry job, some of whom received an unexpected gift. The data contain 6,000 rows.

`age`, `female`, `experience`, `months_unemp`, `prior_wage`, `union`, `region_unemp` and `married` were recorded at baseline, before `gift`. `gift` was chosen by the workers and the staff working with them; the choice took account of `age`, `female`, `months_unemp`, `prior_wage` and `union`. The choice also depended on the worker's reciprocity, which was not recorded. `output_hour1` is the same outcome as `output`, measured once earlier; it was measured before `gift` began. `job_satisfaction` was recorded at the follow-up, at the same time as `output`.

The worker's reciprocity, which was not recorded, matters more for `output` than it did for `output_hour1`, and workers where the worker's reciprocity is higher take `gift` more often: treated workers were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `experience` | months of similar work |
| `months_unemp` | months unemployed before baseline |
| `prior_wage` | hourly wage at the last job, $ |
| `union` | union member before baseline (1 = yes) |
| `region_unemp` | regional unemployment rate, % |
| `married` | married (1 = yes) |
| `gift` | received a gift with the wage (1 = yes) |
| `output_hour1` | entries in the first hour |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `output` | entries per hour |

## Question

What is the average effect of receiving a gift with the wage on entries per hour among the workers who actually received it?

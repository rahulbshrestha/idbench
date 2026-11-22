Temporary workers hired for a one-day data-entry job, some of whom received an unexpected gift. The data contain 1,500 rows.

`age`, `female`, `experience`, `region_unemp`, `months_unemp` and `prior_wage` were recorded at baseline, before `gift`. `gift` was assigned by a computer-generated lottery. `output_hour1` is the same outcome as `output`, measured once earlier; workers learned their `gift` status before it was measured. `job_satisfaction` comes from the follow-up survey. Without `gift`, the change from `output_hour1` to `output` would on average have been the same for workers that took `gift` as for comparable workers that did not.

`output_hour1` was measured after `gift` was known, and treated workers had already responded. The effect differs between the kinds of workers that take `gift` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `experience` | months of similar work |
| `region_unemp` | regional unemployment rate, % |
| `months_unemp` | months unemployed before baseline |
| `prior_wage` | hourly wage at the last job, $ |
| `gift` | received a gift with the wage (1 = yes) |
| `output_hour1` | entries in the first hour |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `output` | entries per hour |

## Question

What is the average effect of receiving a gift with the wage on entries per hour across all workers?

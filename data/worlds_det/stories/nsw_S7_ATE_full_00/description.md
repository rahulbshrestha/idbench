# nsw_S7_ATE_full_00

A supported-work job programme for disadvantaged workers, with a comparison sample from a national survey. The data contain 6,000 rows.

`age`, `black`, `school_years`, `union`, `region_unemp`, `prior_wage`, `married` and `children` were recorded at baseline, before `trained`. `trained` was chosen by the workers and the staff working with them; the choice took account of `age`, `black`, `union`, `region_unemp` and `prior_wage`. `earn_before` is the same outcome as `earnings`, measured once earlier; workers learned their `trained` status before it was measured. `job_satisfaction` was recorded at the follow-up, at the same time as `earnings`.

The effect differs between the kinds of workers that take `trained` and those that do not, so the effect on the treated does not extend to the rest. `earn_before` was measured after `trained` was known, and treated workers had already responded. Treatment was not randomized: `trained` was chosen by the people involved; it depends on `age`, `black`, `union`, `region_unemp` and `prior_wage`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `school_years` | years of schooling |
| `union` | union member before baseline (1 = yes) |
| `region_unemp` | regional unemployment rate, % |
| `prior_wage` | hourly wage at the last job, $ |
| `married` | married (1 = yes) |
| `children` | number of children |
| `trained` | joined the supported-work programme (1 = yes) |
| `earn_before` | earnings in the year before |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `earnings` | earnings two years later, $100s |

## Question

What is the average effect of `trained` on `earnings` across all workers?

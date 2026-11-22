A supported-work job programme for disadvantaged workers, with a comparison sample from a national survey. The data contain 6,000 rows.

`age`, `black`, `school_years`, `union`, `married`, `months_unemp`, `region_unemp` and `prior_wage` were recorded at baseline, before `trained`. The data combine two groups (`in_experiment`): a trial (`in_experiment` = 1), in which `trained` was assigned by lottery and `earnings` was recorded, and a second population (`in_experiment` = 0) for which only baseline measurements are available. The question concerns the second population. `earn_before` is the same outcome as `earnings`, measured once earlier; workers learned their `trained` status before it was measured. `job_satisfaction` was recorded at the follow-up, at the same time as `earnings`. Without `trained`, the change from `earn_before` to `earnings` would on average have been the same for workers that took `trained` as for comparable workers that did not.

`earn_before` was measured after `trained` was known, and treated workers had already responded. The effect differs between the kinds of workers that take `trained` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `school_years` | years of schooling |
| `union` | union member before baseline (1 = yes) |
| `married` | married (1 = yes) |
| `months_unemp` | months unemployed before baseline |
| `region_unemp` | regional unemployment rate, % |
| `prior_wage` | hourly wage at the last job, $ |
| `trained` | joined the supported-work programme (1 = yes) |
| `earn_before` | earnings in the year before |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `earnings` | earnings two years later, $100s |
| `in_experiment` | in the experiment (1) or the national survey (0) |

## Question

What is the average effect of joining the supported-work programme on earnings two years later across all workers in the second population (the workers who were not in the trial)?

A supported-work job programme for disadvantaged workers, with a comparison sample from a national survey. The data contain 1,500 rows.

`age`, `black`, `school_years`, `region_unemp`, `married`, `months_unemp`, `experience`, `children`, `prior_wage` and `union` were recorded at baseline, before `trained`. The data combine a trial (`in_experiment` = 1), in which `trained` was assigned by lottery, and an observational sample (`in_experiment` = 0), in which workers chose `trained` themselves. `employed` is recorded as yes or no in both. `job_satisfaction` comes from the follow-up survey. `trained` has the same effect on `employed` for every worker.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `school_years` | years of schooling |
| `region_unemp` | regional unemployment rate, % |
| `married` | married (1 = yes) |
| `months_unemp` | months unemployed before baseline |
| `experience` | years of work experience |
| `children` | number of children |
| `prior_wage` | hourly wage at the last job, $ |
| `union` | union member before baseline (1 = yes) |
| `trained` | joined the supported-work programme (1 = yes) |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `employed` | employed two years later (1 = yes) |
| `in_experiment` | in the randomized experiment (1) or the national survey (0) |

## Question

Among workers in the observational sample who chose the treatment (joining the supported-work programme) and for whom "employed two years later" was yes, what is the probability that it would have been no without the treatment?

A job-search workshop for recently unemployed adults, with follow-up surveys on mental health. The data contain 6,000 rows.

`age`, `female`, `hardship`, `months_unemp`, `prior_wage`, `region_unemp`, `union` and `children` were recorded at baseline, before `attended`. `invited` records whether the job seeker was invited to the workshop. It was determined by chance. `attended` was assigned by a computer-generated lottery. `depress_base` is the same outcome as `depress`, measured once earlier; it was measured before `attended` began. `employer_contacts` and `self_efficacy` were measured after `attended` began and before `depress`. `job_satisfaction` was recorded at the follow-up, at the same time as `depress`. Apart from its effect on `attended`, `invited` has no effect on `depress`. `attended` has the same effect on `depress` for every job seeker. Without `attended`, the change from `depress_base` to `depress` would on average have been the same for job seekers that took `attended` as for comparable job seekers that did not. `attended` affects `depress` only through `self_efficacy`. Nothing unrecorded affects both `self_efficacy` and `depress`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `hardship` | economic hardship score |
| `months_unemp` | months unemployed before baseline |
| `prior_wage` | hourly wage at the last job, $ |
| `region_unemp` | regional unemployment rate, % |
| `union` | union member before baseline (1 = yes) |
| `children` | number of children |
| `invited` | invited to the workshop (1 = yes) |
| `attended` | attended the workshop (1 = yes) |
| `employer_contacts` | employer contacts in the next month |
| `self_efficacy` | job-search self-efficacy |
| `depress_base` | depression score at baseline |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `depress` | depression score at 6 months |

## Question

What is the average effect of attending the job-search workshop on depression score at 6 months across all job seekers?

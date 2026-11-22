A job-search workshop for recently unemployed adults, with follow-up surveys on mental health. The data contain 6,000 rows.

`age`, `female`, `hardship`, `married` and `prior_wage` were recorded at baseline, before `attended`. `invited` records whether the job seeker was invited to the workshop. It was determined by chance. `attended` was chosen by the job seekers and the staff working with them; the choice took account of `age`, `female`, `married` and `invited`. The choice also depended on the seeker's resilience, which was not recorded. `self_efficacy` also depended on the seeker's social support, which was not recorded and which also shapes `depress`. `depress_base` is the same outcome as `depress`, measured once earlier; it was measured before `attended` began. `employer_contacts` and `self_efficacy` were measured after `attended` began and before `depress`. `job_satisfaction` was recorded at the follow-up, at the same time as `depress`. Apart from its effect on `attended`, `invited` has no effect on `depress`. No job seeker is less likely to take `attended` because of `invited`. `attended` has the same effect on `depress` for every job seeker.

`attended` changes `depress` through routes other than `self_efficacy`, including through `employer_contacts`. The seeker's resilience, which was not recorded, matters more for `depress` than it did for `depress_base`, and job seekers where the seeker's resilience is higher take `attended` more often: treated job seekers were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `hardship` | economic hardship score |
| `married` | married (1 = yes) |
| `prior_wage` | hourly wage at the last job, $ |
| `invited` | invited to the workshop (1 = yes) |
| `attended` | attended the workshop (1 = yes) |
| `employer_contacts` | employer contacts in the next month |
| `self_efficacy` | job-search self-efficacy |
| `depress_base` | depression score at baseline |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `depress` | depression score at 6 months |

## Question

What is the average effect of attending the job-search workshop on depression score at 6 months across all job seekers?

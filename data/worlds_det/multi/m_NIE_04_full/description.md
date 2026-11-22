A job-search workshop for recently unemployed adults, with follow-up surveys on mental health. The data contain 6,000 rows.

`age`, `female`, `hardship`, `experience`, `prior_wage`, `months_unemp`, `married` and `children` were recorded at baseline, before `attended`. `invited` records whether the job seeker was invited to the workshop. It was determined by chance. `coach_call` records whether the job seeker received a separate reminder aimed at `self_efficacy`, assigned by a separate lottery. `attended` was chosen by the job seekers and the staff working with them; the choice took account of `age`, `female`, `experience`, `prior_wage`, `months_unemp` and `invited`. Nothing else entered the choice. `depress_base` is the same outcome as `depress`, measured once earlier; job seekers learned their `attended` status before it was measured. `employer_contacts` and `self_efficacy` were measured after `attended` began and before `depress`. `job_satisfaction` was recorded at the follow-up, at the same time as `depress`. Apart from its effect on `attended`, `invited` has no effect on `depress`. No job seeker is less likely to take `attended` because of `invited`. `attended` has the same effect on `depress` for every job seeker. Without `attended`, the change from `depress_base` to `depress` would on average have been the same for job seekers that took `attended` as for comparable job seekers that did not. Nothing unrecorded affects both `self_efficacy` and `depress`. Apart from its effect on `self_efficacy`, `coach_call` has no effect on `depress`.

`depress_base` was measured after `attended` was known, and treated job seekers had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `hardship` | economic hardship score |
| `experience` | years of work experience |
| `prior_wage` | hourly wage at the last job, $ |
| `months_unemp` | months unemployed before baseline |
| `married` | married (1 = yes) |
| `children` | number of children |
| `invited` | invited to the workshop (1 = yes) |
| `coach_call` | received a follow-up coaching call (1 = yes) |
| `attended` | attended the workshop (1 = yes) |
| `employer_contacts` | employer contacts in the next month |
| `self_efficacy` | job-search self-efficacy |
| `depress_base` | depression score at baseline |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `depress` | depression score at 6 months |

## Question

What is the average effect on depression score at 6 months of changing job-search self-efficacy from its value without the treatment (attending the job-search workshop) to its value with it, for job seekers who receive the treatment?

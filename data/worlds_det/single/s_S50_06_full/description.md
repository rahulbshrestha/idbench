A job-search workshop for recently unemployed adults, with follow-up surveys on mental health. The data contain 6,000 rows.

`age`, `female`, `hardship`, `union` and `children` were recorded at baseline, before `attended`. `invited` records whether the job seeker was invited to the workshop. It was determined by chance. `coach_call` records whether the job seeker received a separate reminder aimed at `self_efficacy`, assigned by a separate lottery. `attended` was chosen by the job seekers and the staff working with them; the choice took account of `age`, `female`, `union` and `invited`. Nothing else entered the choice. `employer_contacts` and `self_efficacy` were measured after `attended` began and before `depress`. `job_satisfaction` was recorded at the follow-up, at the same time as `depress`. No job seeker is less likely to take `attended` because of `invited`. Nothing unrecorded affects both `self_efficacy` and `depress`. Apart from its effect on `self_efficacy`, `coach_call` has no effect on `depress`.

`invited` changes `depress` directly, whether or not the job seeker takes `attended`. `self_efficacy` was not assigned at random; it follows from `attended`, `age`, `employer_contacts` and unrecorded factors. Treatment was not randomized: `attended` was chosen by the people involved; it depends on `age`, `female`, `union` and `invited`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `hardship` | economic hardship score |
| `union` | union member before baseline (1 = yes) |
| `children` | number of children |
| `invited` | invited to the workshop (1 = yes) |
| `coach_call` | received a follow-up coaching call (1 = yes) |
| `attended` | attended the workshop (1 = yes) |
| `employer_contacts` | employer contacts in the next month |
| `self_efficacy` | job-search self-efficacy |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `depress` | depression score at 6 months |

## Question

If job-search self-efficacy were held at 4.10 for everyone, what would be the average effect of attending the job-search workshop on depression score at 6 months?

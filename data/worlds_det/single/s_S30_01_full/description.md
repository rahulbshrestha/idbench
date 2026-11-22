Hospital and survey records around the age at which young adults lose coverage through their parents' plans. The data contain 6,000 rows.

`income_k`, `student`, `chronic`, `insured_before`, `smoker`, `distance_km`, `n_meds`, `sbp`, `household_size` and `bmi` were recorded at baseline, before `uninsured`. `age_days` counts days from the young adult's 19th birthday (0.0), the age at which coverage through parents' plans can end. `uninsured` was chosen by the young adults and the staff working with them; the choice took account of `income_k`, `student`, `insured_before`, `smoker`, `distance_km`, `n_meds` and whether `age_days` is at or above the cutoff 0.0. The choice also depended on the person's underlying health risk, which was not recorded. `satisfaction` was recorded at the follow-up, at the same time as `ed_visits`. Nothing else changes for young adults at the cutoff of `age_days`.



## Variables

| Column | Meaning |
|---|---|
| `income_k` | household income, $1000s |
| `student` | enrolled in school (1 = yes) |
| `chronic` | chronic-condition score |
| `insured_before` | insured in the year before (1 = yes) |
| `smoker` | current smoker (1 = yes) |
| `distance_km` | km to the nearest clinic |
| `n_meds` | regular medications |
| `sbp` | systolic blood pressure, mmHg |
| `household_size` | household members |
| `bmi` | body-mass index |
| `age_days` | age relative to the 19th birthday, days |
| `uninsured` | no health insurance (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `ed_visits` | emergency visits per 100 person-years |

## Question

What is the average effect of being uninsured on emergency visits per 100 person-years among the young adults at the threshold value 0.0 of the age relative to the 19th birthday who would receive the treatment (being uninsured) if they were above the threshold, and would not receive it otherwise?

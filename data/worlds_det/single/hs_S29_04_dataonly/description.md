Hospital and survey records around the age at which young adults lose coverage through their parents' plans. The data contain 1,500 rows.

`income_k`, `student`, `chronic`, `bmi`, `insured_before`, `smoker`, `distance_km`, `sbp`, `household_size` and `n_meds` were recorded at baseline, before `uninsured`. `age_days` counts days from the young adult's 19th birthday (0.0), the age at which coverage through parents' plans can end. `uninsured` was given to every young adult with `age_days` at or above 0.0 and to no young adult below it. `satisfaction` comes from the follow-up survey. Nothing else changes for young adults at the cutoff of `age_days`.



## Variables

| Column | Meaning |
|---|---|
| `income_k` | household income, $1000s |
| `student` | enrolled in school (1 = yes) |
| `chronic` | chronic-condition score |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `smoker` | current smoker (1 = yes) |
| `distance_km` | km to the nearest clinic |
| `sbp` | systolic blood pressure, mmHg |
| `household_size` | household members |
| `n_meds` | regular medications |
| `age_days` | age relative to the 19th birthday, days |
| `uninsured` | no health insurance (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `ed_visits` | emergency visits per 100 person-years |

## Question

What is the average effect of being uninsured on emergency visits per 100 person-years for all young adults exactly at the threshold value 0.0 of the age relative to the 19th birthday (every such young adult, whatever its treatment would have been)?

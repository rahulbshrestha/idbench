Hospital and survey records around the age at which young adults lose coverage through their parents' plans. The data contain 6,000 rows.

`income_k`, `student`, `chronic`, `smoker`, `sbp`, `household_size`, `distance_km`, `bmi`, `n_meds` and `insured_before` were recorded at baseline, before `uninsured`. `age_days` counts days from the young adult's 19th birthday (0.0), the age at which coverage through parents' plans can end. `uninsured` was given to every young adult with `age_days` at or above 0.0 and to no young adult below it. `satisfaction` was recorded at the follow-up, at the same time as `ed_visits`. `uninsured` has the same effect on `ed_visits` for every young adult. Nothing else changes for young adults at the cutoff of `age_days`.



## Variables

| Column | Meaning |
|---|---|
| `income_k` | household income, $1000s |
| `student` | enrolled in school (1 = yes) |
| `chronic` | chronic-condition score |
| `smoker` | current smoker (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `bmi` | body-mass index |
| `n_meds` | regular medications |
| `insured_before` | insured in the year before (1 = yes) |
| `age_days` | age relative to the 19th birthday, days |
| `uninsured` | no health insurance (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `ed_visits` | emergency visits per 100 person-years |

## Question

What is the average effect of being uninsured on emergency visits per 100 person-years among the young adults who actually received it?

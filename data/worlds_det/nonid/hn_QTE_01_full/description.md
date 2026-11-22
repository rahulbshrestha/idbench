Hospital and survey records around the age at which young adults lose coverage through their parents' plans. The data contain 1,500 rows.

`income_k`, `student`, `chronic`, `household_size`, `n_meds`, `bmi`, `distance_km`, `smoker` and `sbp` were recorded at baseline, before `uninsured`. `uninsured` was chosen by the young adults and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the person's underlying health risk, which was not recorded. `satisfaction` comes from the follow-up survey.



## Variables

| Column | Meaning |
|---|---|
| `income_k` | household income, $1000s |
| `student` | enrolled in school (1 = yes) |
| `chronic` | chronic-condition score |
| `household_size` | household members |
| `n_meds` | regular medications |
| `bmi` | body-mass index |
| `distance_km` | km to the nearest clinic |
| `smoker` | current smoker (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `uninsured` | no health insurance (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `ed_visits` | emergency visits per 100 person-years |

## Question

By how much does being uninsured shift the 75th percentile of emergency visits per 100 person-years, comparing everyone receiving it with no one receiving it?

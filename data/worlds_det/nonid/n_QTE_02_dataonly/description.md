National survey records of adults around the age of Medicare eligibility. The data contain 6,000 rows.

`income_k`, `female`, `bmi_base`, `insured_before`, `sbp`, `bmi`, `household_size`, `smoker`, `n_meds` and `distance_km` were recorded at baseline, before `medicare`. `medicare` was chosen by the adults and the staff working with them; the choice took account of `income_k`, `female`, `insured_before`, `sbp`, `bmi` and `household_size`. The choice also depended on the person's underlying health, which was not recorded. `satisfaction` was recorded at the follow-up, at the same time as `oop`.



## Variables

| Column | Meaning |
|---|---|
| `income_k` | household income, $1000s |
| `female` | female (1 = yes) |
| `bmi_base` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `bmi` | body-mass index |
| `household_size` | household members |
| `smoker` | current smoker (1 = yes) |
| `n_meds` | regular medications |
| `distance_km` | km to the nearest clinic |
| `medicare` | covered by Medicare (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `oop` | out-of-pocket spending, $100s |

## Question

By how much does Medicare coverage shift the 75th percentile of out-of-pocket spending, comparing everyone receiving it with no one receiving it?

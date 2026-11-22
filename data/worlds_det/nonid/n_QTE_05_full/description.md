Hospital discharge records in which an extra insured night depends on whether a birth falls after midnight. The data contain 6,000 rows.

`mother_age`, `first_birth`, `gestation`, `bmi`, `insured_before`, `n_meds`, `sbp`, `smoker`, `household_size` and `distance_km` were recorded at baseline, before `extra_night`. `extra_night` was chosen by the newborns and the staff working with them; the choice took account of `mother_age`, `first_birth`, `bmi`, `insured_before`, `n_meds` and `sbp`. The choice also depended on the mother's underlying health, which was not recorded. `satisfaction` was recorded at the follow-up, at the same time as `health_30d`.



## Variables

| Column | Meaning |
|---|---|
| `mother_age` | mother's age |
| `first_birth` | first birth (1 = yes) |
| `gestation` | gestation, weeks |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `n_meds` | regular medications |
| `sbp` | systolic blood pressure, mmHg |
| `smoker` | current smoker (1 = yes) |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `extra_night` | stayed an extra night (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_30d` | newborn health index at 30 days |

## Question

By how much does an extra night in hospital shift the 75th percentile of newborn health index at 30 days, comparing everyone receiving it with no one receiving it?

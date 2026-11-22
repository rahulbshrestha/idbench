Hospital discharge records in which an extra insured night depends on whether a birth falls after midnight. The data contain 1,500 rows.

`mother_age`, `first_birth`, `gestation`, `n_meds`, `household_size`, `distance_km`, `insured_before`, `bmi`, `smoker` and `sbp` were recorded at baseline, before `extra_night`. `minutes_from_midnight` measures birth time relative to midnight (0.0), the point at which insurers count an additional night. `extra_night` was chosen by the newborns and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the mother's underlying health, which was not recorded. `satisfaction` comes from the follow-up survey. Nothing else changes for newborns at the cutoff of `minutes_from_midnight`.



## Variables

| Column | Meaning |
|---|---|
| `mother_age` | mother's age |
| `first_birth` | first birth (1 = yes) |
| `gestation` | gestation, weeks |
| `n_meds` | regular medications |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `insured_before` | insured in the year before (1 = yes) |
| `bmi` | body-mass index |
| `smoker` | current smoker (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `minutes_from_midnight` | birth time relative to midnight, minutes |
| `extra_night` | stayed an extra night (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_30d` | newborn health index at 30 days |

## Question

What is the average effect of an extra night in hospital on newborn health index at 30 days among the newborns at the threshold value 0.0 of the birth time relative to midnight who would receive the treatment (an extra night in hospital) if they were above the threshold, and would not receive it otherwise?

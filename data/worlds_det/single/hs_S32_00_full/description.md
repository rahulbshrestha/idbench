Hospital discharge records in which an extra insured night depends on whether a birth falls after midnight. The data contain 1,500 rows.

`mother_age`, `first_birth`, `gestation`, `sbp`, `bmi`, `insured_before`, `household_size` and `distance_km` were recorded at baseline, before `extra_night`. `minutes_from_midnight` measures birth time relative to midnight (0.0), the point at which insurers count an additional night. `extra_night` was given to every newborn with `minutes_from_midnight` at or above 0.0 and to no newborn below it. `satisfaction` comes from the follow-up survey. `extra_night` has the same effect on `health_30d` for every newborn. Nothing else changes for newborns at the cutoff of `minutes_from_midnight`.



## Variables

| Column | Meaning |
|---|---|
| `mother_age` | mother's age |
| `first_birth` | first birth (1 = yes) |
| `gestation` | gestation, weeks |
| `sbp` | systolic blood pressure, mmHg |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `minutes_from_midnight` | birth time relative to midnight, minutes |
| `extra_night` | stayed an extra night (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_30d` | newborn health index at 30 days |

## Question

What is the average effect of an extra night in hospital on newborn health index at 30 days across all newborns?

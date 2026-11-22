Hospital discharge records in which an extra insured night depends on whether a birth falls after midnight. The data contain 6,000 rows.

`mother_age`, `first_birth`, `gestation`, `bmi`, `household_size`, `distance_km` and `insured_before` were recorded at baseline, before `extra_night`. `minutes_from_midnight` measures birth time relative to midnight (0.0), the point at which insurers count an additional night. `extra_night` was given to every newborn with `minutes_from_midnight` at or above 0.0 and to no newborn below it. `satisfaction` was recorded at the follow-up, at the same time as `health_30d`. Nothing else changes for newborns at the cutoff of `minutes_from_midnight`.



## Variables

| Column | Meaning |
|---|---|
| `mother_age` | mother's age |
| `first_birth` | first birth (1 = yes) |
| `gestation` | gestation, weeks |
| `bmi` | body-mass index |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `insured_before` | insured in the year before (1 = yes) |
| `minutes_from_midnight` | birth time relative to midnight, minutes |
| `extra_night` | stayed an extra night (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_30d` | newborn health index at 30 days |

## Question

What is the average effect of an extra night in hospital on newborn health index at 30 days for all newborns exactly at the threshold value 0.0 of the birth time relative to midnight (every such newborn, whatever its treatment would have been)?

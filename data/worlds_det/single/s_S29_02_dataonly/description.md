National survey records of adults around the age of Medicare eligibility. The data contain 6,000 rows.

`income_k`, `female`, `bmi_base`, `sbp`, `distance_km`, `household_size`, `n_meds`, `bmi`, `smoker` and `insured_before` were recorded at baseline, before `medicare`. `age_q` is age in quarters relative to the 65th birthday (0.0), the age of Medicare eligibility. `medicare` was given to every adult with `age_q` at or above 0.0 and to no adult below it. `satisfaction` was recorded at the follow-up, at the same time as `oop`. Nothing else changes for adults at the cutoff of `age_q`.



## Variables

| Column | Meaning |
|---|---|
| `income_k` | household income, $1000s |
| `female` | female (1 = yes) |
| `bmi_base` | body-mass index |
| `sbp` | systolic blood pressure, mmHg |
| `distance_km` | km to the nearest clinic |
| `household_size` | household members |
| `n_meds` | regular medications |
| `bmi` | body-mass index |
| `smoker` | current smoker (1 = yes) |
| `insured_before` | insured in the year before (1 = yes) |
| `age_q` | age relative to 65, quarters |
| `medicare` | covered by Medicare (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `oop` | out-of-pocket spending, $100s |

## Question

What is the average effect of Medicare coverage on out-of-pocket spending for all adults exactly at the threshold value 0.0 of the age relative to 65 (every such adult, whatever its treatment would have been)?

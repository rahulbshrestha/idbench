National survey records of adults around the age of Medicare eligibility. The data contain 1,500 rows.

`income_k`, `female`, `bmi_base`, `sbp`, `insured_before`, `smoker`, `distance_km`, `bmi`, `n_meds` and `household_size` were recorded at baseline, before `medicare`. `age_q` is age in quarters relative to the 65th birthday (0.0), the age of Medicare eligibility. `medicare` was given to every adult with `age_q` at or above 0.0 and to no adult below it. `satisfaction` comes from the follow-up survey. Nothing else changes for adults at the cutoff of `age_q`.



## Variables

| Column | Meaning |
|---|---|
| `income_k` | household income, $1000s |
| `female` | female (1 = yes) |
| `bmi_base` | body-mass index |
| `sbp` | systolic blood pressure, mmHg |
| `insured_before` | insured in the year before (1 = yes) |
| `smoker` | current smoker (1 = yes) |
| `distance_km` | km to the nearest clinic |
| `bmi` | body-mass index |
| `n_meds` | regular medications |
| `household_size` | household members |
| `age_q` | age relative to 65, quarters |
| `medicare` | covered by Medicare (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `oop` | out-of-pocket spending, $100s |

## Question

What is the average effect of Medicare coverage on out-of-pocket spending for adults whose value of the age relative to 65 lies within 2.16 of the threshold 0.0?

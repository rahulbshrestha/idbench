National survey records of adults around the age of Medicare eligibility. The data contain 6,000 rows.

`income_k`, `female`, `bmi_base`, `insured_before`, `household_size`, `bmi`, `smoker`, `distance_km`, `n_meds` and `sbp` were recorded at baseline, before `medicare`. `age_q` is age in quarters relative to the 65th birthday (0.0), the age of Medicare eligibility. `medicare` was chosen by the adults and the staff working with them; the choice took account of `income_k`, `female`, `insured_before`, `household_size`, `bmi`, `smoker` and whether `age_q` is at or above the cutoff 0.0. The choice also depended on the person's underlying health, which was not recorded. `satisfaction` was recorded at the follow-up, at the same time as `oop`. Nothing else changes for adults at the cutoff of `age_q`.



## Variables

| Column | Meaning |
|---|---|
| `income_k` | household income, $1000s |
| `female` | female (1 = yes) |
| `bmi_base` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `household_size` | household members |
| `bmi` | body-mass index |
| `smoker` | current smoker (1 = yes) |
| `distance_km` | km to the nearest clinic |
| `n_meds` | regular medications |
| `sbp` | systolic blood pressure, mmHg |
| `age_q` | age relative to 65, quarters |
| `medicare` | covered by Medicare (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `oop` | out-of-pocket spending, $100s |

## Question

What is the average effect of Medicare coverage on out-of-pocket spending among the adults at the threshold value 0.0 of the age relative to 65 who would receive the treatment (Medicare coverage) if they were above the threshold, and would not receive it otherwise?

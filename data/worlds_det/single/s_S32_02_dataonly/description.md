National survey records of adults around the age of Medicare eligibility. The data contain 6,000 rows.

`income_k`, `female`, `bmi_base`, `bmi`, `sbp`, `insured_before`, `household_size`, `distance_km`, `n_meds` and `smoker` were recorded at baseline, before `medicare`. `age_q` is age in quarters relative to the 65th birthday (0.0), the age of Medicare eligibility. `medicare` was given to every adult with `age_q` at or above 0.0 and to no adult below it. `oop_before` is the same outcome as `oop`, measured once earlier; it was measured before `medicare` began. `satisfaction` was recorded at the follow-up, at the same time as `oop`. `medicare` has the same effect on `oop` for every adult. Nothing else changes for adults at the cutoff of `age_q`. Without `medicare`, the change from `oop_before` to `oop` would on average have been the same for adults that took `medicare` as for comparable adults that did not.



## Variables

| Column | Meaning |
|---|---|
| `income_k` | household income, $1000s |
| `female` | female (1 = yes) |
| `bmi_base` | body-mass index |
| `bmi` | body-mass index |
| `sbp` | systolic blood pressure, mmHg |
| `insured_before` | insured in the year before (1 = yes) |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `n_meds` | regular medications |
| `smoker` | current smoker (1 = yes) |
| `age_q` | age relative to 65, quarters |
| `medicare` | covered by Medicare (1 = yes) |
| `oop_before` | out-of-pocket spending the year before |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `oop` | out-of-pocket spending, $100s |

## Question

What is the average effect of Medicare coverage on out-of-pocket spending across all adults?

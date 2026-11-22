National survey records of adults around the age of Medicare eligibility. The data contain 6,000 rows.

`income_k`, `female`, `bmi_base`, `n_meds`, `insured_before`, `bmi` and `sbp` were recorded at baseline, before `medicare`. `age_q` is age in quarters relative to the 65th birthday (0.0), the age of Medicare eligibility. `medicare` was given to every adult with `age_q` at or above 0.0 and to no adult below it. `satisfaction` was recorded at the follow-up, at the same time as `oop`. Nothing else changes for adults at the cutoff of `age_q`.



## Variables

| Column | Meaning |
|---|---|
| `income_k` | household income, $1000s |
| `female` | female (1 = yes) |
| `bmi_base` | body-mass index |
| `n_meds` | regular medications |
| `insured_before` | insured in the year before (1 = yes) |
| `bmi` | body-mass index |
| `sbp` | systolic blood pressure, mmHg |
| `age_q` | age relative to 65, quarters |
| `medicare` | covered by Medicare (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `oop` | out-of-pocket spending, $100s |

## Question

What is the average effect of Medicare coverage on out-of-pocket spending for adults whose value of the age relative to 65 lies within 2.4 of the threshold 0.0?

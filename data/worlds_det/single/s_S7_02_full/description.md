Village immunisation camps in a rural district, some of which gave families a bag of lentils for each completed vaccine. The data contain 6,000 rows.

`mother_school`, `girl`, `camp_km`, `sbp`, `household_size`, `bmi`, `smoker`, `distance_km`, `insured_before` and `n_meds` were recorded at baseline, before `full_immun`. `full_immun` was chosen by the children and the staff working with them; the choice took account of `mother_school`, `girl`, `sbp`, `household_size`, `bmi` and `smoker`. Nothing else entered the choice. `satisfaction` was recorded at the follow-up, at the same time as `health_24m`.



## Variables

| Column | Meaning |
|---|---|
| `mother_school` | mother's years of schooling |
| `girl` | girl (1 = yes) |
| `camp_km` | km to the immunisation camp |
| `sbp` | systolic blood pressure, mmHg |
| `household_size` | household members |
| `bmi` | body-mass index |
| `smoker` | current smoker (1 = yes) |
| `distance_km` | km to the nearest clinic |
| `insured_before` | insured in the year before (1 = yes) |
| `n_meds` | regular medications |
| `full_immun` | fully immunised (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_24m` | child health index at 24 months |

## Question

What is the average effect of full immunisation on child health index at 24 months among girls?

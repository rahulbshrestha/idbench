Village immunisation camps in a rural district, some of which gave families a bag of lentils for each completed vaccine. The data contain 6,000 rows.

`mother_school`, `girl`, `camp_km`, `bmi`, `insured_before`, `household_size`, `smoker`, `sbp`, `distance_km` and `n_meds` were recorded at baseline, before `full_immun`. The data combine a trial (`trial_village` = 1), in which `full_immun` was assigned by lottery, and an observational sample (`trial_village` = 0), in which children chose `full_immun` themselves. `no_hosp` is recorded as yes or no in both. `satisfaction` was recorded at the follow-up, at the same time as `no_hosp`. `full_immun` has the same effect on `no_hosp` for every child.



## Variables

| Column | Meaning |
|---|---|
| `mother_school` | mother's years of schooling |
| `girl` | girl (1 = yes) |
| `camp_km` | km to the immunisation camp |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `household_size` | household members |
| `smoker` | current smoker (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `distance_km` | km to the nearest clinic |
| `n_meds` | regular medications |
| `full_immun` | fully immunised (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `no_hosp` | no hospitalisation by 24 months (1 = yes) |
| `trial_village` | in the trial villages (1) or the neighbouring survey (0) |

## Question

Among children in the observational sample who chose the treatment (full immunisation) and for whom "no hospitalisation by 24 months" was yes, what is the probability that it would have been no without the treatment?

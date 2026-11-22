A rural water programme that protected natural springs in some areas and tracked household water use and child health. The data contain 6,000 rows.

`hh_size`, `female_head`, `ecoli_base`, `household_size`, `distance_km`, `bmi`, `insured_before`, `smoker`, `sbp` and `n_meds` were recorded at baseline, before `uses_spring`. `hygiene_v1` and `hygiene_v2` are two separate, imperfect measurements of the household's hygiene practices, which itself is not recorded. `uses_spring` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `female_head`, `household_size`, `distance_km`, `bmi` and `insured_before`. The choice also depended on the household's hygiene practices, which was not recorded. `satisfaction` was recorded at the follow-up, at the same time as `diarrhea_days`. `hygiene_v1` and `hygiene_v2` have no effect on `diarrhea_days` themselves.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed household (1 = yes) |
| `ecoli_base` | E. coli at the home water source, log |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `smoker` | current smoker (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `n_meds` | regular medications |
| `hygiene_v1` | enumerator hygiene rating, visit 1 |
| `hygiene_v2` | enumerator hygiene rating, visit 2 |
| `uses_spring` | collects water mainly from the protected spring (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `diarrhea_days` | child diarrhoea days in the past month |

## Question

What is the average effect of drawing water mainly from the protected spring on child diarrhoea days in the past month among female-headed households?

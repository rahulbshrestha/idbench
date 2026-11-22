A rural water programme that protected natural springs in some areas and tracked household water use and child health. The data contain 6,000 rows.

`hh_size`, `female_head`, `ecoli_base`, `bmi`, `distance_km`, `n_meds`, `sbp`, `insured_before`, `smoker` and `household_size` were recorded at baseline, before `uses_spring`. `hygiene_v1` and `hygiene_v2` are two separate, imperfect measurements of the household's hygiene practices, which itself is not recorded. `area_protected` records whether the spring nearest the household was among those protected. It was determined by chance. `uses_spring` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `female_head`, `bmi`, `distance_km`, `n_meds` and `sbp`. The choice also depended on the household's hygiene practices, which was not recorded. `satisfaction` was recorded at the follow-up, at the same time as `diarrhea_days`. Apart from its effect on `uses_spring`, `area_protected` has no effect on `diarrhea_days`. No household is less likely to take `uses_spring` because of `area_protected`. `uses_spring` has the same effect on `diarrhea_days` for every household.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed household (1 = yes) |
| `ecoli_base` | E. coli at the home water source, log |
| `bmi` | body-mass index |
| `distance_km` | km to the nearest clinic |
| `n_meds` | regular medications |
| `sbp` | systolic blood pressure, mmHg |
| `insured_before` | insured in the year before (1 = yes) |
| `smoker` | current smoker (1 = yes) |
| `household_size` | household members |
| `hygiene_v1` | enumerator hygiene rating, visit 1 |
| `hygiene_v2` | enumerator hygiene rating, visit 2 |
| `area_protected` | the spring in the household's area was protected (1 = yes) |
| `uses_spring` | collects water mainly from the protected spring (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `diarrhea_days` | child diarrhoea days in the past month |

## Question

What is the average effect of drawing water mainly from the protected spring on child diarrhoea days in the past month across all households?

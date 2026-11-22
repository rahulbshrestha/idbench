A rural water programme that protected natural springs in some areas and tracked household water use and child health. The data contain 6,000 rows.

`hh_size`, `female_head`, `ecoli_base`, `insured_before`, `bmi`, `smoker`, `sbp`, `distance_km`, `household_size` and `n_meds` were recorded at baseline, before `uses_spring`. `area_protected` records whether the spring nearest the household was among those protected. It was determined by chance. `uses_spring` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `female_head`, `insured_before`, `bmi`, `smoker`, `sbp` and `area_protected`. The choice also depended on the household's hygiene practices, which was not recorded. `satisfaction` was recorded at the follow-up, at the same time as `diarrhea_days`. No household is less likely to take `uses_spring` because of `area_protected`.

`area_protected` changes `diarrhea_days` directly, whether or not the household takes `uses_spring`.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed household (1 = yes) |
| `ecoli_base` | E. coli at the home water source, log |
| `insured_before` | insured in the year before (1 = yes) |
| `bmi` | body-mass index |
| `smoker` | current smoker (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `distance_km` | km to the nearest clinic |
| `household_size` | household members |
| `n_meds` | regular medications |
| `area_protected` | the spring in the household's area was protected (1 = yes) |
| `uses_spring` | collects water mainly from the protected spring (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `diarrhea_days` | child diarrhoea days in the past month |

## Question

What is the average effect of drawing water mainly from the protected spring on child diarrhoea days in the past month among the households who would receive the treatment (drawing water mainly from the protected spring) if the spring in their area is protected, and would not receive it otherwise?

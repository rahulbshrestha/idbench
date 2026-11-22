A rural water programme that protected natural springs in some areas and tracked household water use and child health. The data contain 1,500 rows.

`hh_size`, `female_head`, `ecoli_base`, `household_size`, `distance_km`, `n_meds`, `smoker`, `sbp`, `bmi` and `insured_before` were recorded at baseline, before `uses_spring`. `area_protected` records whether the spring nearest the household was among those protected. It was determined by chance. `uses_spring` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the household's hygiene practices, which was not recorded. `satisfaction` comes from the follow-up survey. No household is less likely to take `uses_spring` because of `area_protected`.

`area_protected` changes `diarrhea_days` directly, whether or not the household takes `uses_spring`.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed household (1 = yes) |
| `ecoli_base` | E. coli at the home water source, log |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `n_meds` | regular medications |
| `smoker` | current smoker (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `area_protected` | the spring in the household's area was protected (1 = yes) |
| `uses_spring` | collects water mainly from the protected spring (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `diarrhea_days` | child diarrhoea days in the past month |

## Question

What is the average effect of drawing water mainly from the protected spring on child diarrhoea days in the past month among the households who would receive the treatment (drawing water mainly from the protected spring) if the spring in their area is protected, and would not receive it otherwise?

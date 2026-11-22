A rural water programme that protected natural springs in some areas and tracked household water use and child health. The data contain 6,000 rows.

`hh_size`, `female_head`, `ecoli_base`, `household_size`, `n_meds`, `smoker`, `bmi`, `sbp`, `insured_before` and `distance_km` were recorded at baseline, before `uses_spring`. `hygiene_v1` and `hygiene_v2` are two separate, imperfect measurements of the household's hygiene practices, which itself is not recorded. `area_protected` records whether the spring nearest the household was among those protected. It was determined by chance. `uses_spring` was assigned by a computer-generated lottery. `diarrhea_base` is the same outcome as `diarrhea_days`, measured once earlier; it was measured before `uses_spring` began. `satisfaction` was recorded at the follow-up, at the same time as `diarrhea_days`. Apart from its effect on `uses_spring`, `area_protected` has no effect on `diarrhea_days`. Without `uses_spring`, the change from `diarrhea_base` to `diarrhea_days` would on average have been the same for households that took `uses_spring` as for comparable households that did not. `hygiene_v1` and `hygiene_v2` have no effect on `diarrhea_days` themselves.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed household (1 = yes) |
| `ecoli_base` | E. coli at the home water source, log |
| `household_size` | household members |
| `n_meds` | regular medications |
| `smoker` | current smoker (1 = yes) |
| `bmi` | body-mass index |
| `sbp` | systolic blood pressure, mmHg |
| `insured_before` | insured in the year before (1 = yes) |
| `distance_km` | km to the nearest clinic |
| `hygiene_v1` | enumerator hygiene rating, visit 1 |
| `hygiene_v2` | enumerator hygiene rating, visit 2 |
| `area_protected` | the spring in the household's area was protected (1 = yes) |
| `uses_spring` | collects water mainly from the protected spring (1 = yes) |
| `diarrhea_base` | child diarrhoea days at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `diarrhea_days` | child diarrhoea days in the past month |

## Question

What is the average effect of drawing water mainly from the protected spring on child diarrhoea days in the past month among the households who actually received it?

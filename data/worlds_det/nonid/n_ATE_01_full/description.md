A rural water programme that protected natural springs in some areas and tracked household water use and child health. The data contain 6,000 rows.

`hh_size`, `female_head`, `ecoli_base`, `bmi`, `distance_km`, `n_meds`, `sbp`, `insured_before`, `smoker` and `household_size` were recorded at baseline, before `uses_spring`. `hygiene_v1` and `hygiene_v2` are two separate, imperfect measurements of the household's hygiene practices, which itself is not recorded. `area_protected` records whether the spring nearest the household was among those protected. It was determined by chance. `uses_spring` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `female_head`, `bmi`, `distance_km`, `n_meds` and `sbp`. The choice also depended on the household's hygiene practices, which was not recorded. `diarrhea_base` is the same outcome as `diarrhea_days`, measured once earlier; it was measured before `uses_spring` began. `satisfaction` was recorded at the follow-up, at the same time as `diarrhea_days`. Apart from its effect on `uses_spring`, `area_protected` has no effect on `diarrhea_days`. No household is less likely to take `uses_spring` because of `area_protected`.

The effect differs across households (it varies with `female_head` and the household's hygiene practices), so the complier effect is not the population effect. The household's hygiene practices, which was not recorded, matters more for `diarrhea_days` than it did for `diarrhea_base`, and households where the household's hygiene practices is higher take `uses_spring` more often: treated households were on a steeper path anyway. The effect differs between the kinds of households that take `uses_spring` and those that do not, so the effect on the treated does not extend to the rest. `hygiene_v1`, the proxy meant to stand in for treatment selection, changes `diarrhea_days` directly. `hygiene_v1` affects `diarrhea_days` but not `diarrhea_base`, and it tracks the household's hygiene practices, which also drives `uses_spring`: the outcome changed differently for treated and untreated households.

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
| `diarrhea_base` | child diarrhoea days at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `diarrhea_days` | child diarrhoea days in the past month |

## Question

What is the average effect of drawing water mainly from the protected spring on child diarrhoea days in the past month across all households?

A rural water programme that protected natural springs in some areas and tracked household water use and child health. The data contain 1,500 rows.

`hh_size`, `female_head`, `ecoli_base`, `smoker`, `n_meds`, `distance_km`, `insured_before`, `sbp`, `bmi` and `household_size` were recorded at baseline, before `uses_spring`. `hygiene_v1` and `hygiene_v2` are two separate, imperfect measurements of the household's hygiene practices, which itself is not recorded. `area_protected` records whether the spring nearest the household was among those protected. `uses_spring` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the household's hygiene practices, which was not recorded. `diarrhea_base` is the same outcome as `diarrhea_days`, measured once earlier; households learned their `uses_spring` status before it was measured. `satisfaction` comes from the follow-up survey. Apart from its effect on `uses_spring`, `area_protected` has no effect on `diarrhea_days`. No household is less likely to take `uses_spring` because of `area_protected`. Without `uses_spring`, the change from `diarrhea_base` to `diarrhea_days` would on average have been the same for households that took `uses_spring` as for comparable households that did not. `hygiene_v1` and `hygiene_v2` have no effect on `diarrhea_days` themselves.

`area_protected` was not handed out at random: households where the household's hygiene practices, which was not recorded, is higher were more likely to get it, and the household's hygiene practices also raises `diarrhea_days`. `diarrhea_base` was measured after `uses_spring` was known, and treated households had already responded.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed household (1 = yes) |
| `ecoli_base` | E. coli at the home water source, log |
| `smoker` | current smoker (1 = yes) |
| `n_meds` | regular medications |
| `distance_km` | km to the nearest clinic |
| `insured_before` | insured in the year before (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `bmi` | body-mass index |
| `household_size` | household members |
| `hygiene_v1` | enumerator hygiene rating, visit 1 |
| `hygiene_v2` | enumerator hygiene rating, visit 2 |
| `area_protected` | the spring in the household's area was protected (1 = yes) |
| `uses_spring` | collects water mainly from the protected spring (1 = yes) |
| `diarrhea_base` | child diarrhoea days at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `diarrhea_days` | child diarrhoea days in the past month |

## Question

What is the average effect of drawing water mainly from the protected spring on child diarrhoea days in the past month among the households who actually received it?

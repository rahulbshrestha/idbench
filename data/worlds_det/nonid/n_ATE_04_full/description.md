A door-to-door marketing study of a chlorine water disinfectant sold at randomly varied prices. The data contain 6,000 rows.

`hh_size`, `child_under5`, `water_dist`, `smoker`, `household_size`, `bmi`, `sbp`, `distance_km`, `n_meds` and `insured_before` were recorded at baseline, before `treated_water`. `free_bottle` records whether the household was offered the disinfectant for free. It was determined by chance. `treated_water` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `child_under5`, `smoker`, `household_size`, `bmi` and `sbp`. The choice also depended on the household's concern about water quality, which was not recorded. `illness_base` is the same outcome as `illness_days`, measured once earlier; it was measured before `treated_water` began. `satisfaction` was recorded at the follow-up, at the same time as `illness_days`. Apart from its effect on `treated_water`, `free_bottle` has no effect on `illness_days`. No household is less likely to take `treated_water` because of `free_bottle`.

The effect differs between the kinds of households that take `treated_water` and those that do not, so the effect on the treated does not extend to the rest. The household's concern about water quality, which was not recorded, matters more for `illness_days` than it did for `illness_base`, and households where the household's concern about water quality is higher take `treated_water` more often: treated households were on a steeper path anyway. The effect differs across households (it varies with `child_under5` and the household's concern about water quality), so the complier effect is not the population effect.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `child_under5` | has a child under five (1 = yes) |
| `water_dist` | minutes to the water source |
| `smoker` | current smoker (1 = yes) |
| `household_size` | household members |
| `bmi` | body-mass index |
| `sbp` | systolic blood pressure, mmHg |
| `distance_km` | km to the nearest clinic |
| `n_meds` | regular medications |
| `insured_before` | insured in the year before (1 = yes) |
| `free_bottle` | offered the disinfectant free (1 = yes) |
| `treated_water` | chlorine detected in stored water (1 = yes) |
| `illness_base` | child illness days at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `illness_days` | child illness days in the past month |

## Question

What is the average effect of treating drinking water with chlorine on child illness days in the past month across all households?

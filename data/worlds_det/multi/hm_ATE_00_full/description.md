A door-to-door marketing study of a chlorine water disinfectant sold at randomly varied prices. The data contain 1,500 rows.

`hh_size`, `child_under5`, `water_dist`, `household_size`, `distance_km`, `n_meds`, `sbp`, `smoker` and `bmi` were recorded at baseline, before `treated_water`. `free_bottle` records whether the household was offered the disinfectant for free. It was determined by chance. `treated_water` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `illness_base` is the same outcome as `illness_days`, measured once earlier; households learned their `treated_water` status before it was measured. `satisfaction` comes from the follow-up survey. Apart from its effect on `treated_water`, `free_bottle` has no effect on `illness_days`. No household is less likely to take `treated_water` because of `free_bottle`. `treated_water` has the same effect on `illness_days` for every household. Without `treated_water`, the change from `illness_base` to `illness_days` would on average have been the same for households that took `treated_water` as for comparable households that did not.

`illness_base` was measured after `treated_water` was known, and treated households had already responded.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `child_under5` | has a child under five (1 = yes) |
| `water_dist` | minutes to the water source |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `n_meds` | regular medications |
| `sbp` | systolic blood pressure, mmHg |
| `smoker` | current smoker (1 = yes) |
| `bmi` | body-mass index |
| `free_bottle` | offered the disinfectant free (1 = yes) |
| `treated_water` | chlorine detected in stored water (1 = yes) |
| `illness_base` | child illness days at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `illness_days` | child illness days in the past month |

## Question

What is the average effect of treating drinking water with chlorine on child illness days in the past month across all households?

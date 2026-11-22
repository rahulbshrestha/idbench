A door-to-door marketing study of a chlorine water disinfectant sold at randomly varied prices. The data contain 1,500 rows.

`hh_size`, `child_under5`, `water_dist`, `sbp`, `n_meds`, `bmi` and `smoker` were recorded at baseline, before `treated_water`. `free_bottle` records whether the household was offered the disinfectant for free. It was determined by chance. `treated_water` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the household's concern about water quality, which was not recorded. `illness_base` is the same outcome as `illness_days`, measured once earlier; it was measured before `treated_water` began. `satisfaction` comes from the follow-up survey. Apart from its effect on `treated_water`, `free_bottle` has no effect on `illness_days`. No household is less likely to take `treated_water` because of `free_bottle`. `treated_water` has the same effect on `illness_days` for every household.

The household's concern about water quality, which was not recorded, matters more for `illness_days` than it did for `illness_base`, and households where the household's concern about water quality is higher take `treated_water` more often: treated households were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `child_under5` | has a child under five (1 = yes) |
| `water_dist` | minutes to the water source |
| `sbp` | systolic blood pressure, mmHg |
| `n_meds` | regular medications |
| `bmi` | body-mass index |
| `smoker` | current smoker (1 = yes) |
| `free_bottle` | offered the disinfectant free (1 = yes) |
| `treated_water` | chlorine detected in stored water (1 = yes) |
| `illness_base` | child illness days at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `illness_days` | child illness days in the past month |

## Question

What is the average effect of treating drinking water with chlorine on child illness days in the past month across all households?

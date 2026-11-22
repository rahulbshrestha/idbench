A door-to-door marketing study of a chlorine water disinfectant sold at randomly varied prices. The data contain 1,500 rows.

`hh_size`, `child_under5`, `water_dist`, `n_meds`, `bmi`, `distance_km`, `insured_before`, `smoker`, `household_size` and `sbp` were recorded at baseline, before `treated_water`. `free_bottle` records whether the household was offered the disinfectant for free. It was determined by chance. `treated_water` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the household's concern about water quality, which was not recorded. `satisfaction` comes from the follow-up survey. No household is less likely to take `treated_water` because of `free_bottle`.

`free_bottle` changes `illness_days` directly, whether or not the household takes `treated_water`.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `child_under5` | has a child under five (1 = yes) |
| `water_dist` | minutes to the water source |
| `n_meds` | regular medications |
| `bmi` | body-mass index |
| `distance_km` | km to the nearest clinic |
| `insured_before` | insured in the year before (1 = yes) |
| `smoker` | current smoker (1 = yes) |
| `household_size` | household members |
| `sbp` | systolic blood pressure, mmHg |
| `free_bottle` | offered the disinfectant free (1 = yes) |
| `treated_water` | chlorine detected in stored water (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `illness_days` | child illness days in the past month |

## Question

What is the average effect of treating drinking water with chlorine on child illness days in the past month among the households who would receive the treatment (treating drinking water with chlorine) if they are offered the disinfectant for free, and would not receive it otherwise?

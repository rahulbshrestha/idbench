A door-to-door marketing study of a chlorine water disinfectant sold at randomly varied prices. The data contain 6,000 rows.

`hh_size`, `child_under5`, `water_dist`, `smoker`, `sbp`, `insured_before`, `household_size` and `distance_km` were recorded at baseline, before `treated_water`. `free_bottle` records whether the household was offered the disinfectant for free. It was determined by chance. `treated_water` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `child_under5`, `smoker`, `sbp`, `insured_before` and `free_bottle`. The choice also depended on the household's concern about water quality, which was not recorded. `satisfaction` was recorded at the follow-up, at the same time as `illness_days`. Apart from its effect on `treated_water`, `free_bottle` has no effect on `illness_days`. No household is less likely to take `treated_water` because of `free_bottle`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `child_under5` | has a child under five (1 = yes) |
| `water_dist` | minutes to the water source |
| `smoker` | current smoker (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `insured_before` | insured in the year before (1 = yes) |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `free_bottle` | offered the disinfectant free (1 = yes) |
| `treated_water` | chlorine detected in stored water (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `illness_days` | child illness days in the past month |

## Question

What is the average effect of treating drinking water with chlorine on child illness days in the past month among the households who would receive the treatment (treating drinking water with chlorine) if they are offered the disinfectant for free, and would not receive it otherwise?

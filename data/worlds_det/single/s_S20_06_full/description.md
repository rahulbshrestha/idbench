A door-to-door marketing study of a chlorine water disinfectant sold at randomly varied prices. The data contain 6,000 rows.

`hh_size`, `child_under5`, `water_dist`, `sbp`, `smoker`, `bmi`, `n_meds`, `insured_before`, `household_size` and `distance_km` were recorded at baseline, before `treated_water`. `free_bottle` records whether the household was offered the disinfectant for free. It was determined by chance. `treated_water` was available only to households that received `free_bottle`; those households chose whether to take it up, taking account of `hh_size`, `child_under5`, `sbp`, `smoker`, `bmi` and `n_meds`. The choice also depended on the household's concern about water quality, which was not recorded. `illness_base` is the same outcome as `illness_days`, measured once earlier; it was measured before `treated_water` began. `satisfaction` was recorded at the follow-up, at the same time as `illness_days`. Apart from its effect on `treated_water`, `free_bottle` has no effect on `illness_days`. No household is less likely to take `treated_water` because of `free_bottle`.

The household's concern about water quality, which was not recorded, matters more for `illness_days` than it did for `illness_base`, and households where the household's concern about water quality is higher take `treated_water` more often: treated households were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `child_under5` | has a child under five (1 = yes) |
| `water_dist` | minutes to the water source |
| `sbp` | systolic blood pressure, mmHg |
| `smoker` | current smoker (1 = yes) |
| `bmi` | body-mass index |
| `n_meds` | regular medications |
| `insured_before` | insured in the year before (1 = yes) |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `free_bottle` | offered the disinfectant free (1 = yes) |
| `treated_water` | chlorine detected in stored water (1 = yes) |
| `illness_base` | child illness days at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `illness_days` | child illness days in the past month |

## Question

What is the average effect of treating drinking water with chlorine on child illness days in the past month among the households who actually received it?

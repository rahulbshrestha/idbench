Rural households offered improved cookstoves, with repeated health measurements. The data contain 6,000 rows.

`hh_size`, `female_cook`, `income`, `home_age`, `heating_degree`, `home_sqm`, `pool` and `occupants` were recorded at baseline, before `uses`. `lung_1` and `lung_2` are two separate, imperfect measurements of the household's health, which itself is not recorded. `offered` records whether the household was offered an improved stove. `uses` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `female_cook`, `home_age`, `heating_degree`, `home_sqm` and `offered`. The choice also depended on the household's health, which was not recorded. `symptoms_base` is the same outcome as `symptoms`, measured once earlier; households learned their `uses` status before it was measured. `cook_hours` and `co` were measured after `uses` began and before `symptoms`. `survey_concern` was recorded at the follow-up, at the same time as `symptoms`. Apart from its effect on `uses`, `offered` has no effect on `symptoms`. No household is less likely to take `uses` because of `offered`. `uses` has the same effect on `symptoms` for every household. `uses` affects `symptoms` only through `co`. Nothing unrecorded affects both `co` and `symptoms`.

`offered` was not handed out at random: households where the household's health, which was not recorded, is higher were more likely to get it, and the household's health also raises `symptoms`. `lung_1` affects `symptoms` but not `symptoms_base`, and it tracks the household's health, which also drives `uses`: the outcome changed differently for treated and untreated households. `lung_1`, the proxy meant to stand in for treatment selection, changes `symptoms` directly. `symptoms_base` was measured after `uses` was known, and treated households had already responded.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_cook` | primary cook is a woman (1 = yes) |
| `income` | monthly income index |
| `home_age` | age of the home, years |
| `heating_degree` | heating degree days, hundreds |
| `home_sqm` | floor area, m² |
| `pool` | has a pool (1 = yes) |
| `occupants` | occupants |
| `lung_1` | lung function, first test |
| `lung_2` | lung function, second test |
| `offered` | offered an improved stove (1 = yes) |
| `uses` | uses the stove regularly (1 = yes) |
| `cook_hours` | daily hours cooking |
| `co` | exhaled carbon monoxide, ppm |
| `symptoms_base` | respiratory symptoms at baseline |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `symptoms` | respiratory symptom score |

## Question

What is the average effect of regular use of the improved stove on respiratory symptom score among the households who actually received it?

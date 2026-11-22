Rural households offered improved cookstoves, with repeated health measurements. The data contain 6,000 rows.

`hh_size`, `female_cook`, `income`, `heating_degree`, `owner`, `income_k`, `home_sqm`, `occupants`, `pool` and `home_age` were recorded at baseline, before `uses`. `lung_1` and `lung_2` are two separate, imperfect measurements of the household's health, which itself is not recorded. `uses` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `female_cook`, `heating_degree`, `owner`, `income_k` and `home_sqm`. The choice also depended on the household's health, which was not recorded. `survey_concern` was recorded at the follow-up, at the same time as `symptoms`. `lung_1` and `lung_2` have no effect on `symptoms` themselves.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_cook` | primary cook is a woman (1 = yes) |
| `income` | monthly income index |
| `heating_degree` | heating degree days, hundreds |
| `owner` | owns the home (1 = yes) |
| `income_k` | household income, $1000s |
| `home_sqm` | floor area, m² |
| `occupants` | occupants |
| `pool` | has a pool (1 = yes) |
| `home_age` | age of the home, years |
| `lung_1` | lung function, first test |
| `lung_2` | lung function, second test |
| `uses` | uses the stove regularly (1 = yes) |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `symptoms` | respiratory symptom score |

## Question

What is the average effect of regular use of the improved stove on respiratory symptom score among households whose main cook is a woman?

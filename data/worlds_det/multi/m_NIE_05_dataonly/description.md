Rural households offered improved cookstoves, with repeated health measurements. The data contain 6,000 rows.

`hh_size`, `female_cook`, `income`, `occupants`, `home_age`, `pool`, `heating_degree`, `income_k` and `owner` were recorded at baseline, before `uses`. `uses` was assigned by a computer-generated lottery. `symptoms_base` is the same outcome as `symptoms`, measured once earlier; it was measured before `uses` began. `cook_hours` and `co` were measured after `uses` began and before `symptoms`. `survey_concern` was recorded at the follow-up, at the same time as `symptoms`. Without `uses`, the change from `symptoms_base` to `symptoms` would on average have been the same for households that took `uses` as for comparable households that did not. Nothing unrecorded affects both `co` and `symptoms`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_cook` | primary cook is a woman (1 = yes) |
| `income` | monthly income index |
| `occupants` | occupants |
| `home_age` | age of the home, years |
| `pool` | has a pool (1 = yes) |
| `heating_degree` | heating degree days, hundreds |
| `income_k` | household income, $1000s |
| `owner` | owns the home (1 = yes) |
| `uses` | uses the stove regularly (1 = yes) |
| `cook_hours` | daily hours cooking |
| `co` | exhaled carbon monoxide, ppm |
| `symptoms_base` | respiratory symptoms at baseline |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `symptoms` | respiratory symptom score |

## Question

What is the average effect on respiratory symptom score of changing exhaled carbon monoxide from its value without the treatment (regular use of the improved stove) to its value with it, for households who receive the treatment?

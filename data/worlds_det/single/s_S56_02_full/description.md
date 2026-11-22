Rural households offered improved cookstoves, with repeated health measurements. The data contain 6,000 rows.

`hh_size`, `female_cook`, `income`, `home_age`, `heating_degree`, `home_sqm`, `income_k`, `owner`, `pool` and `occupants` were recorded at baseline, before `uses`. `uses` was assigned by a computer-generated lottery. `co` also depended on the kitchen ventilation, which was not recorded and which also shapes `symptoms`. `symptoms_base` is the same outcome as `symptoms`, measured once earlier; it was measured before `uses` began. `cook_hours` and `co` were measured after `uses` began and before `symptoms`. `survey_concern` was recorded at the follow-up, at the same time as `symptoms`. Without `uses`, the change from `symptoms_base` to `symptoms` would on average have been the same for households that took `uses` as for comparable households that did not.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_cook` | primary cook is a woman (1 = yes) |
| `income` | monthly income index |
| `home_age` | age of the home, years |
| `heating_degree` | heating degree days, hundreds |
| `home_sqm` | floor area, m² |
| `income_k` | household income, $1000s |
| `owner` | owns the home (1 = yes) |
| `pool` | has a pool (1 = yes) |
| `occupants` | occupants |
| `uses` | uses the stove regularly (1 = yes) |
| `cook_hours` | daily hours cooking |
| `co` | exhaled carbon monoxide, ppm |
| `symptoms_base` | respiratory symptoms at baseline |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `symptoms` | respiratory symptom score |

## Question

What is the average effect of regular use of the improved stove on respiratory symptom score that does not run through exhaled carbon monoxide, that is, with exhaled carbon monoxide kept at the value it would take without the treatment?

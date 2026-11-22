Rural households offered improved cookstoves, with repeated health measurements. The data contain 1,500 rows.

`hh_size`, `female_cook`, `income`, `home_sqm`, `home_age`, `heating_degree`, `owner`, `occupants`, `income_k` and `pool` were recorded at baseline, before `uses`. `uses` was assigned by a computer-generated lottery. `symptoms_base` is the same outcome as `symptoms`, measured once earlier; it was measured before `uses` began. `cook_hours` and `co` were measured after `uses` began and before `symptoms`. `survey_concern` comes from the follow-up survey. Without `uses`, the change from `symptoms_base` to `symptoms` would on average have been the same for households that took `uses` as for comparable households that did not. Nothing unrecorded affects both `co` and `symptoms`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_cook` | primary cook is a woman (1 = yes) |
| `income` | monthly income index |
| `home_sqm` | floor area, m² |
| `home_age` | age of the home, years |
| `heating_degree` | heating degree days, hundreds |
| `owner` | owns the home (1 = yes) |
| `occupants` | occupants |
| `income_k` | household income, $1000s |
| `pool` | has a pool (1 = yes) |
| `uses` | uses the stove regularly (1 = yes) |
| `cook_hours` | daily hours cooking |
| `co` | exhaled carbon monoxide, ppm |
| `symptoms_base` | respiratory symptoms at baseline |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `symptoms` | respiratory symptom score |

## Question

What is the average effect of regular use of the improved stove on respiratory symptom score that does not run through exhaled carbon monoxide, that is, with exhaled carbon monoxide kept at the value it would take without the treatment?

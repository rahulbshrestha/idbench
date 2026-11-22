Rural households offered improved cookstoves, with repeated health measurements. The data contain 1,500 rows.

`hh_size`, `female_cook`, `income`, `home_age`, `home_sqm`, `pool`, `occupants`, `heating_degree`, `owner` and `income_k` were recorded at baseline, before `uses`. `uses` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the household's health, which was not recorded. `co` also depended on the kitchen ventilation, which was not recorded and which also shapes `symptoms`. `symptoms_base` is the same outcome as `symptoms`, measured once earlier; it was measured before `uses` began. `cook_hours` and `co` were measured after `uses` began and before `symptoms`. `survey_concern` comes from the follow-up survey.

`cook_hours` is changed by `uses` and then affects both `co` and `symptoms`: a mediator-outcome confounder that treatment itself moves. The kitchen ventilation, which was not recorded, drives how `co` responds and matters for `symptoms` but not equally for `symptoms_base`: outcome trends differ across mediator groups.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_cook` | primary cook is a woman (1 = yes) |
| `income` | monthly income index |
| `home_age` | age of the home, years |
| `home_sqm` | floor area, m² |
| `pool` | has a pool (1 = yes) |
| `occupants` | occupants |
| `heating_degree` | heating degree days, hundreds |
| `owner` | owns the home (1 = yes) |
| `income_k` | household income, $1000s |
| `uses` | uses the stove regularly (1 = yes) |
| `cook_hours` | daily hours cooking |
| `co` | exhaled carbon monoxide, ppm |
| `symptoms_base` | respiratory symptoms at baseline |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `symptoms` | respiratory symptom score |

## Question

What is the average effect of regular use of the improved stove on respiratory symptom score that does not run through exhaled carbon monoxide, that is, with exhaled carbon monoxide kept at the value it would take without the treatment?

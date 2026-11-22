Rural households offered improved cookstoves, with repeated health measurements. The data contain 1,500 rows.

`hh_size`, `female_cook`, `income`, `heating_degree`, `occupants`, `home_age`, `owner` and `income_k` were recorded at baseline, before `uses`. `uses` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `symptoms_base` is the same outcome as `symptoms`, measured once earlier; households learned their `uses` status before it was measured. `cook_hours` and `co` were measured after `uses` began and before `symptoms`. `survey_concern` comes from the follow-up survey. Without `uses`, the change from `symptoms_base` to `symptoms` would on average have been the same for households that took `uses` as for comparable households that did not. Nothing unrecorded affects both `co` and `symptoms`.

`symptoms_base` was measured after `uses` was known, and treated households had already responded.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_cook` | primary cook is a woman (1 = yes) |
| `income` | monthly income index |
| `heating_degree` | heating degree days, hundreds |
| `occupants` | occupants |
| `home_age` | age of the home, years |
| `owner` | owns the home (1 = yes) |
| `income_k` | household income, $1000s |
| `uses` | uses the stove regularly (1 = yes) |
| `cook_hours` | daily hours cooking |
| `co` | exhaled carbon monoxide, ppm |
| `symptoms_base` | respiratory symptoms at baseline |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `symptoms` | respiratory symptom score |

## Question

What is the average effect on respiratory symptom score of changing exhaled carbon monoxide from its value without the treatment (regular use of the improved stove) to its value with it, for households who receive the treatment?

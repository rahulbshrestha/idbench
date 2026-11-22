Rural households offered improved cookstoves, with repeated health measurements. The data contain 6,000 rows.

`hh_size`, `female_cook`, `income`, `pool`, `occupants`, `home_sqm`, `home_age`, `owner`, `heating_degree` and `income_k` were recorded at baseline, before `uses`. `uses` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `female_cook`, `pool`, `occupants`, `home_sqm` and `home_age`. Nothing else entered the choice. `symptoms_base` is the same outcome as `symptoms`, measured once earlier; households learned their `uses` status before it was measured. `cook_hours` and `co` were measured after `uses` began and before `symptoms`. `survey_concern` was recorded at the follow-up, at the same time as `symptoms`. Without `uses`, the change from `symptoms_base` to `symptoms` would on average have been the same for households that took `uses` as for comparable households that did not. Nothing unrecorded affects both `co` and `symptoms`.

`symptoms_base` was measured after `uses` was known, and treated households had already responded.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_cook` | primary cook is a woman (1 = yes) |
| `income` | monthly income index |
| `pool` | has a pool (1 = yes) |
| `occupants` | occupants |
| `home_sqm` | floor area, m² |
| `home_age` | age of the home, years |
| `owner` | owns the home (1 = yes) |
| `heating_degree` | heating degree days, hundreds |
| `income_k` | household income, $1000s |
| `uses` | uses the stove regularly (1 = yes) |
| `cook_hours` | daily hours cooking |
| `co` | exhaled carbon monoxide, ppm |
| `symptoms_base` | respiratory symptoms at baseline |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `symptoms` | respiratory symptom score |

## Question

What is the average effect of regular use of the improved stove on respiratory symptom score that does not run through exhaled carbon monoxide, that is, with exhaled carbon monoxide kept at the value it would take without the treatment?

A metropolitan water utility that mailed conservation messages during a drought. The data contain 6,000 rows.

`hh_size`, `owner`, `lot_k`, `home_sqm`, `income_k`, `heating_degree`, `home_age`, `occupants` and `pool` were recorded at baseline, before `letter`. `letter` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `owner`, `home_sqm`, `income_k` and `heating_degree`. The choice also depended on the household's conservation ethic, which was not recorded. `water_prev` is the same outcome as `water`, measured once earlier; it was measured before `letter` began. `survey_concern` was recorded at the follow-up, at the same time as `water`.

The effect differs between the kinds of households that take `letter` and those that do not, so the effect on the treated does not extend to the rest. The household's conservation ethic, which was not recorded, matters more for `water` than it did for `water_prev`, and households where the household's conservation ethic is higher take `letter` more often: treated households were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `lot_k` | lot size, 1000 sq ft |
| `home_sqm` | floor area, m² |
| `income_k` | household income, $1000s |
| `heating_degree` | heating degree days, hundreds |
| `home_age` | age of the home, years |
| `occupants` | occupants |
| `pool` | has a pool (1 = yes) |
| `letter` | received the social-comparison letter (1 = yes) |
| `water_prev` | summer water use the year before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `water` | summer water use, 1000 gallons |

## Question

What is the average effect of receiving the social-comparison letter on summer water use across all households?

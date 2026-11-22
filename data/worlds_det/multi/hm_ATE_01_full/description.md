A metropolitan water utility that mailed conservation messages during a drought. The data contain 1,500 rows.

`hh_size`, `owner`, `lot_k`, `home_sqm`, `income_k`, `heating_degree`, `occupants`, `home_age` and `pool` were recorded at baseline, before `letter`. `letter` was assigned by a computer-generated lottery. `water_prev` is the same outcome as `water`, measured once earlier; households learned their `letter` status before it was measured. `survey_concern` comes from the follow-up survey. Without `letter`, the change from `water_prev` to `water` would on average have been the same for households that took `letter` as for comparable households that did not.

`water_prev` was measured after `letter` was known, and treated households had already responded. The effect differs between the kinds of households that take `letter` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `lot_k` | lot size, 1000 sq ft |
| `home_sqm` | floor area, m² |
| `income_k` | household income, $1000s |
| `heating_degree` | heating degree days, hundreds |
| `occupants` | occupants |
| `home_age` | age of the home, years |
| `pool` | has a pool (1 = yes) |
| `letter` | received the social-comparison letter (1 = yes) |
| `water_prev` | summer water use the year before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `water` | summer water use, 1000 gallons |

## Question

What is the average effect of receiving the social-comparison letter on summer water use across all households?

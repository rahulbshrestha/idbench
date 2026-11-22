Utility customers who received home energy reports comparing their use with neighbours'. The data contain 6,000 rows.

`hh_size`, `electric_heat`, `sqft_k`, `income_k`, `pool`, `occupants`, `home_sqm`, `home_age`, `heating_degree` and `owner` were recorded at baseline, before `reports`. `reports` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `electric_heat`, `income_k`, `pool`, `occupants` and `home_sqm`. The choice also depended on the household's energy habits, which was not recorded. `kwh_prev` is the same outcome as `kwh`, measured once earlier; it was measured before `reports` began. `survey_concern` was recorded at the follow-up, at the same time as `kwh`.

The effect differs between the kinds of households that take `reports` and those that do not, so the effect on the treated does not extend to the rest. The household's energy habits, which was not recorded, matters more for `kwh` than it did for `kwh_prev`, and households where the household's energy habits is higher take `reports` more often: treated households were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `electric_heat` | electric heating (1 = yes) |
| `sqft_k` | floor area, 1000 sq ft |
| `income_k` | household income, $1000s |
| `pool` | has a pool (1 = yes) |
| `occupants` | occupants |
| `home_sqm` | floor area, m² |
| `home_age` | age of the home, years |
| `heating_degree` | heating degree days, hundreds |
| `owner` | owns the home (1 = yes) |
| `reports` | received home energy reports (1 = yes) |
| `kwh_prev` | daily kWh the year before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `kwh` | daily kWh |

## Question

What is the average effect of receiving home energy reports on daily kWh across all households?

Utility customers who received home energy reports comparing their use with neighbours'. The data contain 6,000 rows.

`hh_size`, `electric_heat`, `sqft_k`, `pool`, `home_age`, `heating_degree`, `home_sqm`, `occupants` and `owner` were recorded at baseline, before `reports`. `reports` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `electric_heat`, `pool`, `home_age` and `heating_degree`. The choice also depended on the household's energy habits, which was not recorded. `kwh_prev` is the same outcome as `kwh`, measured once earlier; it was measured before `reports` began. `survey_concern` was recorded at the follow-up, at the same time as `kwh`. `reports` has the same effect on `kwh` for every household. Without `reports`, the change from `kwh_prev` to `kwh` would on average have been the same for households that took `reports` as for comparable households that did not.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `electric_heat` | electric heating (1 = yes) |
| `sqft_k` | floor area, 1000 sq ft |
| `pool` | has a pool (1 = yes) |
| `home_age` | age of the home, years |
| `heating_degree` | heating degree days, hundreds |
| `home_sqm` | floor area, m² |
| `occupants` | occupants |
| `owner` | owns the home (1 = yes) |
| `reports` | received home energy reports (1 = yes) |
| `kwh_prev` | daily kWh the year before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `kwh` | daily kWh |

## Question

What is the average effect of receiving home energy reports on daily kWh across all households?

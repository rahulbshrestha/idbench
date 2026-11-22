Household billing records from a national appliance-replacement programme. The data contain 6,000 rows.

`hh_size`, `rural`, `income_idx`, `income_k`, `owner`, `home_age`, `home_sqm`, `heating_degree`, `pool` and `occupants` were recorded at baseline, before `replaced`. `replaced` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `rural`, `income_k`, `owner`, `home_age` and `home_sqm`. The choice also depended on the household's energy habits, which was not recorded. `kwh_prev` is the same outcome as `kwh`, measured once earlier; it was measured before `replaced` began. `survey_concern` was recorded at the follow-up, at the same time as `kwh`. Without `replaced`, the change from `kwh_prev` to `kwh` would on average have been the same for households that took `replaced` as for comparable households that did not.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `rural` | rural household (1 = yes) |
| `income_idx` | income index |
| `income_k` | household income, $1000s |
| `owner` | owns the home (1 = yes) |
| `home_age` | age of the home, years |
| `home_sqm` | floor area, m² |
| `heating_degree` | heating degree days, hundreds |
| `pool` | has a pool (1 = yes) |
| `occupants` | occupants |
| `replaced` | replaced the refrigerator under the programme (1 = yes) |
| `kwh_prev` | monthly kWh before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `kwh` | monthly kWh |

## Question

What is the average effect of replacing the refrigerator under the programme on monthly kWh among the households who actually received it?

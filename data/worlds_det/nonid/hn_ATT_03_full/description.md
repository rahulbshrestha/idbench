Household billing records from a national appliance-replacement programme. The data contain 1,500 rows.

`hh_size`, `rural`, `income_idx`, `heating_degree`, `owner`, `occupants`, `pool`, `home_sqm`, `income_k` and `home_age` were recorded at baseline, before `replaced`. `replaced` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the household's energy habits, which was not recorded. `kwh_prev` is the same outcome as `kwh`, measured once earlier; it was measured before `replaced` began. `survey_concern` comes from the follow-up survey.

The household's energy habits, which was not recorded, matters more for `kwh` than it did for `kwh_prev`, and households where the household's energy habits is higher take `replaced` more often: treated households were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `rural` | rural household (1 = yes) |
| `income_idx` | income index |
| `heating_degree` | heating degree days, hundreds |
| `owner` | owns the home (1 = yes) |
| `occupants` | occupants |
| `pool` | has a pool (1 = yes) |
| `home_sqm` | floor area, m² |
| `income_k` | household income, $1000s |
| `home_age` | age of the home, years |
| `replaced` | replaced the refrigerator under the programme (1 = yes) |
| `kwh_prev` | monthly kWh before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `kwh` | monthly kWh |

## Question

What is the average effect of replacing the refrigerator under the programme on monthly kWh among the households who actually received it?

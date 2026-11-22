Household billing records from a national appliance-replacement programme. The data contain 6,000 rows.

`hh_size`, `rural`, `income_idx`, `income_k`, `occupants`, `heating_degree`, `owner`, `home_age`, `home_sqm` and `pool` were recorded at baseline, before `replaced`. Some households already had `replaced` at the first measurement (`had_new`). Between the two measurements, take-up rose sharply in one group of households (`high_uptake` = 1) and little elsewhere. `kwh_prev` is the same outcome as `kwh`, measured once earlier; it was measured before `replaced` began. `survey_concern` was recorded at the follow-up, at the same time as `kwh`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `rural` | rural household (1 = yes) |
| `income_idx` | income index |
| `income_k` | household income, $1000s |
| `occupants` | occupants |
| `heating_degree` | heating degree days, hundreds |
| `owner` | owns the home (1 = yes) |
| `home_age` | age of the home, years |
| `home_sqm` | floor area, m² |
| `pool` | has a pool (1 = yes) |
| `replaced` | replaced the refrigerator under the programme (1 = yes) |
| `kwh_prev` | monthly kWh before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `kwh` | monthly kWh |
| `high_uptake` | state with a sharp rise in uptake (1 = yes) |
| `had_new` | had an efficient refrigerator at baseline (1 = yes) |

## Question

What is the average effect of replacing the refrigerator under the programme on monthly kWh among the households in states where uptake rose sharply who started the treatment (replacing the refrigerator under the programme) between the two measurements because take-up rose there?

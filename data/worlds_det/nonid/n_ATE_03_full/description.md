Household billing records from a national appliance-replacement programme. The data contain 6,000 rows.

`hh_size`, `rural`, `income_idx`, `home_sqm`, `income_k` and `occupants` were recorded at baseline, before `replaced`. `replaced` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `rural`, `home_sqm` and `income_k`. The choice also depended on the household's energy habits, which was not recorded. `kwh_prev` is the same outcome as `kwh`, measured once earlier; it was measured before `replaced` began. `survey_concern` was recorded at the follow-up, at the same time as `kwh`.

The household's energy habits, which was not recorded, matters more for `kwh` than it did for `kwh_prev`, and households where the household's energy habits is higher take `replaced` more often: treated households were on a steeper path anyway. The effect differs between the kinds of households that take `replaced` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `rural` | rural household (1 = yes) |
| `income_idx` | income index |
| `home_sqm` | floor area, m² |
| `income_k` | household income, $1000s |
| `occupants` | occupants |
| `replaced` | replaced the refrigerator under the programme (1 = yes) |
| `kwh_prev` | monthly kWh before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `kwh` | monthly kWh |

## Question

What is the average effect of replacing the refrigerator under the programme on monthly kWh across all households?

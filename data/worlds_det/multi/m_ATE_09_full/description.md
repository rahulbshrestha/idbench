Utility customers who received home energy reports comparing their use with neighbours'. The data contain 6,000 rows.

`hh_size`, `electric_heat`, `sqft_k`, `home_age`, `heating_degree`, `owner`, `income_k` and `home_sqm` were recorded at baseline, before `reports`. `reports` was assigned by a computer-generated lottery. `kwh_prev` is the same outcome as `kwh`, measured once earlier; households learned their `reports` status before it was measured. `survey_concern` was recorded at the follow-up, at the same time as `kwh`. Without `reports`, the change from `kwh_prev` to `kwh` would on average have been the same for households that took `reports` as for comparable households that did not.

The effect differs between the kinds of households that take `reports` and those that do not, so the effect on the treated does not extend to the rest. `kwh_prev` was measured after `reports` was known, and treated households had already responded.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `electric_heat` | electric heating (1 = yes) |
| `sqft_k` | floor area, 1000 sq ft |
| `home_age` | age of the home, years |
| `heating_degree` | heating degree days, hundreds |
| `owner` | owns the home (1 = yes) |
| `income_k` | household income, $1000s |
| `home_sqm` | floor area, m² |
| `reports` | received home energy reports (1 = yes) |
| `kwh_prev` | daily kWh the year before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `kwh` | daily kWh |

## Question

What is the average effect of receiving home energy reports on daily kWh across all households?

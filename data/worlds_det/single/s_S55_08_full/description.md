An electric utility pilot with time-varying prices and in-home energy displays. The data contain 6,000 rows.

`hh_size`, `owner`, `sqft_k`, `heating_degree`, `income_k`, `home_sqm` and `pool` were recorded at baseline, before `installed`. `display_offer` records whether the household was offered an in-home display. It was determined by chance. `price_alert` records whether the household received a separate reminder aimed at `awareness`, assigned by a separate lottery. `installed` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `owner`, `heating_degree`, `income_k` and `display_offer`. The choice also depended on the household's energy habits, which was not recorded. `awareness` also depended on the household's interest in technology, which was not recorded and which also shapes `kwh`. `kwh_prev` is the same outcome as `kwh`, measured once earlier; it was measured before `installed` began. `alerts_read` and `awareness` were measured after `installed` began and before `kwh`. `survey_concern` was recorded at the follow-up, at the same time as `kwh`. Apart from its effect on `installed`, `display_offer` has no effect on `kwh`. No household is less likely to take `installed` because of `display_offer`. `installed` has the same effect on `kwh` for every household. Apart from its effect on `awareness`, `price_alert` has no effect on `kwh`.

The household's interest in technology, which was not recorded, drives how `awareness` responds and matters for `kwh` but not equally for `kwh_prev`: outcome trends differ across mediator groups. `alerts_read` is changed by `installed` and then affects both `awareness` and `kwh`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `sqft_k` | floor area, 1000 sq ft |
| `heating_degree` | heating degree days, hundreds |
| `income_k` | household income, $1000s |
| `home_sqm` | floor area, m² |
| `pool` | has a pool (1 = yes) |
| `display_offer` | offered an in-home display (1 = yes) |
| `price_alert` | signed up for text price alerts (1 = yes) |
| `installed` | installed the display (1 = yes) |
| `alerts_read` | price alerts read |
| `awareness` | energy-awareness score |
| `kwh_prev` | monthly kWh the year before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `kwh` | monthly kWh |

## Question

What is the average effect on monthly kWh of changing energy-awareness score from its value without the treatment (installing the in-home display) to its value with it, for households who receive the treatment?

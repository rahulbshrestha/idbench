An electric utility pilot with time-varying prices and in-home energy displays. The data contain 6,000 rows.

`hh_size`, `owner`, `sqft_k`, `pool` and `home_age` were recorded at baseline, before `installed`. `display_offer` records whether the household was offered an in-home display. It was determined by chance. `price_alert` records whether the household received a separate reminder aimed at `awareness`, assigned by a separate lottery. `installed` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `owner` and `pool`. The choice also depended on the household's energy habits, which was not recorded. `awareness` also depended on the household's interest in technology, which was not recorded and which also shapes `kwh`. `kwh_prev` is the same outcome as `kwh`, measured once earlier; it was measured before `installed` began. `alerts_read` and `awareness` were measured after `installed` began and before `kwh`. `survey_concern` was recorded at the follow-up, at the same time as `kwh`. Apart from its effect on `installed`, `display_offer` has no effect on `kwh`. No household is less likely to take `installed` because of `display_offer`. Apart from its effect on `awareness`, `price_alert` has no effect on `kwh`.

The household's interest in technology, which was not recorded, drives how `awareness` responds and matters for `kwh` but not equally for `kwh_prev`: outcome trends differ across mediator groups. `alerts_read` is changed by `installed` and then affects both `awareness` and `kwh`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `sqft_k` | floor area, 1000 sq ft |
| `pool` | has a pool (1 = yes) |
| `home_age` | age of the home, years |
| `display_offer` | offered an in-home display (1 = yes) |
| `price_alert` | signed up for text price alerts (1 = yes) |
| `installed` | installed the display (1 = yes) |
| `alerts_read` | price alerts read |
| `awareness` | energy-awareness score |
| `kwh_prev` | monthly kWh the year before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `kwh` | monthly kWh |

## Question

What is the average effect of installing the in-home display on monthly kWh that does not run through energy-awareness score, that is, with energy-awareness score kept at the value it would take without the treatment?

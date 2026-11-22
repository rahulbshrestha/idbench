An electric utility pilot with time-varying prices and in-home energy displays. The data contain 1,500 rows.

`hh_size`, `owner`, `sqft_k`, `home_sqm`, `occupants`, `home_age`, `income_k` and `pool` were recorded at baseline, before `installed`. `display_offer` records whether the household was offered an in-home display. It was determined by chance. `price_alert` records whether the household received a separate reminder aimed at `awareness`, assigned by a separate lottery. `installed` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `kwh_prev` is the same outcome as `kwh`, measured once earlier; it was measured before `installed` began. `alerts_read` and `awareness` were measured after `installed` began and before `kwh`. `survey_concern` comes from the follow-up survey. Apart from its effect on `installed`, `display_offer` has no effect on `kwh`. No household is less likely to take `installed` because of `display_offer`. Without `installed`, the change from `kwh_prev` to `kwh` would on average have been the same for households that took `installed` as for comparable households that did not. Nothing unrecorded affects both `awareness` and `kwh`. Apart from its effect on `awareness`, `price_alert` has no effect on `kwh`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `sqft_k` | floor area, 1000 sq ft |
| `home_sqm` | floor area, m² |
| `occupants` | occupants |
| `home_age` | age of the home, years |
| `income_k` | household income, $1000s |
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

What is the average effect of installing the in-home display on monthly kWh that does not run through energy-awareness score, that is, with energy-awareness score kept at the value it would take without the treatment?

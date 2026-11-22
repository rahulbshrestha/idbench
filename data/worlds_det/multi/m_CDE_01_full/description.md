An electric utility pilot with time-varying prices and in-home energy displays. The data contain 6,000 rows.

`hh_size`, `owner`, `sqft_k`, `heating_degree` and `pool` were recorded at baseline, before `installed`. `display_offer` records whether the household was offered an in-home display. It was determined by chance. `price_alert` records whether the household received a separate reminder aimed at `awareness`, assigned by a separate lottery. `installed` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `owner`, `heating_degree` and `display_offer`. Nothing else entered the choice. `alerts_read` and `awareness` were measured after `installed` began and before `kwh`. `survey_concern` was recorded at the follow-up, at the same time as `kwh`. Apart from its effect on `installed`, `display_offer` has no effect on `kwh`. No household is less likely to take `installed` because of `display_offer`. `installed` has the same effect on `kwh` for every household. Nothing unrecorded affects both `awareness` and `kwh`. Apart from its effect on `awareness`, `price_alert` has no effect on `kwh`.

Treatment was not randomized: `installed` was chosen by the people involved; it depends on `hh_size`, `owner`, `heating_degree` and `display_offer`. `awareness` was not assigned at random; it follows from `installed`, `hh_size`, `alerts_read` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `sqft_k` | floor area, 1000 sq ft |
| `heating_degree` | heating degree days, hundreds |
| `pool` | has a pool (1 = yes) |
| `display_offer` | offered an in-home display (1 = yes) |
| `price_alert` | signed up for text price alerts (1 = yes) |
| `installed` | installed the display (1 = yes) |
| `alerts_read` | price alerts read |
| `awareness` | energy-awareness score |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `kwh` | monthly kWh |

## Question

If energy-awareness score were held at 5.6 for everyone, what would be the average effect of installing the in-home display on monthly kWh?

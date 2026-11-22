An electric utility pilot with time-varying prices and in-home energy displays. The data contain 6,000 rows.

`hh_size`, `owner`, `sqft_k`, `pool` and `income_k` were recorded at baseline, before `installed`. `display_offer` records whether the household was offered an in-home display. `installed` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `owner`, `pool` and `display_offer`. The choice also depended on the household's energy habits, which was not recorded. `kwh_prev` is the same outcome as `kwh`, measured once earlier; households learned their `installed` status before it was measured. `alerts_read` and `awareness` were measured after `installed` began and before `kwh`. `survey_concern` was recorded at the follow-up, at the same time as `kwh`. Apart from its effect on `installed`, `display_offer` has no effect on `kwh`. No household is less likely to take `installed` because of `display_offer`. `installed` has the same effect on `kwh` for every household. Without `installed`, the change from `kwh_prev` to `kwh` would on average have been the same for households that took `installed` as for comparable households that did not. `installed` affects `kwh` only through `awareness`. Nothing unrecorded affects both `awareness` and `kwh`.

`display_offer` was not handed out at random: households where the household's energy habits, which was not recorded, is higher were more likely to get it, and the household's energy habits also raises `kwh`. `kwh_prev` was measured after `installed` was known, and treated households had already responded.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `sqft_k` | floor area, 1000 sq ft |
| `pool` | has a pool (1 = yes) |
| `income_k` | household income, $1000s |
| `display_offer` | offered an in-home display (1 = yes) |
| `installed` | installed the display (1 = yes) |
| `alerts_read` | price alerts read |
| `awareness` | energy-awareness score |
| `kwh_prev` | monthly kWh the year before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `kwh` | monthly kWh |

## Question

What is the average effect of installing the in-home display on monthly kWh among the households who actually received it?

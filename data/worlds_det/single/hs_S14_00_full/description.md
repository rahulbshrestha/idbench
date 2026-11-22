An electric utility pilot with time-varying prices and in-home energy displays. The data contain 1,500 rows.

`hh_size`, `owner`, `sqft_k`, `home_age`, `home_sqm`, `income_k`, `heating_degree` and `occupants` were recorded at baseline, before `installed`. `display_offer` records whether the household was offered an in-home display. It was determined by chance. `installed` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the household's energy habits, which was not recorded. `kwh_prev` is the same outcome as `kwh`, measured once earlier; it was measured before `installed` began. `alerts_read` and `awareness` were measured after `installed` began and before `kwh`. `survey_concern` comes from the follow-up survey. No household is less likely to take `installed` because of `display_offer`. `installed` has the same effect on `kwh` for every household. `installed` affects `kwh` only through `awareness`. Nothing unrecorded affects both `awareness` and `kwh`.

The household's energy habits, which was not recorded, matters more for `kwh` than it did for `kwh_prev`, and households where the household's energy habits is higher take `installed` more often: treated households were on a steeper path anyway. `display_offer` changes `kwh` directly, whether or not the household takes `installed`. `display_offer` affects `kwh` but not `kwh_prev`, and it also drives `installed`: the outcome changed differently for treated and untreated households.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `sqft_k` | floor area, 1000 sq ft |
| `home_age` | age of the home, years |
| `home_sqm` | floor area, m² |
| `income_k` | household income, $1000s |
| `heating_degree` | heating degree days, hundreds |
| `occupants` | occupants |
| `display_offer` | offered an in-home display (1 = yes) |
| `installed` | installed the display (1 = yes) |
| `alerts_read` | price alerts read |
| `awareness` | energy-awareness score |
| `kwh_prev` | monthly kWh the year before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `kwh` | monthly kWh |

## Question

What is the average effect of installing the in-home display on monthly kWh across all households?

An electric utility pilot with time-varying prices and in-home energy displays. The data contain 6,000 rows.

`hh_size`, `owner`, `sqft_k`, `heating_degree`, `home_age`, `income_k`, `pool`, `occupants` and `home_sqm` were recorded at baseline, before `installed`. `display_offer` records whether the household was offered an in-home display. It was determined by chance. `installed` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `owner`, `heating_degree`, `home_age`, `income_k` and `display_offer`. The choice also depended on the household's energy habits, which was not recorded. `survey_concern` was recorded at the follow-up, at the same time as `kwh`. Apart from its effect on `installed`, `display_offer` has no effect on `kwh`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `sqft_k` | floor area, 1000 sq ft |
| `heating_degree` | heating degree days, hundreds |
| `home_age` | age of the home, years |
| `income_k` | household income, $1000s |
| `pool` | has a pool (1 = yes) |
| `occupants` | occupants |
| `home_sqm` | floor area, m² |
| `display_offer` | offered an in-home display (1 = yes) |
| `installed` | installed the display (1 = yes) |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `kwh` | monthly kWh |

## Question

By how much does installing the in-home display shift the 75th percentile of monthly kWh, comparing everyone receiving it with no one receiving it?

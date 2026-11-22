A metropolitan water utility that mailed conservation messages during a drought. The data contain 6,000 rows.

`hh_size`, `owner`, `lot_k`, `pool`, `home_age`, `home_sqm` and `occupants` were recorded at baseline, before `letter`. `letter` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `owner`, `pool` and `home_age`. The choice also depended on the household's conservation ethic, which was not recorded. `water_prev` is the same outcome as `water`, measured once earlier; it was measured before `letter` began. `survey_concern` was recorded at the follow-up, at the same time as `water`. `letter` has the same effect on `water` for every household. Without `letter`, the change from `water_prev` to `water` would on average have been the same for households that took `letter` as for comparable households that did not.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `lot_k` | lot size, 1000 sq ft |
| `pool` | has a pool (1 = yes) |
| `home_age` | age of the home, years |
| `home_sqm` | floor area, m² |
| `occupants` | occupants |
| `letter` | received the social-comparison letter (1 = yes) |
| `water_prev` | summer water use the year before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `water` | summer water use, 1000 gallons |

## Question

What is the average effect of receiving the social-comparison letter on summer water use across all households?

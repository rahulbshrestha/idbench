A metropolitan water utility that mailed conservation messages during a drought. The data contain 1,500 rows.

`hh_size`, `owner`, `lot_k`, `heating_degree`, `income_k`, `home_sqm` and `occupants` were recorded at baseline, before `letter`. `letter` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the household's conservation ethic, which was not recorded. `water_prev` is the same outcome as `water`, measured once earlier; it was measured before `letter` began. `survey_concern` comes from the follow-up survey. Without `letter`, the change from `water_prev` to `water` would on average have been the same for households that took `letter` as for comparable households that did not.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `lot_k` | lot size, 1000 sq ft |
| `heating_degree` | heating degree days, hundreds |
| `income_k` | household income, $1000s |
| `home_sqm` | floor area, m² |
| `occupants` | occupants |
| `letter` | received the social-comparison letter (1 = yes) |
| `water_prev` | summer water use the year before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `water` | summer water use, 1000 gallons |

## Question

What is the average effect of receiving the social-comparison letter on summer water use among the households who actually received it?

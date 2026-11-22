Precinct election returns in a province that sited wind turbines under a green-energy law. The data contain 8,000 rows.

`rural_share`, `farm` and `income_k` were recorded at enrolment. `wind_speed` measures how easy it was for the precinct to obtain a high `turbines`; it varies continuously across precincts. `turbines` was chosen by the precincts and the staff working with them, taking account of `rural_share` and `wind_speed`. `inc_prev` is the same outcome as `inc_share`, measured once earlier; it was measured before any `turbines`.

The precinct's attachment to the landscape, which was not recorded, matters more for `inc_share` than it did for `inc_prev`, and precincts where the precinct's attachment to the landscape is higher take higher doses: high-dose precincts were on a steeper path anyway. The dose was not randomized: `turbines` was chosen by the people involved; it depends on `rural_share`, `wind_speed` and the precinct's attachment to the landscape, which was not recorded. The precinct's attachment to the landscape, which was not recorded, raises both `turbines` and `inc_share`.

## Variables

| Column | Meaning |
|---|---|
| `rural_share` | rural share, % |
| `farm` | farming precinct (1 = yes) |
| `income_k` | median income, $1000s |
| `wind_speed` | average wind speed, m/s |
| `turbines` | turbines within 3 km |
| `inc_prev` | governing party's share at the previous election |
| `inc_share` | governing party's share, % |

## Question

Comparing two points on the dose-response curve of the turbines within 3 km: what is the average governing party's share if the turbines within 3 km were set to 6.0 for every precinct, minus the average if it were set to 2.0?

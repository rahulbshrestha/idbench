Voter files from a city that demolished large public-housing projects, displacing their residents. The data contain 6,000 rows.

`age`, `homeowner`, `income_k`, `rural`, `religious`, `ideology`, `news_trust`, `income_band` and `foreign_born_share` were recorded at baseline, before `near_project`. `near_project` was chosen by the voters and the staff working with them; the choice took account of `age`, `homeowner`, `rural`, `religious` and `ideology`. The choice also depended on the voter's political engagement, which was not recorded. `turnout_prev` is the same outcome as `turnout`, measured once earlier; it was measured before `near_project` began. `followup_mood` was recorded at the follow-up, at the same time as `turnout`.

The voter's political engagement, which was not recorded, matters more for `turnout` than it did for `turnout_prev`, and voters where the voter's political engagement is higher take `near_project` more often: treated voters were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `homeowner` | owns a home (1 = yes) |
| `income_k` | household income, $1000s |
| `rural` | lives in a rural area (1 = yes) |
| `religious` | religious (1 = yes) |
| `ideology` | self-placed ideology, 1–7 |
| `news_trust` | trust in news media, 1–5 |
| `income_band` | household income band, 1–10 |
| `foreign_born_share` | foreign-born share of the area, % |
| `near_project` | lived within 1 km of a demolished project (1 = yes) |
| `turnout_prev` | turnout propensity at the previous election |
| `followup_mood` | mood at follow-up, 1–5 |
| `turnout` | turnout propensity, % |

## Question

What is the average effect of living near a demolished housing project on turnout propensity among the voters who actually received it?

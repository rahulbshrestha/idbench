Voter files from a city that demolished large public-housing projects, displacing their residents. The data contain 3,000 rows.

`age`, `homeowner`, `income_k`, `income_band`, `religious`, `contact_score`, `ideology`, `rural` and `news_trust` were recorded at baseline, before `near_project`. `closeness` measures how close the voter lived to a demolished project; it varies continuously across voters. It is unrelated to the voter's unrecorded characteristics. `near_project` was chosen by the voters and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `turnout_prev` is the same outcome as `turnout`, measured once earlier; it was measured before `near_project` began. `followup_mood` comes from the follow-up survey. Apart from its effect on `near_project`, `closeness` has no effect on `turnout`. No voter is less likely to take `near_project` because of `closeness`. `near_project` has the same effect on `turnout` for every voter. Without `near_project`, the change from `turnout_prev` to `turnout` would on average have been the same for voters that took `near_project` as for comparable voters that did not.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `homeowner` | owns a home (1 = yes) |
| `income_k` | household income, $1000s |
| `income_band` | household income band, 1–10 |
| `religious` | religious (1 = yes) |
| `contact_score` | contact with outgroups, 1–5 |
| `ideology` | self-placed ideology, 1–7 |
| `rural` | lives in a rural area (1 = yes) |
| `news_trust` | trust in news media, 1–5 |
| `closeness` | closeness to a demolished project (higher = closer) |
| `near_project` | lived within 1 km of a demolished project (1 = yes) |
| `turnout_prev` | turnout propensity at the previous election |
| `followup_mood` | mood at follow-up, 1–5 |
| `turnout` | turnout propensity, % |

## Question

What is the average effect of living near a demolished housing project on turnout propensity across all voters?

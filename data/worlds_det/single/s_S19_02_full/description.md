Voter files from a city that demolished large public-housing projects, displacing their residents. The data contain 12,000 rows.

`age`, `homeowner`, `income_k`, `news_trust`, `ideology`, `rural`, `religious`, `contact_score`, `foreign_born_share` and `income_band` were recorded at baseline, before `near_project`. `closeness` measures how close the voter lived to a demolished project; it varies continuously across voters. It is unrelated to the voter's unrecorded characteristics. `near_project` was chosen by the voters and the staff working with them; the choice took account of `age`, `homeowner`, `news_trust`, `ideology`, `rural`, `religious` and `closeness`. The choice also depended on the voter's political engagement, which was not recorded. `turnout_prev` is the same outcome as `turnout`, measured once earlier; it was measured before `near_project` began. `followup_mood` was recorded at the follow-up, at the same time as `turnout`. Apart from its effect on `near_project`, `closeness` has no effect on `turnout`. No voter is less likely to take `near_project` because of `closeness`.

The effect differs between the kinds of voters that take `near_project` and those that do not, so the effect on the treated does not extend to the rest. The effect differs across voters (it varies with `homeowner` and the voter's political engagement), so the complier effect is not the population effect. The voter's political engagement, which was not recorded, matters more for `turnout` than it did for `turnout_prev`, and voters where the voter's political engagement is higher take `near_project` more often: treated voters were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `homeowner` | owns a home (1 = yes) |
| `income_k` | household income, $1000s |
| `news_trust` | trust in news media, 1–5 |
| `ideology` | self-placed ideology, 1–7 |
| `rural` | lives in a rural area (1 = yes) |
| `religious` | religious (1 = yes) |
| `contact_score` | contact with outgroups, 1–5 |
| `foreign_born_share` | foreign-born share of the area, % |
| `income_band` | household income band, 1–10 |
| `closeness` | closeness to a demolished project (higher = closer) |
| `near_project` | lived within 1 km of a demolished project (1 = yes) |
| `turnout_prev` | turnout propensity at the previous election |
| `followup_mood` | mood at follow-up, 1–5 |
| `turnout` | turnout propensity, % |

## Question

What is the average effect of living near a demolished housing project on turnout propensity across all voters?

Voter files from a city that demolished large public-housing projects, displacing their residents. The data contain 6,000 rows.

`age`, `homeowner`, `income_k`, `religious`, `foreign_born_share` and `contact_score` were recorded at baseline, before `near_project`. Some voters already had `near_project` at the first measurement (`near_before`). Between the two measurements, take-up rose sharply in one group of voters (`ward_hit` = 1) and little elsewhere. `turnout_prev` is the same outcome as `turnout`, measured once earlier; it was measured before `near_project` began. `followup_mood` was recorded at the follow-up, at the same time as `turnout`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `homeowner` | owns a home (1 = yes) |
| `income_k` | household income, $1000s |
| `religious` | religious (1 = yes) |
| `foreign_born_share` | foreign-born share of the area, % |
| `contact_score` | contact with outgroups, 1–5 |
| `near_project` | lived within 1 km of a demolished project (1 = yes) |
| `turnout_prev` | turnout propensity at the previous election |
| `followup_mood` | mood at follow-up, 1–5 |
| `turnout` | turnout propensity, % |
| `ward_hit` | ward with large demolitions (1 = yes) |
| `near_before` | lived near a project already slated at the first election (1 = yes) |

## Question

What is the average effect of living near a demolished housing project on turnout propensity among the voters in wards with large demolitions who started the treatment (living near a demolished housing project) between the two measurements because take-up rose there?

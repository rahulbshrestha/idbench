Rural communities in which local leaders were offered training in alternative dispute resolution. The data contain 6,000 rows.

`pop_k`, `plantation`, `road_km`, `party_id`, `precinct_density`, `union_hh`, `news_days`, `registered_years`, `church` and `homeowner` were recorded at baseline, before `trained`. `assigned` records whether the community was assigned to the training. It was determined by chance. `trained` was assigned by a computer-generated lottery. `interest_followup` was recorded at the follow-up, at the same time as `violence`. Apart from its effect on `trained`, `assigned` has no effect on `violence`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, hundreds |
| `plantation` | near a plantation (1 = yes) |
| `road_km` | km to a road |
| `party_id` | party identification, 1–7 |
| `precinct_density` | precinct population density, log |
| `union_hh` | union household (1 = yes) |
| `news_days` | days a week following the news |
| `registered_years` | years registered to vote |
| `church` | attends religious services weekly (1 = yes) |
| `homeowner` | owns a home (1 = yes) |
| `assigned` | community assigned to the training (1 = yes) |
| `trained` | leaders completed the training (1 = yes) |
| `interest_followup` | political interest at follow-up, 1–4 |
| `violence` | violent incidents per 1000 |

## Question

By how much does completing the dispute-resolution training shift the 75th percentile of violent incidents per 1000, comparing everyone receiving it with no one receiving it?

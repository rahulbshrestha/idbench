Rural communities in which local leaders were offered training in alternative dispute resolution. The data contain 6,000 rows.

`pop_k`, `plantation`, `road_km`, `registered_years`, `precinct_density`, `party_id`, `homeowner`, `union_hh`, `news_days` and `church` were recorded at baseline, before `trained`. `trained` was chosen by the communities and the staff working with them; the choice took account of `pop_k`, `plantation`, `registered_years`, `precinct_density`, `party_id` and `homeowner`. The choice also depended on the community's cohesion, which was not recorded. `violence_base` is the same outcome as `violence`, measured once earlier; it was measured before `trained` began. `meetings` and `resolved` were measured after `trained` began and before `violence`. `interest_followup` was recorded at the follow-up, at the same time as `violence`. Nothing unrecorded affects both `resolved` and `violence`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, hundreds |
| `plantation` | near a plantation (1 = yes) |
| `road_km` | km to a road |
| `registered_years` | years registered to vote |
| `precinct_density` | precinct population density, log |
| `party_id` | party identification, 1–7 |
| `homeowner` | owns a home (1 = yes) |
| `union_hh` | union household (1 = yes) |
| `news_days` | days a week following the news |
| `church` | attends religious services weekly (1 = yes) |
| `trained` | leaders completed the training (1 = yes) |
| `meetings` | community meetings held |
| `resolved` | share of disputes resolved, % |
| `violence_base` | violent incidents at baseline |
| `interest_followup` | political interest at follow-up, 1–4 |
| `violence` | violent incidents per 1000 |

## Question

What is the average effect on violent incidents per 1000 of changing share of disputes resolved from its value without the treatment (completing the dispute-resolution training) to its value with it, for communities who receive the treatment?

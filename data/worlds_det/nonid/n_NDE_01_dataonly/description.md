Rural communities in which local leaders were offered training in alternative dispute resolution. The data contain 6,000 rows.

`pop_k`, `plantation`, `road_km`, `church`, `party_id`, `union_hh`, `precinct_density`, `news_days` and `homeowner` were recorded at baseline, before `trained`. `trained` was chosen by the communities and the staff working with them; the choice took account of `pop_k`, `plantation`, `church`, `party_id` and `union_hh`. The choice also depended on the community's cohesion, which was not recorded. `violence_base` is the same outcome as `violence`, measured once earlier; it was measured before `trained` began. `meetings` and `resolved` were measured after `trained` began and before `violence`. `interest_followup` was recorded at the follow-up, at the same time as `violence`. Nothing unrecorded affects both `resolved` and `violence`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, hundreds |
| `plantation` | near a plantation (1 = yes) |
| `road_km` | km to a road |
| `church` | attends religious services weekly (1 = yes) |
| `party_id` | party identification, 1–7 |
| `union_hh` | union household (1 = yes) |
| `precinct_density` | precinct population density, log |
| `news_days` | days a week following the news |
| `homeowner` | owns a home (1 = yes) |
| `trained` | leaders completed the training (1 = yes) |
| `meetings` | community meetings held |
| `resolved` | share of disputes resolved, % |
| `violence_base` | violent incidents at baseline |
| `interest_followup` | political interest at follow-up, 1–4 |
| `violence` | violent incidents per 1000 |

## Question

What is the average effect of completing the dispute-resolution training on violent incidents per 1000 that does not run through share of disputes resolved, that is, with share of disputes resolved kept at the value it would take without the treatment?

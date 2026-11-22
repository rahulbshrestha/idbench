Rural communities in which local leaders were offered training in alternative dispute resolution. The data contain 6,000 rows.

`pop_k`, `plantation`, `road_km`, `news_days`, `union_hh`, `homeowner`, `precinct_density`, `church` and `party_id` were recorded at baseline, before `trained`. `trained` was assigned by a computer-generated lottery. `violence_base` is the same outcome as `violence`, measured once earlier; it was measured before `trained` began. `meetings` and `resolved` were measured after `trained` began and before `violence`. `interest_followup` was recorded at the follow-up, at the same time as `violence`. Without `trained`, the change from `violence_base` to `violence` would on average have been the same for communities that took `trained` as for comparable communities that did not. Nothing unrecorded affects both `resolved` and `violence`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, hundreds |
| `plantation` | near a plantation (1 = yes) |
| `road_km` | km to a road |
| `news_days` | days a week following the news |
| `union_hh` | union household (1 = yes) |
| `homeowner` | owns a home (1 = yes) |
| `precinct_density` | precinct population density, log |
| `church` | attends religious services weekly (1 = yes) |
| `party_id` | party identification, 1–7 |
| `trained` | leaders completed the training (1 = yes) |
| `meetings` | community meetings held |
| `resolved` | share of disputes resolved, % |
| `violence_base` | violent incidents at baseline |
| `interest_followup` | political interest at follow-up, 1–4 |
| `violence` | violent incidents per 1000 |

## Question

What is the average effect on violent incidents per 1000 of changing share of disputes resolved from its value without the treatment (completing the dispute-resolution training) to its value with it, for communities who receive the treatment?

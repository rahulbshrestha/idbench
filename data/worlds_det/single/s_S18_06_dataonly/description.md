Rural communities in which local leaders were offered training in alternative dispute resolution. The data contain 6,000 rows.

`pop_k`, `plantation`, `road_km`, `precinct_density`, `registered_years`, `church`, `homeowner`, `union_hh`, `party_id` and `news_days` were recorded at baseline, before `trained`. `assigned` records whether the community was assigned to the training. It was determined by chance. `trained` was chosen by the communities and the staff working with them; the choice took account of `pop_k`, `plantation`, `precinct_density`, `registered_years`, `church`, `homeowner` and `assigned`. Nothing else entered the choice. `violence_base` is the same outcome as `violence`, measured once earlier; it was measured before `trained` began. `meetings` and `resolved` were measured after `trained` began and before `violence`. `interest_followup` was recorded at the follow-up, at the same time as `violence`. Apart from its effect on `trained`, `assigned` has no effect on `violence`. No community is less likely to take `trained` because of `assigned`. `trained` has the same effect on `violence` for every community. Without `trained`, the change from `violence_base` to `violence` would on average have been the same for communities that took `trained` as for comparable communities that did not. `trained` affects `violence` only through `resolved`. Nothing unrecorded affects both `resolved` and `violence`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, hundreds |
| `plantation` | near a plantation (1 = yes) |
| `road_km` | km to a road |
| `precinct_density` | precinct population density, log |
| `registered_years` | years registered to vote |
| `church` | attends religious services weekly (1 = yes) |
| `homeowner` | owns a home (1 = yes) |
| `union_hh` | union household (1 = yes) |
| `party_id` | party identification, 1–7 |
| `news_days` | days a week following the news |
| `assigned` | community assigned to the training (1 = yes) |
| `trained` | leaders completed the training (1 = yes) |
| `meetings` | community meetings held |
| `resolved` | share of disputes resolved, % |
| `violence_base` | violent incidents at baseline |
| `interest_followup` | political interest at follow-up, 1–4 |
| `violence` | violent incidents per 1000 |

## Question

What is the average effect of completing the dispute-resolution training on violent incidents per 1000 across all communities?

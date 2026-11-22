Rural communities in which local leaders were offered training in alternative dispute resolution. The data contain 6,000 rows.

`pop_k`, `plantation`, `road_km`, `union_hh`, `registered_years`, `party_id`, `church`, `homeowner`, `news_days` and `precinct_density` were recorded at baseline, before `trained`. `trained` was chosen by the communities and the staff working with them; the choice took account of `pop_k`, `plantation`, `union_hh`, `registered_years`, `party_id` and `church`. Nothing else entered the choice. `violence_base` is the same outcome as `violence`, measured once earlier; communities learned their `trained` status before it was measured. `meetings` and `resolved` were measured after `trained` began and before `violence`. `interest_followup` was recorded at the follow-up, at the same time as `violence`. Without `trained`, the change from `violence_base` to `violence` would on average have been the same for communities that took `trained` as for comparable communities that did not. Nothing unrecorded affects both `resolved` and `violence`.

`violence_base` was measured after `trained` was known, and treated communities had already responded.

## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, hundreds |
| `plantation` | near a plantation (1 = yes) |
| `road_km` | km to a road |
| `union_hh` | union household (1 = yes) |
| `registered_years` | years registered to vote |
| `party_id` | party identification, 1–7 |
| `church` | attends religious services weekly (1 = yes) |
| `homeowner` | owns a home (1 = yes) |
| `news_days` | days a week following the news |
| `precinct_density` | precinct population density, log |
| `trained` | leaders completed the training (1 = yes) |
| `meetings` | community meetings held |
| `resolved` | share of disputes resolved, % |
| `violence_base` | violent incidents at baseline |
| `interest_followup` | political interest at follow-up, 1–4 |
| `violence` | violent incidents per 1000 |

## Question

What is the average effect of completing the dispute-resolution training on violent incidents per 1000 that does not run through share of disputes resolved, that is, with share of disputes resolved kept at the value it would take without the treatment?

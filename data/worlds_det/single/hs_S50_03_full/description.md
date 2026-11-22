Rural communities in which local leaders were offered training in alternative dispute resolution. The data contain 1,500 rows.

`pop_k`, `plantation`, `road_km`, `church`, `party_id`, `union_hh`, `news_days`, `registered_years`, `precinct_density` and `homeowner` were recorded at baseline, before `trained`. `trained` was chosen by the communities and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `meetings` and `resolved` were measured after `trained` began and before `violence`. `interest_followup` comes from the follow-up survey. Nothing unrecorded affects both `resolved` and `violence`.

Treatment was not randomized: `trained` was chosen by the people involved; it depends on `pop_k`, `plantation`, `church`, `party_id`, `union_hh` and `news_days`. `resolved` was not assigned at random; it follows from `trained`, `pop_k`, `meetings` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, hundreds |
| `plantation` | near a plantation (1 = yes) |
| `road_km` | km to a road |
| `church` | attends religious services weekly (1 = yes) |
| `party_id` | party identification, 1–7 |
| `union_hh` | union household (1 = yes) |
| `news_days` | days a week following the news |
| `registered_years` | years registered to vote |
| `precinct_density` | precinct population density, log |
| `homeowner` | owns a home (1 = yes) |
| `trained` | leaders completed the training (1 = yes) |
| `meetings` | community meetings held |
| `resolved` | share of disputes resolved, % |
| `interest_followup` | political interest at follow-up, 1–4 |
| `violence` | violent incidents per 1000 |

## Question

If share of disputes resolved were held at 78.0 for everyone, what would be the average effect of completing the dispute-resolution training on violent incidents per 1000?

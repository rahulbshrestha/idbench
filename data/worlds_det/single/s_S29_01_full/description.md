Municipal election returns in a country with frequent close mayoral races. The data contain 6,000 rows.

`pop_k`, `urban`, `income_idx`, `news_days`, `union_hh`, `registered_years`, `homeowner`, `party_id`, `church` and `precinct_density` were recorded at baseline, before `incumbent`. `margin` is the party's vote margin at the previous election; a margin of 0.0 separates winning from losing. `incumbent` was given to every municipality with `margin` at or above 0.0 and to no municipality below it. `interest_followup` was recorded at the follow-up, at the same time as `vote_share`. Nothing else changes for municipalities at the cutoff of `margin`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `urban` | urban municipality (1 = yes) |
| `income_idx` | income index |
| `news_days` | days a week following the news |
| `union_hh` | union household (1 = yes) |
| `registered_years` | years registered to vote |
| `homeowner` | owns a home (1 = yes) |
| `party_id` | party identification, 1–7 |
| `church` | attends religious services weekly (1 = yes) |
| `precinct_density` | precinct population density, log |
| `margin` | party's margin at the previous election, pp |
| `incumbent` | party held the mayor's office (1 = yes) |
| `interest_followup` | political interest at follow-up, 1–4 |
| `vote_share` | party's vote share, % |

## Question

What is the average effect of holding the mayor's office on party's vote share for all municipalities exactly at the threshold value 0.0 of the party's margin at the previous election (every such municipality, whatever its treatment would have been)?

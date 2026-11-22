Municipal election returns in a country with frequent close mayoral races. The data contain 6,000 rows.

`pop_k`, `urban`, `income_idx`, `news_days`, `precinct_density`, `party_id`, `homeowner`, `registered_years`, `union_hh` and `church` were recorded at baseline, before `incumbent`. `margin` is the party's vote margin at the previous election; a margin of 0.0 separates winning from losing. `incumbent` was chosen by the municipalities and the staff working with them; the choice took account of `pop_k`, `urban`, `news_days`, `precinct_density`, `party_id`, `homeowner` and whether `margin` is at or above the cutoff 0.0. The choice also depended on the party's local strength, which was not recorded. `interest_followup` was recorded at the follow-up, at the same time as `vote_share`. Nothing else changes for municipalities at the cutoff of `margin`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `urban` | urban municipality (1 = yes) |
| `income_idx` | income index |
| `news_days` | days a week following the news |
| `precinct_density` | precinct population density, log |
| `party_id` | party identification, 1–7 |
| `homeowner` | owns a home (1 = yes) |
| `registered_years` | years registered to vote |
| `union_hh` | union household (1 = yes) |
| `church` | attends religious services weekly (1 = yes) |
| `margin` | party's margin at the previous election, pp |
| `incumbent` | party held the mayor's office (1 = yes) |
| `interest_followup` | political interest at follow-up, 1–4 |
| `vote_share` | party's vote share, % |

## Question

What is the average effect of holding the mayor's office on party's vote share among the municipalities at the threshold value 0.0 of the party's margin at the previous election who would receive the treatment (holding the mayor's office) if they were above the threshold, and would not receive it otherwise?

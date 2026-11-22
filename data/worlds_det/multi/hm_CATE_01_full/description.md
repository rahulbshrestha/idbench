Municipal election returns in a country with frequent close mayoral races. The data contain 1,500 rows.

`pop_k`, `urban`, `income_idx`, `registered_years`, `church`, `precinct_density`, `party_id` and `homeowner` were recorded at baseline, before `incumbent`. `margin` is the party's vote margin at the previous election; a margin of 0.0 separates winning from losing. `incumbent` was given to every municipality with `margin` at or above 0.0 and to no municipality below it. `interest_followup` comes from the follow-up survey. Nothing else changes for municipalities at the cutoff of `margin`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `urban` | urban municipality (1 = yes) |
| `income_idx` | income index |
| `registered_years` | years registered to vote |
| `church` | attends religious services weekly (1 = yes) |
| `precinct_density` | precinct population density, log |
| `party_id` | party identification, 1–7 |
| `homeowner` | owns a home (1 = yes) |
| `margin` | party's margin at the previous election, pp |
| `incumbent` | party held the mayor's office (1 = yes) |
| `interest_followup` | political interest at follow-up, 1–4 |
| `vote_share` | party's vote share, % |

## Question

What is the average effect of holding the mayor's office on party's vote share for municipalities whose value of the party's margin at the previous election lies within 2.32 of the threshold 0.0?

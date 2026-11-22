A field experiment in which campaign volunteers knocked on doors before a general election. The data contain 6,000 rows.

`age`, `woman`, `past_turnout`, `union_hh`, `party_id`, `registered_years`, `homeowner`, `precinct_density`, `news_days` and `church` were recorded at baseline, before `contacted`. `assigned` records whether the voter's household was assigned a canvassing visit. It was determined by chance. `contacted` was chosen by the voters and the staff working with them; the choice took account of `age`, `woman`, `union_hh`, `party_id`, `registered_years`, `homeowner` and `assigned`. The choice also depended on the voter's political interest, which was not recorded. `interest_followup` was recorded at the follow-up, at the same time as `support`. No voter is less likely to take `contacted` because of `assigned`.

`assigned` changes `support` directly, whether or not the voter takes `contacted`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `woman` | woman (1 = yes) |
| `past_turnout` | elections voted in out of four |
| `union_hh` | union household (1 = yes) |
| `party_id` | party identification, 1–7 |
| `registered_years` | years registered to vote |
| `homeowner` | owns a home (1 = yes) |
| `precinct_density` | precinct population density, log |
| `news_days` | days a week following the news |
| `church` | attends religious services weekly (1 = yes) |
| `assigned` | assigned a canvassing visit (1 = yes) |
| `contacted` | spoke with a canvasser (1 = yes) |
| `interest_followup` | political interest at follow-up, 1–4 |
| `support` | support for the candidate, 0–100 |

## Question

What is the average effect of being contacted by a canvasser on support for the candidate among the voters who would receive the treatment (being contacted by a canvasser) if their household is assigned a canvassing visit, and would not receive it otherwise?

A field experiment in which campaign volunteers knocked on doors before a general election. The data contain 6,000 rows.

`age`, `woman`, `past_turnout`, `church`, `precinct_density`, `party_id` and `news_days` were recorded at baseline, before `contacted`. `assigned` records whether the voter's household was assigned a canvassing visit. It was determined by chance. `contacted` was chosen by the voters and the staff working with them; the choice took account of `age`, `woman`, `church`, `precinct_density` and `assigned`. The choice also depended on the voter's political interest, which was not recorded. `interest_followup` was recorded at the follow-up, at the same time as `support`. Apart from its effect on `contacted`, `assigned` has no effect on `support`. No voter is less likely to take `contacted` because of `assigned`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `woman` | woman (1 = yes) |
| `past_turnout` | elections voted in out of four |
| `church` | attends religious services weekly (1 = yes) |
| `precinct_density` | precinct population density, log |
| `party_id` | party identification, 1–7 |
| `news_days` | days a week following the news |
| `assigned` | assigned a canvassing visit (1 = yes) |
| `contacted` | spoke with a canvasser (1 = yes) |
| `interest_followup` | political interest at follow-up, 1–4 |
| `support` | support for the candidate, 0–100 |

## Question

What is the average effect of being contacted by a canvasser on support for the candidate among the voters who would receive the treatment (being contacted by a canvasser) if their household is assigned a canvassing visit, and would not receive it otherwise?

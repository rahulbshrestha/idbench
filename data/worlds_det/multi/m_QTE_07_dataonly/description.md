A field experiment in which campaign volunteers knocked on doors before a general election. The data contain 6,000 rows.

`age`, `woman`, `past_turnout`, `precinct_density`, `party_id`, `union_hh`, `church`, `registered_years`, `news_days` and `homeowner` were recorded at baseline, before `contacted`. `assigned` records whether the voter's household was assigned a canvassing visit. It was determined by chance. `contacted` was chosen by the voters and the staff working with them; the choice took account of `age`, `woman`, `precinct_density`, `party_id`, `union_hh`, `church` and `assigned`. Nothing else entered the choice. `interest_followup` was recorded at the follow-up, at the same time as `support`. Apart from its effect on `contacted`, `assigned` has no effect on `support`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `woman` | woman (1 = yes) |
| `past_turnout` | elections voted in out of four |
| `precinct_density` | precinct population density, log |
| `party_id` | party identification, 1–7 |
| `union_hh` | union household (1 = yes) |
| `church` | attends religious services weekly (1 = yes) |
| `registered_years` | years registered to vote |
| `news_days` | days a week following the news |
| `homeowner` | owns a home (1 = yes) |
| `assigned` | assigned a canvassing visit (1 = yes) |
| `contacted` | spoke with a canvasser (1 = yes) |
| `interest_followup` | political interest at follow-up, 1–4 |
| `support` | support for the candidate, 0–100 |

## Question

By how much does being contacted by a canvasser shift the 75th percentile of support for the candidate, comparing everyone receiving it with no one receiving it?

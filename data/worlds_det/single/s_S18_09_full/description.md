A field experiment in which campaign volunteers knocked on doors before a general election. The data contain 6,000 rows.

`age`, `woman`, `past_turnout`, `church`, `union_hh`, `party_id`, `registered_years`, `news_days`, `homeowner` and `precinct_density` were recorded at baseline, before `contacted`. `assigned` records whether the voter's household was assigned a canvassing visit. It was determined by chance. `contacted` was chosen by the voters and the staff working with them; the choice took account of `age`, `woman`, `church`, `union_hh`, `party_id`, `registered_years` and `assigned`. The choice also depended on the voter's political interest, which was not recorded. `support_base` is the same outcome as `support`, measured once earlier; voters learned their `contacted` status before it was measured. `interest_followup` was recorded at the follow-up, at the same time as `support`. Apart from its effect on `contacted`, `assigned` has no effect on `support`. No voter is less likely to take `contacted` because of `assigned`. `contacted` has the same effect on `support` for every voter. Without `contacted`, the change from `support_base` to `support` would on average have been the same for voters that took `contacted` as for comparable voters that did not.

`support_base` was measured after `contacted` was known, and treated voters had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `woman` | woman (1 = yes) |
| `past_turnout` | elections voted in out of four |
| `church` | attends religious services weekly (1 = yes) |
| `union_hh` | union household (1 = yes) |
| `party_id` | party identification, 1–7 |
| `registered_years` | years registered to vote |
| `news_days` | days a week following the news |
| `homeowner` | owns a home (1 = yes) |
| `precinct_density` | precinct population density, log |
| `assigned` | assigned a canvassing visit (1 = yes) |
| `contacted` | spoke with a canvasser (1 = yes) |
| `support_base` | support at the baseline survey |
| `interest_followup` | political interest at follow-up, 1–4 |
| `support` | support for the candidate, 0–100 |

## Question

What is the average effect of being contacted by a canvasser on support for the candidate across all voters?

A field experiment in which campaign volunteers knocked on doors before a general election. The data contain 1,500 rows.

`age`, `woman`, `past_turnout`, `church`, `precinct_density`, `registered_years`, `news_days` and `union_hh` were recorded at baseline, before `contacted`. `assigned` records whether the voter's household was assigned a canvassing visit. It was determined by chance. `contacted` was chosen by the voters and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the voter's political interest, which was not recorded. `interest_followup` comes from the follow-up survey. Apart from its effect on `contacted`, `assigned` has no effect on `support`. No voter is less likely to take `contacted` because of `assigned`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `woman` | woman (1 = yes) |
| `past_turnout` | elections voted in out of four |
| `church` | attends religious services weekly (1 = yes) |
| `precinct_density` | precinct population density, log |
| `registered_years` | years registered to vote |
| `news_days` | days a week following the news |
| `union_hh` | union household (1 = yes) |
| `assigned` | assigned a canvassing visit (1 = yes) |
| `contacted` | spoke with a canvasser (1 = yes) |
| `interest_followup` | political interest at follow-up, 1–4 |
| `support` | support for the candidate, 0–100 |

## Question

What is the average effect of being contacted by a canvasser on support for the candidate among the voters who would receive the treatment (being contacted by a canvasser) if their household is assigned a canvassing visit, and would not receive it otherwise?

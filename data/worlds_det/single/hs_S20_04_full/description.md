A field experiment in which campaign volunteers knocked on doors before a general election. The data contain 1,500 rows.

`age`, `woman`, `past_turnout`, `precinct_density`, `party_id`, `news_days`, `union_hh`, `registered_years`, `church` and `homeowner` were recorded at baseline, before `contacted`. `assigned` records whether the voter's household was assigned a canvassing visit. It was determined by chance. `contacted` was available only to voters that received `assigned`; those voters chose whether to take it up, taking account of information recorded at baseline. The choice also depended on the voter's political interest, which was not recorded. `support_base` is the same outcome as `support`, measured once earlier; it was measured before `contacted` began. `interest_followup` comes from the follow-up survey. Apart from its effect on `contacted`, `assigned` has no effect on `support`. No voter is less likely to take `contacted` because of `assigned`.

The voter's political interest, which was not recorded, matters more for `support` than it did for `support_base`, and voters where the voter's political interest is higher take `contacted` more often: treated voters were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `woman` | woman (1 = yes) |
| `past_turnout` | elections voted in out of four |
| `precinct_density` | precinct population density, log |
| `party_id` | party identification, 1–7 |
| `news_days` | days a week following the news |
| `union_hh` | union household (1 = yes) |
| `registered_years` | years registered to vote |
| `church` | attends religious services weekly (1 = yes) |
| `homeowner` | owns a home (1 = yes) |
| `assigned` | assigned a canvassing visit (1 = yes) |
| `contacted` | spoke with a canvasser (1 = yes) |
| `support_base` | support at the baseline survey |
| `interest_followup` | political interest at follow-up, 1–4 |
| `support` | support for the candidate, 0–100 |

## Question

What is the average effect of being contacted by a canvasser on support for the candidate among the voters who actually received it?

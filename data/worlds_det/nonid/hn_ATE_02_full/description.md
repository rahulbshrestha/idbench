A field experiment in which campaign volunteers knocked on doors before a general election. The data contain 1,500 rows.

`age`, `woman`, `past_turnout`, `homeowner`, `church`, `registered_years`, `party_id`, `news_days` and `precinct_density` were recorded at baseline, before `contacted`. `assigned` records whether the voter's household was assigned a canvassing visit. It was determined by chance. `contacted` was chosen by the voters and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the voter's political interest, which was not recorded. `support_base` is the same outcome as `support`, measured once earlier; it was measured before `contacted` began. `interest_followup` comes from the follow-up survey. Apart from its effect on `contacted`, `assigned` has no effect on `support`. No voter is less likely to take `contacted` because of `assigned`.

The effect differs between the kinds of voters that take `contacted` and those that do not, so the effect on the treated does not extend to the rest. The voter's political interest, which was not recorded, matters more for `support` than it did for `support_base`, and voters where the voter's political interest is higher take `contacted` more often: treated voters were on a steeper path anyway. The effect differs across voters (it varies with `woman` and the voter's political interest), so the complier effect is not the population effect.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `woman` | woman (1 = yes) |
| `past_turnout` | elections voted in out of four |
| `homeowner` | owns a home (1 = yes) |
| `church` | attends religious services weekly (1 = yes) |
| `registered_years` | years registered to vote |
| `party_id` | party identification, 1–7 |
| `news_days` | days a week following the news |
| `precinct_density` | precinct population density, log |
| `assigned` | assigned a canvassing visit (1 = yes) |
| `contacted` | spoke with a canvasser (1 = yes) |
| `support_base` | support at the baseline survey |
| `interest_followup` | political interest at follow-up, 1–4 |
| `support` | support for the candidate, 0–100 |

## Question

What is the average effect of being contacted by a canvasser on support for the candidate across all voters?

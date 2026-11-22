A national emergency cash-transfer programme that used a predicted-income score for eligibility. The data contain 1,500 rows.

`hh_size`, `female_head`, `age_head`, `head_school`, `mobile_phone`, `hh_members`, `livestock`, `land_acres`, `roof_metal` and `dist_market` were recorded at baseline, before `transfer`. `need_score` is the household's need score; the programme's qualifying threshold sits at 0.00. `transfer` was given to every household with `need_score` at or above 0.00 and to no household below it. `savings_followup` comes from the follow-up survey. `transfer` has the same effect on `gov_support` for every household. Nothing else changes for households at the cutoff of `need_score`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `age_head` | age of the head |
| `head_school` | years of schooling of the household head |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `hh_members` | household members |
| `livestock` | livestock units |
| `land_acres` | land owned, acres |
| `roof_metal` | metal roof (1 = yes) |
| `dist_market` | km to the nearest market |
| `need_score` | need score (higher = poorer) |
| `transfer` | received the transfer (1 = yes) |
| `savings_followup` | savings at follow-up, $10s |
| `gov_support` | support for the government, 0–100 |

## Question

What is the average effect of receiving the emergency transfer on support for the government among the households who actually received it?

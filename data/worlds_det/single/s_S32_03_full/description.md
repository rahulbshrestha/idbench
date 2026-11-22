A national emergency cash-transfer programme that used a predicted-income score for eligibility. The data contain 6,000 rows.

`hh_size`, `female_head`, `age_head`, `livestock`, `head_school`, `mobile_phone`, `hh_members`, `land_acres`, `dist_market` and `roof_metal` were recorded at baseline, before `transfer`. `need_score` is the household's need score; the programme's qualifying threshold sits at 0.00. `transfer` was given to every household with `need_score` at or above 0.00 and to no household below it. `savings_followup` was recorded at the follow-up, at the same time as `gov_support`. `transfer` has the same effect on `gov_support` for every household. Nothing else changes for households at the cutoff of `need_score`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `age_head` | age of the head |
| `livestock` | livestock units |
| `head_school` | years of schooling of the household head |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `hh_members` | household members |
| `land_acres` | land owned, acres |
| `dist_market` | km to the nearest market |
| `roof_metal` | metal roof (1 = yes) |
| `need_score` | need score (higher = poorer) |
| `transfer` | received the transfer (1 = yes) |
| `savings_followup` | savings at follow-up, $10s |
| `gov_support` | support for the government, 0–100 |

## Question

What is the average effect of receiving the emergency transfer on support for the government among the households who actually received it?

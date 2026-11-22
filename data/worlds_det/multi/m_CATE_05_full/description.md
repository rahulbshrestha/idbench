A national emergency cash-transfer programme that used a predicted-income score for eligibility. The data contain 6,000 rows.

`hh_size`, `female_head`, `age_head`, `hh_members`, `mobile_phone`, `head_school`, `livestock`, `dist_market`, `roof_metal` and `land_acres` were recorded at baseline, before `transfer`. `need_score` is the household's need score; the programme's qualifying threshold sits at 0.00. `transfer` was given to every household with `need_score` at or above 0.00 and to no household below it. `savings_followup` was recorded at the follow-up, at the same time as `gov_support`. Nothing else changes for households at the cutoff of `need_score`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `age_head` | age of the head |
| `hh_members` | household members |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `head_school` | years of schooling of the household head |
| `livestock` | livestock units |
| `dist_market` | km to the nearest market |
| `roof_metal` | metal roof (1 = yes) |
| `land_acres` | land owned, acres |
| `need_score` | need score (higher = poorer) |
| `transfer` | received the transfer (1 = yes) |
| `savings_followup` | savings at follow-up, $10s |
| `gov_support` | support for the government, 0–100 |

## Question

What is the average effect of receiving the emergency transfer on support for the government for households whose value of the need score (higher = poorer) lies within 0.3 of the threshold 0.00?

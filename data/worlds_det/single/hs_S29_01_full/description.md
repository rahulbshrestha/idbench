A national emergency cash-transfer programme that used a predicted-income score for eligibility. The data contain 1,500 rows.

`hh_size`, `female_head`, `age_head`, `roof_metal`, `mobile_phone`, `dist_market`, `hh_members`, `land_acres`, `livestock` and `head_school` were recorded at baseline, before `transfer`. `need_score` is the household's need score; the programme's qualifying threshold sits at 0.00. `transfer` was given to every household with `need_score` at or above 0.00 and to no household below it. `savings_followup` comes from the follow-up survey. Nothing else changes for households at the cutoff of `need_score`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `age_head` | age of the head |
| `roof_metal` | metal roof (1 = yes) |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `dist_market` | km to the nearest market |
| `hh_members` | household members |
| `land_acres` | land owned, acres |
| `livestock` | livestock units |
| `head_school` | years of schooling of the household head |
| `need_score` | need score (higher = poorer) |
| `transfer` | received the transfer (1 = yes) |
| `savings_followup` | savings at follow-up, $10s |
| `gov_support` | support for the government, 0–100 |

## Question

What is the average effect of receiving the emergency transfer on support for the government for all households exactly at the threshold value 0.00 of the need score (higher = poorer) (every such household, whatever its treatment would have been)?

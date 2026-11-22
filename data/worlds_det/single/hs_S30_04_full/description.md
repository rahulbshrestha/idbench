A national emergency cash-transfer programme that used a predicted-income score for eligibility. The data contain 1,500 rows.

`hh_size`, `female_head`, `age_head`, `hh_members`, `land_acres`, `livestock`, `mobile_phone`, `roof_metal` and `head_school` were recorded at baseline, before `transfer`. `need_score` is the household's need score; the programme's qualifying threshold sits at 0.00. `transfer` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the household's political leanings, which was not recorded. `savings_followup` comes from the follow-up survey. Nothing else changes for households at the cutoff of `need_score`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `age_head` | age of the head |
| `hh_members` | household members |
| `land_acres` | land owned, acres |
| `livestock` | livestock units |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `roof_metal` | metal roof (1 = yes) |
| `head_school` | years of schooling of the household head |
| `need_score` | need score (higher = poorer) |
| `transfer` | received the transfer (1 = yes) |
| `savings_followup` | savings at follow-up, $10s |
| `gov_support` | support for the government, 0–100 |

## Question

What is the average effect of receiving the emergency transfer on support for the government among the households at the threshold value 0.00 of the need score (higher = poorer) who would receive the treatment (receiving the emergency transfer) if they were above the threshold, and would not receive it otherwise?

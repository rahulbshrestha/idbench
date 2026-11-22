A community-managed conditional cash transfer pilot with eligibility set by a poverty score. The data contain 6,000 rows.

`hh_size`, `female_head`, `consumption_base`, `head_school`, `dist_market`, `mobile_phone`, `hh_members`, `livestock`, `roof_metal` and `land_acres` were recorded at baseline, before `enrolled`. `poverty_score` is the household's poverty score; the programme's qualifying threshold sits at 50.0. `enrolled` was given to every household with `poverty_score` at or above 50.0 and to no household below it. `savings_followup` was recorded at the follow-up, at the same time as `visits`. Nothing else changes for households at the cutoff of `poverty_score`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `consumption_base` | consumption index at baseline |
| `head_school` | years of schooling of the household head |
| `dist_market` | km to the nearest market |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `hh_members` | household members |
| `livestock` | livestock units |
| `roof_metal` | metal roof (1 = yes) |
| `land_acres` | land owned, acres |
| `poverty_score` | poverty score |
| `enrolled` | enrolled in the transfer (1 = yes) |
| `savings_followup` | savings at follow-up, $10s |
| `visits` | clinic visits per child per year |

## Question

What is the average effect of enrolment in the cash transfer on clinic visits per child per year for households whose value of the poverty score lies within 2.8 of the threshold 50.0?

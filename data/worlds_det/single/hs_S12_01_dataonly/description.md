A community-managed conditional cash transfer pilot with eligibility set by a poverty score. The data contain 1,500 rows.

`hh_size`, `female_head`, `consumption_base`, `hh_members`, `head_school`, `livestock`, `dist_market`, `roof_metal`, `mobile_phone` and `land_acres` were recorded at baseline, before `enrolled`. `poverty_score` is the household's poverty score; the programme's qualifying threshold sits at 50.0. The data combine two groups (`in_pilot`): a trial (`in_pilot` = 1), in which `enrolled` was assigned by lottery and `visits` was recorded, and a second population (`in_pilot` = 0) for which only baseline measurements are available. The question concerns the second population. `savings_followup` comes from the follow-up survey. Nothing else changes for households at the cutoff of `poverty_score`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `consumption_base` | consumption index at baseline |
| `hh_members` | household members |
| `head_school` | years of schooling of the household head |
| `livestock` | livestock units |
| `dist_market` | km to the nearest market |
| `roof_metal` | metal roof (1 = yes) |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `land_acres` | land owned, acres |
| `poverty_score` | poverty score |
| `enrolled` | enrolled in the transfer (1 = yes) |
| `savings_followup` | savings at follow-up, $10s |
| `visits` | clinic visits per child per year |
| `in_pilot` | in the pilot communities (1) or the national survey (0) |

## Question

What is the average effect of enrolment in the cash transfer on clinic visits per child per year among female-headed households?

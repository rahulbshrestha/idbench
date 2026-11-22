A community-managed conditional cash transfer pilot with eligibility set by a poverty score. The data contain 1,500 rows.

`hh_size`, `female_head`, `consumption_base`, `mobile_phone`, `dist_market`, `livestock`, `roof_metal`, `land_acres`, `head_school` and `hh_members` were recorded at baseline, before `enrolled`. `poverty_score` is the household's poverty score; the programme's qualifying threshold sits at 50.0. `enrolled` was given to every household with `poverty_score` at or above 50.0 and to no household below it. `visits_prev` is the same outcome as `visits`, measured once earlier; it was measured before `enrolled` began. `savings_followup` comes from the follow-up survey. `enrolled` has the same effect on `visits` for every household. Nothing else changes for households at the cutoff of `poverty_score`. Without `enrolled`, the change from `visits_prev` to `visits` would on average have been the same for households that took `enrolled` as for comparable households that did not.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `consumption_base` | consumption index at baseline |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `dist_market` | km to the nearest market |
| `livestock` | livestock units |
| `roof_metal` | metal roof (1 = yes) |
| `land_acres` | land owned, acres |
| `head_school` | years of schooling of the household head |
| `hh_members` | household members |
| `poverty_score` | poverty score |
| `enrolled` | enrolled in the transfer (1 = yes) |
| `visits_prev` | clinic visits per child the year before |
| `savings_followup` | savings at follow-up, $10s |
| `visits` | clinic visits per child per year |

## Question

What is the average effect of enrolment in the cash transfer on clinic visits per child per year across all households?

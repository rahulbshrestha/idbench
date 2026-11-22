A community-managed conditional cash transfer pilot with eligibility set by a poverty score. The data contain 6,000 rows.

`hh_size`, `female_head`, `consumption_base`, `livestock`, `mobile_phone`, `dist_market`, `hh_members`, `land_acres`, `head_school` and `roof_metal` were recorded at baseline, before `enrolled`. `poverty_score` is the household's poverty score; the programme's qualifying threshold sits at 50.0. The data combine two groups (`in_pilot`): a trial (`in_pilot` = 1), in which `enrolled` was assigned by lottery and `visits` was recorded, and a second population (`in_pilot` = 0) for which only baseline measurements are available. The question concerns the second population. `visits_prev` is the same outcome as `visits`, measured once earlier; households learned their `enrolled` status before it was measured. `savings_followup` was recorded at the follow-up, at the same time as `visits`. Nothing else changes for households at the cutoff of `poverty_score`. Without `enrolled`, the change from `visits_prev` to `visits` would on average have been the same for households that took `enrolled` as for comparable households that did not.

`visits_prev` was measured after `enrolled` was known, and treated households had already responded. The effect differs across households (it varies with `female_head` and the household's need), so the effect at the cutoff does not extend to households away from it. The effect differs between the kinds of households that take `enrolled` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `consumption_base` | consumption index at baseline |
| `livestock` | livestock units |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `dist_market` | km to the nearest market |
| `hh_members` | household members |
| `land_acres` | land owned, acres |
| `head_school` | years of schooling of the household head |
| `roof_metal` | metal roof (1 = yes) |
| `poverty_score` | poverty score |
| `enrolled` | enrolled in the transfer (1 = yes) |
| `visits_prev` | clinic visits per child the year before |
| `savings_followup` | savings at follow-up, $10s |
| `visits` | clinic visits per child per year |
| `in_pilot` | in the pilot communities (1) or the national survey (0) |

## Question

What is the average effect of enrolment in the cash transfer on clinic visits per child per year across all households in the second population (the households who were not in the trial)?

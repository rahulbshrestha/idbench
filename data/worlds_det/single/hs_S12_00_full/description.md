An ultra-poor graduation programme evaluated in pilot districts, with a regional survey of non-pilot districts. The data contain 1,500 rows.

`hh_size`, `female_head`, `livestock`, `mobile_phone`, `land_acres`, `roof_metal`, `dist_market`, `head_school` and `hh_members` were recorded at baseline, before `enrolled`. The data combine two groups (`in_trial`): a trial (`in_trial` = 1), in which `enrolled` was assigned by lottery and `consumption` was recorded, and a second population (`in_trial` = 0) for which only baseline measurements are available. The question concerns the second population. `consumption_base` is the same outcome as `consumption`, measured once earlier; households learned their `enrolled` status before it was measured. `savings_followup` comes from the follow-up survey. Without `enrolled`, the change from `consumption_base` to `consumption` would on average have been the same for households that took `enrolled` as for comparable households that did not.

The effect differs between the kinds of households that take `enrolled` and those that do not, so the effect on the treated does not extend to the rest. `consumption_base` was measured after `enrolled` was known, and treated households had already responded.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `livestock` | livestock units at baseline |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `land_acres` | land owned, acres |
| `roof_metal` | metal roof (1 = yes) |
| `dist_market` | km to the nearest market |
| `head_school` | years of schooling of the household head |
| `hh_members` | household members |
| `enrolled` | enrolled in the programme (1 = yes) |
| `consumption_base` | consumption at baseline |
| `savings_followup` | savings at follow-up, $10s |
| `consumption` | consumption per capita, $ |
| `in_trial` | in the pilot districts (1) or the regional survey (0) |

## Question

What is the average effect of enrolment in the graduation programme on consumption per capita across all households in the second population (the households who were not in the trial)?

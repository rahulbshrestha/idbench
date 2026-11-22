An ultra-poor graduation programme evaluated in pilot districts, with a regional survey of non-pilot districts. The data contain 1,500 rows.

`hh_size`, `female_head`, `livestock`, `land_acres`, `dist_market`, `hh_members`, `roof_metal`, `mobile_phone` and `head_school` were recorded at baseline, before `enrolled`. `enrolled` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the household's earning potential, which was not recorded. `consumption_base` is the same outcome as `consumption`, measured once earlier; it was measured before `enrolled` began. `savings_followup` comes from the follow-up survey.

The household's earning potential, which was not recorded, matters more for `consumption` than it did for `consumption_base`, and households where the household's earning potential is higher take `enrolled` more often: treated households were on a steeper path anyway. The effect differs between the kinds of households that take `enrolled` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `livestock` | livestock units at baseline |
| `land_acres` | land owned, acres |
| `dist_market` | km to the nearest market |
| `hh_members` | household members |
| `roof_metal` | metal roof (1 = yes) |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `head_school` | years of schooling of the household head |
| `enrolled` | enrolled in the programme (1 = yes) |
| `consumption_base` | consumption at baseline |
| `savings_followup` | savings at follow-up, $10s |
| `consumption` | consumption per capita, $ |

## Question

What is the average effect of enrolment in the graduation programme on consumption per capita across all households?

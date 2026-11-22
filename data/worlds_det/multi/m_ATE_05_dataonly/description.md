Maize farmers who were offered fertilizer delivery right after harvest. The data contain 6,000 rows.

`farm_acres`, `female`, `school_years`, `hh_members`, `roof_metal`, `land_acres`, `livestock`, `head_school`, `mobile_phone` and `dist_market` were recorded at baseline, before `used`. `offer` records whether the farmer was offered fertilizer delivery after harvest. It was determined by chance. `used` was assigned by a computer-generated lottery. `yield_prev` is the same outcome as `yield`, measured once earlier; it was measured before `used` began. `savings_followup` was recorded at the follow-up, at the same time as `yield`. Apart from its effect on `used`, `offer` has no effect on `yield`. `used` has the same effect on `yield` for every farmer. Without `used`, the change from `yield_prev` to `yield` would on average have been the same for farmers that took `used` as for comparable farmers that did not.



## Variables

| Column | Meaning |
|---|---|
| `farm_acres` | farm size, acres |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `hh_members` | household members |
| `roof_metal` | metal roof (1 = yes) |
| `land_acres` | land owned, acres |
| `livestock` | livestock units |
| `head_school` | years of schooling of the household head |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `dist_market` | km to the nearest market |
| `offer` | offered delivery after harvest (1 = yes) |
| `used` | used fertilizer (1 = yes) |
| `yield_prev` | maize yield the season before |
| `savings_followup` | savings at follow-up, $10s |
| `yield` | maize yield, kg |

## Question

What is the average effect of using fertilizer on maize yield across all farmers?

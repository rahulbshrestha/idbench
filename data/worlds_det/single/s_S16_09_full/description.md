Maize farmers who were offered fertilizer delivery right after harvest. The data contain 6,000 rows.

`farm_acres`, `female`, `school_years`, `roof_metal`, `dist_market`, `mobile_phone` and `hh_members` were recorded at baseline, before `used`. `offer` records whether the farmer was offered fertilizer delivery after harvest. It was determined by chance. `used` was chosen by the farmers and the staff working with them; the choice took account of `farm_acres`, `female`, `roof_metal`, `dist_market` and `offer`. The choice also depended on the farmer's patience, which was not recorded. `savings_followup` was recorded at the follow-up, at the same time as `yield`. Apart from its effect on `used`, `offer` has no effect on `yield`. No farmer is less likely to take `used` because of `offer`.



## Variables

| Column | Meaning |
|---|---|
| `farm_acres` | farm size, acres |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `roof_metal` | metal roof (1 = yes) |
| `dist_market` | km to the nearest market |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `hh_members` | household members |
| `offer` | offered delivery after harvest (1 = yes) |
| `used` | used fertilizer (1 = yes) |
| `savings_followup` | savings at follow-up, $10s |
| `yield` | maize yield, kg |

## Question

What is the average effect of using fertilizer on maize yield among the farmers who would receive the treatment (using fertilizer) if they are offered fertilizer delivery after harvest, and would not receive it otherwise?

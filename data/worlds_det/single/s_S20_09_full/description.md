Maize farmers who were offered fertilizer delivery right after harvest. The data contain 6,000 rows.

`farm_acres`, `female`, `school_years`, `mobile_phone`, `dist_market`, `hh_members`, `roof_metal`, `land_acres`, `head_school` and `livestock` were recorded at baseline, before `used`. `offer` records whether the farmer was offered fertilizer delivery after harvest. It was determined by chance. `used` was available only to farmers that received `offer`; those farmers chose whether to take it up, taking account of `farm_acres`, `female`, `mobile_phone`, `dist_market`, `hh_members` and `roof_metal`. The choice also depended on the farmer's patience, which was not recorded. `yield_prev` is the same outcome as `yield`, measured once earlier; farmers learned their `used` status before it was measured. `savings_followup` was recorded at the follow-up, at the same time as `yield`. Apart from its effect on `used`, `offer` has no effect on `yield`. No farmer is less likely to take `used` because of `offer`. Without `used`, the change from `yield_prev` to `yield` would on average have been the same for farmers that took `used` as for comparable farmers that did not.

`yield_prev` was measured after `used` was known, and treated farmers had already responded.

## Variables

| Column | Meaning |
|---|---|
| `farm_acres` | farm size, acres |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `dist_market` | km to the nearest market |
| `hh_members` | household members |
| `roof_metal` | metal roof (1 = yes) |
| `land_acres` | land owned, acres |
| `head_school` | years of schooling of the household head |
| `livestock` | livestock units |
| `offer` | offered delivery after harvest (1 = yes) |
| `used` | used fertilizer (1 = yes) |
| `yield_prev` | maize yield the season before |
| `savings_followup` | savings at follow-up, $10s |
| `yield` | maize yield, kg |

## Question

What is the average effect of using fertilizer on maize yield among the farmers who actually received it?

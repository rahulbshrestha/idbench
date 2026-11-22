Maize farmers who were offered fertilizer delivery right after harvest. The data contain 1,500 rows.

`farm_acres`, `female`, `school_years`, `head_school`, `mobile_phone`, `hh_members` and `livestock` were recorded at baseline, before `used`. `offer` records whether the farmer was offered fertilizer delivery after harvest. It was determined by chance. `used` was available only to farmers that received `offer`; those farmers chose whether to take it up, taking account of information recorded at baseline. The choice also depended on the farmer's patience, which was not recorded. `yield_prev` is the same outcome as `yield`, measured once earlier; it was measured before `used` began. `savings_followup` comes from the follow-up survey. Apart from its effect on `used`, `offer` has no effect on `yield`. No farmer is less likely to take `used` because of `offer`.

The farmer's patience, which was not recorded, matters more for `yield` than it did for `yield_prev`, and farmers where the farmer's patience is higher take `used` more often: treated farmers were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `farm_acres` | farm size, acres |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `head_school` | years of schooling of the household head |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `hh_members` | household members |
| `livestock` | livestock units |
| `offer` | offered delivery after harvest (1 = yes) |
| `used` | used fertilizer (1 = yes) |
| `yield_prev` | maize yield the season before |
| `savings_followup` | savings at follow-up, $10s |
| `yield` | maize yield, kg |

## Question

What is the average effect of using fertilizer on maize yield among the farmers who actually received it?

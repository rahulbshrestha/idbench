A rural savings experiment that offered simple boxes and locked boxes for health savings. The data contain 6,000 rows.

`age`, `female`, `income`, `livestock`, `land_acres`, `mobile_phone`, `hh_members`, `roof_metal`, `head_school` and `dist_market` were recorded at baseline, before `used_box`. `offered_box` records whether the person was offered a savings box. It was determined by chance. `used_box` was assigned by a computer-generated lottery. `savings` also depended on the person's present bias, which was not recorded and which also shapes `health_spend`. `emerg_prev` is the same outcome as `health_spend`, measured once earlier; people learned their `used_box` status before it was measured. `earmarked` and `savings` were measured after `used_box` began and before `health_spend`. `savings_followup` was recorded at the follow-up, at the same time as `health_spend`. Apart from its effect on `used_box`, `offered_box` has no effect on `health_spend`. Without `used_box`, the change from `emerg_prev` to `health_spend` would on average have been the same for people that took `used_box` as for comparable people that did not.

The effect differs across people (it varies with `female` and the person's self-control), so the complier effect is not the population effect. `emerg_prev` was measured after `used_box` was known, and treated people had already responded. `used_box` changes `health_spend` through routes other than `savings`, including through `earmarked`. The effect differs between the kinds of people that take `used_box` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income` | weekly income, $ |
| `livestock` | livestock units |
| `land_acres` | land owned, acres |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `hh_members` | household members |
| `roof_metal` | metal roof (1 = yes) |
| `head_school` | years of schooling of the household head |
| `dist_market` | km to the nearest market |
| `offered_box` | offered a savings box (1 = yes) |
| `used_box` | used the box (1 = yes) |
| `earmarked` | savings earmarked for health, % |
| `savings` | health savings, $ |
| `emerg_prev` | unaffordable emergencies before |
| `savings_followup` | savings at follow-up, $10s |
| `health_spend` | preventive health spending, $ |

## Question

What is the average effect of using a savings box on preventive health spending across all people?

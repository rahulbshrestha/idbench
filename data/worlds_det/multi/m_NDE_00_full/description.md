A rural savings experiment that offered simple boxes and locked boxes for health savings. The data contain 6,000 rows.

`age`, `female`, `income`, `roof_metal`, `head_school`, `land_acres`, `dist_market`, `livestock` and `mobile_phone` were recorded at baseline, before `used_box`. `offered_box` records whether the person was offered a savings box. It was determined by chance. `lockbox` records whether the person received a separate reminder aimed at `savings`, assigned by a separate lottery. `used_box` was chosen by the people and the staff working with them; the choice took account of `age`, `female`, `roof_metal`, `head_school`, `land_acres` and `offered_box`. Nothing else entered the choice. `emerg_prev` is the same outcome as `health_spend`, measured once earlier; people learned their `used_box` status before it was measured. `earmarked` and `savings` were measured after `used_box` began and before `health_spend`. `savings_followup` was recorded at the follow-up, at the same time as `health_spend`. Apart from its effect on `used_box`, `offered_box` has no effect on `health_spend`. No person is less likely to take `used_box` because of `offered_box`. `used_box` has the same effect on `health_spend` for every person. Without `used_box`, the change from `emerg_prev` to `health_spend` would on average have been the same for people that took `used_box` as for comparable people that did not. Nothing unrecorded affects both `savings` and `health_spend`. Apart from its effect on `savings`, `lockbox` has no effect on `health_spend`.

`emerg_prev` was measured after `used_box` was known, and treated people had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income` | weekly income, $ |
| `roof_metal` | metal roof (1 = yes) |
| `head_school` | years of schooling of the household head |
| `land_acres` | land owned, acres |
| `dist_market` | km to the nearest market |
| `livestock` | livestock units |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `offered_box` | offered a savings box (1 = yes) |
| `lockbox` | offered a locked box (1 = yes) |
| `used_box` | used the box (1 = yes) |
| `earmarked` | savings earmarked for health, % |
| `savings` | health savings, $ |
| `emerg_prev` | unaffordable emergencies before |
| `savings_followup` | savings at follow-up, $10s |
| `health_spend` | preventive health spending, $ |

## Question

What is the average effect of using a savings box on preventive health spending that does not run through health savings, that is, with health savings kept at the value it would take without the treatment?

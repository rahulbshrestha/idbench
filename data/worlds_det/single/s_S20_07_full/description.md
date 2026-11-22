A rural savings experiment that offered simple boxes and locked boxes for health savings. The data contain 6,000 rows.

`age`, `female`, `income`, `livestock` and `roof_metal` were recorded at baseline, before `used_box`. `offered_box` records whether the person was offered a savings box. It was determined by chance. `used_box` was available only to people that received `offered_box`; those people chose whether to take it up, taking account of `age`, `female` and `livestock`. The choice also depended on the person's self-control, which was not recorded. `savings` also depended on the person's present bias, which was not recorded and which also shapes `health_spend`. `emerg_prev` is the same outcome as `health_spend`, measured once earlier; people learned their `used_box` status before it was measured. `earmarked` and `savings` were measured after `used_box` began and before `health_spend`. `savings_followup` was recorded at the follow-up, at the same time as `health_spend`. Apart from its effect on `used_box`, `offered_box` has no effect on `health_spend`. No person is less likely to take `used_box` because of `offered_box`. Without `used_box`, the change from `emerg_prev` to `health_spend` would on average have been the same for people that took `used_box` as for comparable people that did not.

`used_box` changes `health_spend` through routes other than `savings`, including through `earmarked`. `emerg_prev` was measured after `used_box` was known, and treated people had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income` | weekly income, $ |
| `livestock` | livestock units |
| `roof_metal` | metal roof (1 = yes) |
| `offered_box` | offered a savings box (1 = yes) |
| `used_box` | used the box (1 = yes) |
| `earmarked` | savings earmarked for health, % |
| `savings` | health savings, $ |
| `emerg_prev` | unaffordable emergencies before |
| `savings_followup` | savings at follow-up, $10s |
| `health_spend` | preventive health spending, $ |

## Question

What is the average effect of using a savings box on preventive health spending among the people who actually received it?

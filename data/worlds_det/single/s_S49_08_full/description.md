A rural savings experiment that offered simple boxes and locked boxes for health savings. The data contain 6,000 rows.

`age`, `female`, `income`, `roof_metal` and `head_school` were recorded at baseline, before `used_box`. `offered_box` records whether the person was offered a savings box. It was determined by chance. `lockbox` records whether the person received a separate reminder aimed at `savings`, assigned by a separate lottery. `used_box` was assigned by a computer-generated lottery. `savings` was set by the study team at random for each person, independently of `used_box`. `earmarked` and `savings` were measured after `used_box` began and before `health_spend`. `savings_followup` was recorded at the follow-up, at the same time as `health_spend`. Apart from its effect on `used_box`, `offered_box` has no effect on `health_spend`. Apart from its effect on `savings`, `lockbox` has no effect on `health_spend`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income` | weekly income, $ |
| `roof_metal` | metal roof (1 = yes) |
| `head_school` | years of schooling of the household head |
| `offered_box` | offered a savings box (1 = yes) |
| `lockbox` | offered a locked box (1 = yes) |
| `used_box` | used the box (1 = yes) |
| `earmarked` | savings earmarked for health, % |
| `savings` | health savings, $ |
| `savings_followup` | savings at follow-up, $10s |
| `health_spend` | preventive health spending, $ |

## Question

If health savings were held at 37.4 for everyone, what would be the average effect of using a savings box on preventive health spending?

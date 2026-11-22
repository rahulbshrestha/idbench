A rural savings experiment that offered simple boxes and locked boxes for health savings. The data contain 1,500 rows.

`age`, `female`, `income`, `land_acres`, `hh_members` and `mobile_phone` were recorded at baseline, before `used_box`. `offered_box` records whether the person was offered a savings box. It was determined by chance. `lockbox` records whether the person received a separate reminder aimed at `savings`, assigned by a separate lottery. `used_box` was chosen by the people and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `earmarked` and `savings` were measured after `used_box` began and before `health_spend`. `savings_followup` comes from the follow-up survey. No person is less likely to take `used_box` because of `offered_box`. Nothing unrecorded affects both `savings` and `health_spend`. Apart from its effect on `savings`, `lockbox` has no effect on `health_spend`.

`savings` was not assigned at random; it follows from `used_box`, `age`, `earmarked` and unrecorded factors. `offered_box` changes `health_spend` directly, whether or not the person takes `used_box`. Treatment was not randomized: `used_box` was chosen by the people involved; it depends on `age`, `female`, `land_acres`, `hh_members` and `offered_box`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income` | weekly income, $ |
| `land_acres` | land owned, acres |
| `hh_members` | household members |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `offered_box` | offered a savings box (1 = yes) |
| `lockbox` | offered a locked box (1 = yes) |
| `used_box` | used the box (1 = yes) |
| `earmarked` | savings earmarked for health, % |
| `savings` | health savings, $ |
| `savings_followup` | savings at follow-up, $10s |
| `health_spend` | preventive health spending, $ |

## Question

If health savings were held at 39.2 for everyone, what would be the average effect of using a savings box on preventive health spending?

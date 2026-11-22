Rental listings in a metro area where the voucher payment standard was raised in some zip codes. The data contain 6,000 rows.

`bedrooms`, `renovated`, `nbhd_idx`, `rent_burden`, `hh_income`, `children`, `moves`, `disabled`, `single_parent` and `benefit_months` were recorded at baseline, before `higher_std`. `higher_std` was chosen by the rental units and the staff working with them; the choice took account of `bedrooms`, `renovated`, `rent_burden`, `hh_income`, `children` and `moves`. The choice also depended on the rental unit's quality, which was not recorded. `rent_prev` is the same outcome as `rent`, measured once earlier; it was measured before `higher_std` began. `wellbeing` was recorded at the follow-up, at the same time as `rent`.

The rental unit's quality, which was not recorded, matters more for `rent` than it did for `rent_prev`, and rental units where the rental unit's quality is higher take `higher_std` more often: treated rental units were on a steeper path anyway. The effect differs between the kinds of rental units that take `higher_std` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `bedrooms` | bedrooms |
| `renovated` | renovated recently (1 = yes) |
| `nbhd_idx` | neighbourhood quality index |
| `rent_burden` | rent as share of income, % |
| `hh_income` | household income, $1000s |
| `children` | number of children |
| `moves` | residential moves in the past 3 years |
| `disabled` | household member with a disability (1 = yes) |
| `single_parent` | single parent (1 = yes) |
| `benefit_months` | months on benefits before baseline |
| `higher_std` | higher payment standard applied (1 = yes) |
| `rent_prev` | monthly rent before |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `rent` | monthly rent, $ |

## Question

What is the average effect of the higher payment standard on monthly rent across all rental rental units?

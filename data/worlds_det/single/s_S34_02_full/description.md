Rental listings in a metro area where the voucher payment standard was raised in some zip codes. The data contain 6,000 rows.

`bedrooms`, `renovated`, `nbhd_idx`, `disabled`, `children`, `moves`, `rent_burden` and `benefit_months` were recorded at baseline, before `higher_std`. `higher_std` was chosen by the rental units and the staff working with them; the choice took account of `bedrooms`, `renovated`, `disabled`, `children` and `moves`. The choice also depended on the rental unit's quality, which was not recorded. `rent_prev` is the same outcome as `rent`, measured once earlier; it was measured before `higher_std` began. `wellbeing` was recorded at the follow-up, at the same time as `rent`. Without `higher_std`, the change from `rent_prev` to `rent` would on average have been the same for rental rental units that took `higher_std` as for comparable rental rental units that did not.



## Variables

| Column | Meaning |
|---|---|
| `bedrooms` | bedrooms |
| `renovated` | renovated recently (1 = yes) |
| `nbhd_idx` | neighbourhood quality index |
| `disabled` | household member with a disability (1 = yes) |
| `children` | number of children |
| `moves` | residential moves in the past 3 years |
| `rent_burden` | rent as share of income, % |
| `benefit_months` | months on benefits before baseline |
| `higher_std` | higher payment standard applied (1 = yes) |
| `rent_prev` | monthly rent before |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `rent` | monthly rent, $ |

## Question

What is the average effect of the higher payment standard on monthly rent among the rental rental units who actually received it?

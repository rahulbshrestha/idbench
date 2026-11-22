Rental listings in a metro area where the voucher payment standard was raised in some zip codes. The data contain 6,000 rows.

`bedrooms`, `renovated`, `nbhd_idx`, `benefit_months`, `rent_burden`, `children`, `single_parent` and `hh_income` were recorded at baseline, before `higher_std`. Some rental units already had `higher_std` at the first measurement (`voucher_before`). Between the two measurements, take-up rose sharply in one group of rental units (`expansion_zip` = 1) and little elsewhere. `rent_prev` is the same outcome as `rent`, measured once earlier; it was measured before `higher_std` began. `wellbeing` was recorded at the follow-up, at the same time as `rent`.



## Variables

| Column | Meaning |
|---|---|
| `bedrooms` | bedrooms |
| `renovated` | renovated recently (1 = yes) |
| `nbhd_idx` | neighbourhood quality index |
| `benefit_months` | months on benefits before baseline |
| `rent_burden` | rent as share of income, % |
| `children` | number of children |
| `single_parent` | single parent (1 = yes) |
| `hh_income` | household income, $1000s |
| `higher_std` | higher payment standard applied (1 = yes) |
| `rent_prev` | monthly rent before |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `rent` | monthly rent, $ |
| `expansion_zip` | zip code in the expansion area (1 = yes) |
| `voucher_before` | rented to a voucher holder before (1 = yes) |

## Question

What is the average effect of the higher payment standard on monthly rent among the rental rental units in zip codes in the expansion area who started the treatment (the higher payment standard) between the two measurements because take-up rose there?

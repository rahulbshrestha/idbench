Farmers offered payments for not burning crop residue. The data contain 6,000 rows.

`farm_acres`, `owner`, `school_years`, `income_k`, `home_sqm`, `heating_degree`, `occupants`, `pool` and `home_age` were recorded at baseline, before `complied`. `offered` records whether the farmer was offered the payment contract. It was determined by chance. `complied` was chosen by the farmers and the staff working with them; the choice took account of `farm_acres`, `owner`, `income_k`, `home_sqm`, `heating_degree` and `offered`. The choice also depended on the farmer's access to alternatives, which was not recorded. `survey_concern` was recorded at the follow-up, at the same time as `burned`. Apart from its effect on `complied`, `offered` has no effect on `burned`. No farmer is less likely to take `complied` because of `offered`.



## Variables

| Column | Meaning |
|---|---|
| `farm_acres` | farm size, acres |
| `owner` | owns the land (1 = yes) |
| `school_years` | years of schooling |
| `income_k` | household income, $1000s |
| `home_sqm` | floor area, m² |
| `heating_degree` | heating degree days, hundreds |
| `occupants` | occupants |
| `pool` | has a pool (1 = yes) |
| `home_age` | age of the home, years |
| `offered` | offered the payment contract (1 = yes) |
| `complied` | did not burn residue (1 = yes) |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `burned` | share of fields burned, % |

## Question

What is the average effect of not burning crop residue on share of fields burned among the farmers who would receive the treatment (not burning crop residue) if they are offered the payment contract, and would not receive it otherwise?

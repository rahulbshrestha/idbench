Farmers offered payments for not burning crop residue. The data contain 6,000 rows.

`farm_acres`, `owner`, `school_years`, `pool`, `heating_degree`, `occupants`, `home_age`, `income_k` and `home_sqm` were recorded at baseline, before `complied`. `offered` records whether the farmer was offered the payment contract. It was determined by chance. `complied` was chosen by the farmers and the staff working with them; the choice took account of `farm_acres`, `owner`, `pool`, `heating_degree`, `occupants` and `offered`. The choice also depended on the farmer's access to alternatives, which was not recorded. `burn_prev` is the same outcome as `burned`, measured once earlier; it was measured before `complied` began. `survey_concern` was recorded at the follow-up, at the same time as `burned`. Apart from its effect on `complied`, `offered` has no effect on `burned`. No farmer is less likely to take `complied` because of `offered`. `complied` has the same effect on `burned` for every farmer.

The farmer's access to alternatives, which was not recorded, matters more for `burned` than it did for `burn_prev`, and farmers where the farmer's access to alternatives is higher take `complied` more often: treated farmers were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `farm_acres` | farm size, acres |
| `owner` | owns the land (1 = yes) |
| `school_years` | years of schooling |
| `pool` | has a pool (1 = yes) |
| `heating_degree` | heating degree days, hundreds |
| `occupants` | occupants |
| `home_age` | age of the home, years |
| `income_k` | household income, $1000s |
| `home_sqm` | floor area, m² |
| `offered` | offered the payment contract (1 = yes) |
| `complied` | did not burn residue (1 = yes) |
| `burn_prev` | burned share the season before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `burned` | share of fields burned, % |

## Question

What is the average effect of not burning crop residue on share of fields burned across all farmers?

Farmers offered payments for not burning crop residue. The data contain 1,500 rows.

`farm_acres`, `owner`, `school_years`, `home_age`, `pool`, `income_k`, `heating_degree`, `occupants` and `home_sqm` were recorded at baseline, before `complied`. `offered` records whether the farmer was offered the payment contract. It was determined by chance. `complied` was chosen by the farmers and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the farmer's access to alternatives, which was not recorded. `survey_concern` comes from the follow-up survey. No farmer is less likely to take `complied` because of `offered`.

`offered` changes `burned` directly, whether or not the farmer takes `complied`.

## Variables

| Column | Meaning |
|---|---|
| `farm_acres` | farm size, acres |
| `owner` | owns the land (1 = yes) |
| `school_years` | years of schooling |
| `home_age` | age of the home, years |
| `pool` | has a pool (1 = yes) |
| `income_k` | household income, $1000s |
| `heating_degree` | heating degree days, hundreds |
| `occupants` | occupants |
| `home_sqm` | floor area, m² |
| `offered` | offered the payment contract (1 = yes) |
| `complied` | did not burn residue (1 = yes) |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `burned` | share of fields burned, % |

## Question

What is the average effect of not burning crop residue on share of fields burned among the farmers who would receive the treatment (not burning crop residue) if they are offered the payment contract, and would not receive it otherwise?

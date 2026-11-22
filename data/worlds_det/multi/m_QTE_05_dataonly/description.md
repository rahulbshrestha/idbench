Farmers offered payments for not burning crop residue. The data contain 6,000 rows.

`farm_acres`, `owner`, `school_years`, `occupants`, `home_sqm`, `heating_degree` and `home_age` were recorded at baseline, before `complied`. `offered` records whether the farmer was offered the payment contract. It was determined by chance. `complied` was chosen by the farmers and the staff working with them; the choice took account of `farm_acres`, `owner`, `occupants`, `home_sqm` and `offered`. Nothing else entered the choice. `survey_concern` was recorded at the follow-up, at the same time as `burned`. Apart from its effect on `complied`, `offered` has no effect on `burned`.



## Variables

| Column | Meaning |
|---|---|
| `farm_acres` | farm size, acres |
| `owner` | owns the land (1 = yes) |
| `school_years` | years of schooling |
| `occupants` | occupants |
| `home_sqm` | floor area, m² |
| `heating_degree` | heating degree days, hundreds |
| `home_age` | age of the home, years |
| `offered` | offered the payment contract (1 = yes) |
| `complied` | did not burn residue (1 = yes) |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `burned` | share of fields burned, % |

## Question

By how much does not burning crop residue shift the 75th percentile of share of fields burned, comparing everyone receiving it with no one receiving it?

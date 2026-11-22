Farmers offered payments for not burning crop residue. The data contain 6,000 rows.

`farm_acres`, `owner`, `school_years`, `pool`, `home_age` and `home_sqm` were recorded at baseline, before `complied`. `offered` records whether the farmer was offered the payment contract. It was determined by chance. `complied` was chosen by the farmers and the staff working with them; the choice took account of `farm_acres`, `owner`, `pool`, `home_age` and `offered`. Nothing else entered the choice. `burn_prev` is the same outcome as `burned`, measured once earlier; farmers learned their `complied` status before it was measured. `survey_concern` was recorded at the follow-up, at the same time as `burned`. Apart from its effect on `complied`, `offered` has no effect on `burned`. No farmer is less likely to take `complied` because of `offered`. `complied` has the same effect on `burned` for every farmer. Without `complied`, the change from `burn_prev` to `burned` would on average have been the same for farmers that took `complied` as for comparable farmers that did not.

`burn_prev` was measured after `complied` was known, and treated farmers had already responded.

## Variables

| Column | Meaning |
|---|---|
| `farm_acres` | farm size, acres |
| `owner` | owns the land (1 = yes) |
| `school_years` | years of schooling |
| `pool` | has a pool (1 = yes) |
| `home_age` | age of the home, years |
| `home_sqm` | floor area, m² |
| `offered` | offered the payment contract (1 = yes) |
| `complied` | did not burn residue (1 = yes) |
| `burn_prev` | burned share the season before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `burned` | share of fields burned, % |

## Question

What is the average effect of not burning crop residue on share of fields burned across all farmers?

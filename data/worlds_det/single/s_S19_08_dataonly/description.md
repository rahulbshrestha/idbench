Birth records for mothers living near highway toll plazas before and after electronic tolling. The data contain 12,000 rows.

`mother_age`, `smoker`, `school_years`, `owner`, `home_age`, `income_k`, `pool`, `heating_degree`, `home_sqm` and `occupants` were recorded at baseline, before `near_toll`. `closeness_toll` measures how close the birth's mother lived to a toll plaza; it varies continuously across births. It is unrelated to the birth's unrecorded characteristics. `near_toll` was chosen by the births and the staff working with them; the choice took account of `mother_age`, `smoker`, `owner`, `home_age`, `income_k`, `pool` and `closeness_toll`. Nothing else entered the choice. `bw_sibling` is the same outcome as `birth_weight`, measured once earlier; it was measured before `near_toll` began. `survey_concern` was recorded at the follow-up, at the same time as `birth_weight`. Apart from its effect on `near_toll`, `closeness_toll` has no effect on `birth_weight`. No birth is less likely to take `near_toll` because of `closeness_toll`. `near_toll` has the same effect on `birth_weight` for every birth. Without `near_toll`, the change from `bw_sibling` to `birth_weight` would on average have been the same for births that took `near_toll` as for comparable births that did not.



## Variables

| Column | Meaning |
|---|---|
| `mother_age` | mother's age |
| `smoker` | mother smoked (1 = yes) |
| `school_years` | mother's years of schooling |
| `owner` | owns the home (1 = yes) |
| `home_age` | age of the home, years |
| `income_k` | household income, $1000s |
| `pool` | has a pool (1 = yes) |
| `heating_degree` | heating degree days, hundreds |
| `home_sqm` | floor area, m² |
| `occupants` | occupants |
| `closeness_toll` | closeness to a toll plaza (higher = closer) |
| `near_toll` | mother lived within 2 km of a toll plaza (1 = yes) |
| `bw_sibling` | older sibling's birth weight |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `birth_weight` | birth weight, g |

## Question

What is the average effect of living within 2 km of a toll plaza on birth weight across all births?

Birth records for mothers living near highway toll plazas before and after electronic tolling. The data contain 12,000 rows.

`mother_age`, `smoker`, `school_years`, `income_k`, `owner`, `occupants`, `home_sqm`, `heating_degree`, `home_age` and `pool` were recorded at baseline, before `near_toll`. `closeness_toll` measures how close the birth's mother lived to a toll plaza; it varies continuously across births. It is unrelated to the birth's unrecorded characteristics. `near_toll` was chosen by the births and the staff working with them; the choice took account of `mother_age`, `smoker`, `income_k`, `owner`, `occupants`, `home_sqm` and `closeness_toll`. The choice also depended on the mother's health, which was not recorded. `bw_sibling` is the same outcome as `birth_weight`, measured once earlier; births learned their `near_toll` status before it was measured. `survey_concern` was recorded at the follow-up, at the same time as `birth_weight`. Apart from its effect on `near_toll`, `closeness_toll` has no effect on `birth_weight`. No birth is less likely to take `near_toll` because of `closeness_toll`. Without `near_toll`, the change from `bw_sibling` to `birth_weight` would on average have been the same for births that took `near_toll` as for comparable births that did not.

The effect differs across births (it varies with `smoker` and the mother's health), so the complier effect is not the population effect. `bw_sibling` was measured after `near_toll` was known, and treated births had already responded. The effect differs between the kinds of births that take `near_toll` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `mother_age` | mother's age |
| `smoker` | mother smoked (1 = yes) |
| `school_years` | mother's years of schooling |
| `income_k` | household income, $1000s |
| `owner` | owns the home (1 = yes) |
| `occupants` | occupants |
| `home_sqm` | floor area, m² |
| `heating_degree` | heating degree days, hundreds |
| `home_age` | age of the home, years |
| `pool` | has a pool (1 = yes) |
| `closeness_toll` | closeness to a toll plaza (higher = closer) |
| `near_toll` | mother lived within 2 km of a toll plaza (1 = yes) |
| `bw_sibling` | older sibling's birth weight |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `birth_weight` | birth weight, g |

## Question

What is the average effect of living within 2 km of a toll plaza on birth weight across all births?

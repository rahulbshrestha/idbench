Birth records for mothers living near highway toll plazas before and after electronic tolling. The data contain 6,000 rows.

`mother_age`, `smoker`, `school_years`, `heating_degree`, `pool` and `home_age` were recorded at baseline, before `near_toll`. `near_toll` was assigned by a computer-generated lottery. `bw_sibling` is the same outcome as `birth_weight`, measured once earlier; births learned their `near_toll` status before it was measured. `survey_concern` was recorded at the follow-up, at the same time as `birth_weight`. Without `near_toll`, the change from `bw_sibling` to `birth_weight` would on average have been the same for births that took `near_toll` as for comparable births that did not.

`bw_sibling` was measured after `near_toll` was known, and treated births had already responded.

## Variables

| Column | Meaning |
|---|---|
| `mother_age` | mother's age |
| `smoker` | mother smoked (1 = yes) |
| `school_years` | mother's years of schooling |
| `heating_degree` | heating degree days, hundreds |
| `pool` | has a pool (1 = yes) |
| `home_age` | age of the home, years |
| `near_toll` | mother lived within 2 km of a toll plaza (1 = yes) |
| `bw_sibling` | older sibling's birth weight |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `birth_weight` | birth weight, g |

## Question

What is the average effect of living within 2 km of a toll plaza on birth weight among the births who actually received it?

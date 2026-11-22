Birth records for mothers living near highway toll plazas before and after electronic tolling. The data contain 3,000 rows.

`mother_age`, `smoker`, `school_years`, `heating_degree`, `owner` and `pool` were recorded at baseline, before `near_toll`. `closeness_toll` measures how close the birth's mother lived to a toll plaza; it varies continuously across births. It is unrelated to the birth's unrecorded characteristics. `near_toll` was chosen by the births and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the mother's health, which was not recorded. `bw_sibling` is the same outcome as `birth_weight`, measured once earlier; it was measured before `near_toll` began. `survey_concern` comes from the follow-up survey. Apart from its effect on `near_toll`, `closeness_toll` has no effect on `birth_weight`. No birth is less likely to take `near_toll` because of `closeness_toll`.

The mother's health, which was not recorded, matters more for `birth_weight` than it did for `bw_sibling`, and births where the mother's health is higher take `near_toll` more often: treated births were on a steeper path anyway. The effect differs between the kinds of births that take `near_toll` and those that do not, so the effect on the treated does not extend to the rest. The effect differs across births (it varies with `smoker` and the mother's health), so the complier effect is not the population effect.

## Variables

| Column | Meaning |
|---|---|
| `mother_age` | mother's age |
| `smoker` | mother smoked (1 = yes) |
| `school_years` | mother's years of schooling |
| `heating_degree` | heating degree days, hundreds |
| `owner` | owns the home (1 = yes) |
| `pool` | has a pool (1 = yes) |
| `closeness_toll` | closeness to a toll plaza (higher = closer) |
| `near_toll` | mother lived within 2 km of a toll plaza (1 = yes) |
| `bw_sibling` | older sibling's birth weight |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `birth_weight` | birth weight, g |

## Question

What is the average effect of living within 2 km of a toll plaza on birth weight across all births?

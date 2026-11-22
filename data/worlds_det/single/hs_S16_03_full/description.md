Private forest owners offered annual payments for not cutting trees. The data contain 1,500 rows.

`land_ha`, `female`, `wealth`, `owner`, `home_age`, `occupants`, `heating_degree`, `income_k`, `pool` and `home_sqm` were recorded at baseline, before `enrolled`. `village_offer` records whether the landowner's village was offered the contract. It was determined by chance. `enrolled` was chosen by the landowners and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the owner's preference for conservation, which was not recorded. `survey_concern` comes from the follow-up survey. Apart from its effect on `enrolled`, `village_offer` has no effect on `tree_cover`. No landowner is less likely to take `enrolled` because of `village_offer`.



## Variables

| Column | Meaning |
|---|---|
| `land_ha` | land, hectares |
| `female` | female (1 = yes) |
| `wealth` | wealth index |
| `owner` | owns the home (1 = yes) |
| `home_age` | age of the home, years |
| `occupants` | occupants |
| `heating_degree` | heating degree days, hundreds |
| `income_k` | household income, $1000s |
| `pool` | has a pool (1 = yes) |
| `home_sqm` | floor area, m² |
| `village_offer` | village offered the contract (1 = yes) |
| `enrolled` | enrolled in the contract (1 = yes) |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `tree_cover` | tree cover, % |

## Question

What is the average effect of enrolling in the forest contract on tree cover among the landowners who would receive the treatment (enrolling in the forest contract) if their village is offered the contract, and would not receive it otherwise?

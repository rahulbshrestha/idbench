Private forest owners offered annual payments for not cutting trees. The data contain 6,000 rows.

`land_ha`, `female`, `wealth`, `home_age`, `pool` and `home_sqm` were recorded at baseline, before `enrolled`. `village_offer` records whether the landowner's village was offered the contract. It was determined by chance. `enrolled` was chosen by the landowners and the staff working with them; the choice took account of `land_ha`, `female`, `home_age`, `pool` and `village_offer`. The choice also depended on the owner's preference for conservation, which was not recorded. `survey_concern` was recorded at the follow-up, at the same time as `tree_cover`. No landowner is less likely to take `enrolled` because of `village_offer`.

`village_offer` changes `tree_cover` directly, whether or not the landowner takes `enrolled`.

## Variables

| Column | Meaning |
|---|---|
| `land_ha` | land, hectares |
| `female` | female (1 = yes) |
| `wealth` | wealth index |
| `home_age` | age of the home, years |
| `pool` | has a pool (1 = yes) |
| `home_sqm` | floor area, m² |
| `village_offer` | village offered the contract (1 = yes) |
| `enrolled` | enrolled in the contract (1 = yes) |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `tree_cover` | tree cover, % |

## Question

What is the average effect of enrolling in the forest contract on tree cover among the landowners who would receive the treatment (enrolling in the forest contract) if their village is offered the contract, and would not receive it otherwise?

Private forest owners offered annual payments for not cutting trees. The data contain 6,000 rows.

`land_ha`, `female`, `wealth`, `home_sqm`, `home_age`, `pool`, `income_k`, `heating_degree`, `occupants` and `owner` were recorded at baseline, before `enrolled`. `village_offer` records whether the landowner's village was offered the contract. It was determined by chance. `enrolled` was chosen by the landowners and the staff working with them; the choice took account of `land_ha`, `female`, `home_sqm`, `home_age`, `pool`, `income_k` and `village_offer`. The choice also depended on the owner's preference for conservation, which was not recorded. `survey_concern` was recorded at the follow-up, at the same time as `tree_cover`. Apart from its effect on `enrolled`, `village_offer` has no effect on `tree_cover`.



## Variables

| Column | Meaning |
|---|---|
| `land_ha` | land, hectares |
| `female` | female (1 = yes) |
| `wealth` | wealth index |
| `home_sqm` | floor area, m² |
| `home_age` | age of the home, years |
| `pool` | has a pool (1 = yes) |
| `income_k` | household income, $1000s |
| `heating_degree` | heating degree days, hundreds |
| `occupants` | occupants |
| `owner` | owns the home (1 = yes) |
| `village_offer` | village offered the contract (1 = yes) |
| `enrolled` | enrolled in the contract (1 = yes) |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `tree_cover` | tree cover, % |

## Question

By how much does enrolling in the forest contract shift the 75th percentile of tree cover, comparing everyone receiving it with no one receiving it?

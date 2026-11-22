Private forest owners offered annual payments for not cutting trees. The data contain 6,000 rows.

`land_ha`, `female`, `wealth`, `owner`, `income_k`, `home_age`, `home_sqm`, `heating_degree`, `occupants` and `pool` were recorded at baseline, before `enrolled`. `village_offer` records whether the landowner's village was offered the contract. It was determined by chance. `enrolled` was chosen by the landowners and the staff working with them; the choice took account of `land_ha`, `female`, `owner`, `income_k`, `home_age`, `home_sqm` and `village_offer`. Nothing else entered the choice. `survey_concern` was recorded at the follow-up, at the same time as `tree_cover`. Apart from its effect on `enrolled`, `village_offer` has no effect on `tree_cover`.



## Variables

| Column | Meaning |
|---|---|
| `land_ha` | land, hectares |
| `female` | female (1 = yes) |
| `wealth` | wealth index |
| `owner` | owns the home (1 = yes) |
| `income_k` | household income, $1000s |
| `home_age` | age of the home, years |
| `home_sqm` | floor area, m² |
| `heating_degree` | heating degree days, hundreds |
| `occupants` | occupants |
| `pool` | has a pool (1 = yes) |
| `village_offer` | village offered the contract (1 = yes) |
| `enrolled` | enrolled in the contract (1 = yes) |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `tree_cover` | tree cover, % |

## Question

By how much does enrolling in the forest contract shift the 75th percentile of tree cover, comparing everyone receiving it with no one receiving it?

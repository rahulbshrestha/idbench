Private forest owners offered annual payments for not cutting trees. The data contain 6,000 rows.

`land_ha`, `female`, `wealth`, `owner`, `income_k`, `heating_degree`, `home_age` and `occupants` were recorded at baseline, before `enrolled`. `village_offer` records whether the landowner's village was offered the contract. It was determined by chance. `enrolled` was chosen by the landowners and the staff working with them; the choice took account of `land_ha`, `female`, `owner`, `income_k`, `heating_degree` and `village_offer`. The choice also depended on the owner's preference for conservation, which was not recorded. `cover_prev` is the same outcome as `tree_cover`, measured once earlier; landowners learned their `enrolled` status before it was measured. `survey_concern` was recorded at the follow-up, at the same time as `tree_cover`. Apart from its effect on `enrolled`, `village_offer` has no effect on `tree_cover`. No landowner is less likely to take `enrolled` because of `village_offer`. `enrolled` has the same effect on `tree_cover` for every landowner. Without `enrolled`, the change from `cover_prev` to `tree_cover` would on average have been the same for landowners that took `enrolled` as for comparable landowners that did not.

`cover_prev` was measured after `enrolled` was known, and treated landowners had already responded.

## Variables

| Column | Meaning |
|---|---|
| `land_ha` | land, hectares |
| `female` | female (1 = yes) |
| `wealth` | wealth index |
| `owner` | owns the home (1 = yes) |
| `income_k` | household income, $1000s |
| `heating_degree` | heating degree days, hundreds |
| `home_age` | age of the home, years |
| `occupants` | occupants |
| `village_offer` | village offered the contract (1 = yes) |
| `enrolled` | enrolled in the contract (1 = yes) |
| `cover_prev` | tree cover at baseline |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `tree_cover` | tree cover, % |

## Question

What is the average effect of enrolling in the forest contract on tree cover across all landowners?

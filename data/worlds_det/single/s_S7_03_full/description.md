Private forest owners offered annual payments for not cutting trees. The data contain 6,000 rows.

`land_ha`, `female`, `wealth`, `home_age`, `heating_degree`, `owner`, `pool`, `occupants`, `income_k` and `home_sqm` were recorded at baseline, before `enrolled`. `village_offer` records whether the landowner's village was offered the contract. It was determined by chance. `enrolled` was chosen by the landowners and the staff working with them; the choice took account of `land_ha`, `female`, `home_age`, `heating_degree`, `owner` and `pool`. Nothing else entered the choice. `survey_concern` was recorded at the follow-up, at the same time as `tree_cover`. Apart from its effect on `enrolled`, `village_offer` has no effect on `tree_cover`. No landowner is less likely to take `enrolled` because of `village_offer`.

The landowners who select into `enrolled` gain a different amount from it (the gain varies with `female`, which also drives take-up), so a landowner's rank in the outcome distribution shifts with treatment.

## Variables

| Column | Meaning |
|---|---|
| `land_ha` | land, hectares |
| `female` | female (1 = yes) |
| `wealth` | wealth index |
| `home_age` | age of the home, years |
| `heating_degree` | heating degree days, hundreds |
| `owner` | owns the home (1 = yes) |
| `pool` | has a pool (1 = yes) |
| `occupants` | occupants |
| `income_k` | household income, $1000s |
| `home_sqm` | floor area, m² |
| `village_offer` | village offered the contract (1 = yes) |
| `enrolled` | enrolled in the contract (1 = yes) |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `tree_cover` | tree cover, % |

## Question

By how much does enrolling in the forest contract shift the 75th percentile of tree cover, comparing everyone receiving it with no one receiving it?

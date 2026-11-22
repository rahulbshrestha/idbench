Electoral returns from districts struck or spared by a major river flood shortly before a national election. The data contain 6,000 rows.

`density`, `east`, `unemp`, `precinct_density`, `party_id`, `church`, `union_hh`, `homeowner`, `news_days` and `registered_years` were recorded at baseline, before `aid`. `aid` was chosen by the districts and the staff working with them; the choice took account of `density`, `east`, `precinct_density`, `party_id`, `church` and `union_hh`. The choice also depended on the district's loyalty to the governing party, which was not recorded. `share_prev` is the same outcome as `share`, measured once earlier; it was measured before `aid` began. `interest_followup` was recorded at the follow-up, at the same time as `share`. `aid` has the same effect on `share` for every district. Without `aid`, the change from `share_prev` to `share` would on average have been the same for districts that took `aid` as for comparable districts that did not.



## Variables

| Column | Meaning |
|---|---|
| `density` | population density, log |
| `east` | eastern district (1 = yes) |
| `unemp` | unemployment rate, % |
| `precinct_density` | precinct population density, log |
| `party_id` | party identification, 1–7 |
| `church` | attends religious services weekly (1 = yes) |
| `union_hh` | union household (1 = yes) |
| `homeowner` | owns a home (1 = yes) |
| `news_days` | days a week following the news |
| `registered_years` | years registered to vote |
| `aid` | received federal flood relief (1 = yes) |
| `share_prev` | governing party's share at the previous election |
| `interest_followup` | political interest at follow-up, 1–4 |
| `share` | governing party's share, % |

## Question

What is the average effect of federal flood relief on governing party's share across all districts?

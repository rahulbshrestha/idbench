Electoral returns from districts struck or spared by a major river flood shortly before a national election. The data contain 1,500 rows.

`density`, `east`, `unemp`, `church`, `registered_years`, `news_days`, `party_id`, `homeowner`, `union_hh` and `precinct_density` were recorded at baseline, before `aid`. `aid` was chosen by the districts and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the district's loyalty to the governing party, which was not recorded. `share_prev` is the same outcome as `share`, measured once earlier; it was measured before `aid` began. `interest_followup` comes from the follow-up survey. `aid` has the same effect on `share` for every district. Without `aid`, the change from `share_prev` to `share` would on average have been the same for districts that took `aid` as for comparable districts that did not.



## Variables

| Column | Meaning |
|---|---|
| `density` | population density, log |
| `east` | eastern district (1 = yes) |
| `unemp` | unemployment rate, % |
| `church` | attends religious services weekly (1 = yes) |
| `registered_years` | years registered to vote |
| `news_days` | days a week following the news |
| `party_id` | party identification, 1–7 |
| `homeowner` | owns a home (1 = yes) |
| `union_hh` | union household (1 = yes) |
| `precinct_density` | precinct population density, log |
| `aid` | received federal flood relief (1 = yes) |
| `share_prev` | governing party's share at the previous election |
| `interest_followup` | political interest at follow-up, 1–4 |
| `share` | governing party's share, % |

## Question

What is the average effect of federal flood relief on governing party's share across all districts?

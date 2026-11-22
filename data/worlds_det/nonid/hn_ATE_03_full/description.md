Electoral returns from districts struck or spared by a major river flood shortly before a national election. The data contain 1,500 rows.

`density`, `east`, `unemp`, `church`, `precinct_density`, `union_hh`, `party_id`, `news_days`, `homeowner` and `registered_years` were recorded at baseline, before `aid`. `aid` was chosen by the districts and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the district's loyalty to the governing party, which was not recorded. `share_prev` is the same outcome as `share`, measured once earlier; it was measured before `aid` began. `interest_followup` comes from the follow-up survey.

The effect differs between the kinds of districts that take `aid` and those that do not, so the effect on the treated does not extend to the rest. The district's loyalty to the governing party, which was not recorded, matters more for `share` than it did for `share_prev`, and districts where the district's loyalty to the governing party is higher take `aid` more often: treated districts were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `density` | population density, log |
| `east` | eastern district (1 = yes) |
| `unemp` | unemployment rate, % |
| `church` | attends religious services weekly (1 = yes) |
| `precinct_density` | precinct population density, log |
| `union_hh` | union household (1 = yes) |
| `party_id` | party identification, 1–7 |
| `news_days` | days a week following the news |
| `homeowner` | owns a home (1 = yes) |
| `registered_years` | years registered to vote |
| `aid` | received federal flood relief (1 = yes) |
| `share_prev` | governing party's share at the previous election |
| `interest_followup` | political interest at follow-up, 1–4 |
| `share` | governing party's share, % |

## Question

What is the average effect of federal flood relief on governing party's share across all districts?

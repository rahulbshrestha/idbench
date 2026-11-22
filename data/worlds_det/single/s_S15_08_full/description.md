Court records from jurisdictions where bail judges are assigned by rotation. The data contain 6,000 rows.

`age`, `black`, `charge_sev`, `employed_before`, `school_years`, `prior_arrests` and `neighbourhood_crime` were recorded at baseline, before `released`. `risk_tool` and `officer_risk` are two separate, imperfect measurements of the defendant's flight risk, which itself is not recorded. `released` was chosen by the defendants and the staff working with them; the choice took account of `age`, `black`, `employed_before` and `school_years`. The choice also depended on the defendant's flight risk, which was not recorded. `police_contacts` was recorded at the follow-up, at the same time as `appear`. `risk_tool` and `officer_risk` have no effect on `appear` themselves.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `charge_sev` | charge severity score |
| `employed_before` | employed in the year before (1 = yes) |
| `school_years` | years of schooling |
| `prior_arrests` | prior arrests |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `risk_tool` | pretrial risk-tool score |
| `officer_risk` | officer's risk rating |
| `released` | released before trial (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `appear` | share of court dates attended, % |

## Question

What is the average effect of pretrial release on share of court dates attended among black defendants?

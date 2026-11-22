Court records from jurisdictions where bail judges are assigned by rotation. The data contain 12,000 rows.

`age`, `black`, `charge_sev`, `prior_arrests`, `household_income`, `school_years`, `employed_before`, `gang_area`, `neighbourhood_crime` and `age_first_arrest` were recorded at baseline, before `released`. `risk_tool` and `officer_risk` are two separate, imperfect measurements of the defendant's flight risk, which itself is not recorded. `judge_release` is the release rate of the judge the defendant was assigned to; it varies continuously across judges. It is unrelated to the defendant's unrecorded characteristics. `released` was chosen by the defendants and the staff working with them; the choice took account of `age`, `black`, `prior_arrests`, `household_income`, `school_years`, `employed_before` and `judge_release`. Nothing else entered the choice. `police_contacts` was recorded at the follow-up, at the same time as `appear`. Apart from its effect on `released`, `judge_release` has no effect on `appear`. No defendant is less likely to take `released` because of `judge_release`. `released` has the same effect on `appear` for every defendant. `risk_tool` and `officer_risk` have no effect on `appear` themselves.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `charge_sev` | charge severity score |
| `prior_arrests` | prior arrests |
| `household_income` | household income, $1000s |
| `school_years` | years of schooling |
| `employed_before` | employed in the year before (1 = yes) |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `age_first_arrest` | age at first arrest |
| `risk_tool` | pretrial risk-tool score |
| `officer_risk` | officer's risk rating |
| `judge_release` | assigned judge's release rate (higher = more lenient) |
| `released` | released before trial (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `appear` | share of court dates attended, % |

## Question

What is the average effect of pretrial release on share of court dates attended across all defendants?

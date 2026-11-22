Court records from jurisdictions where bail judges are assigned by rotation. The data contain 1,500 rows.

`age`, `black`, `charge_sev`, `gang_area`, `employed_before`, `household_income`, `school_years`, `age_first_arrest`, `prior_arrests` and `neighbourhood_crime` were recorded at baseline, before `released`. `risk_tool` and `officer_risk` are two separate, imperfect measurements of the defendant's flight risk, which itself is not recorded. `released` was chosen by the defendants and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `police_contacts` comes from the follow-up survey.

`risk_tool`, the proxy meant to stand in for treatment selection, changes `appear` directly.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `charge_sev` | charge severity score |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `employed_before` | employed in the year before (1 = yes) |
| `household_income` | household income, $1000s |
| `school_years` | years of schooling |
| `age_first_arrest` | age at first arrest |
| `prior_arrests` | prior arrests |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `risk_tool` | pretrial risk-tool score |
| `officer_risk` | officer's risk rating |
| `released` | released before trial (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `appear` | share of court dates attended, % |

## Question

What is the average effect of pretrial release on share of court dates attended among black defendants?

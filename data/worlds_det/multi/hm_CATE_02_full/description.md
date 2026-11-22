Court records from jurisdictions where bail judges are assigned by rotation. The data contain 1,500 rows.

`age`, `black`, `charge_sev`, `household_income`, `gang_area`, `neighbourhood_crime`, `prior_arrests`, `age_first_arrest`, `school_years` and `employed_before` were recorded at baseline, before `released`. `risk_tool` and `officer_risk` are two separate, imperfect measurements of the defendant's flight risk, which itself is not recorded. `released` was assigned by a computer-generated lottery. `police_contacts` comes from the follow-up survey.

`risk_tool`, the proxy meant to stand in for treatment selection, changes `appear` directly.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `charge_sev` | charge severity score |
| `household_income` | household income, $1000s |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `prior_arrests` | prior arrests |
| `age_first_arrest` | age at first arrest |
| `school_years` | years of schooling |
| `employed_before` | employed in the year before (1 = yes) |
| `risk_tool` | pretrial risk-tool score |
| `officer_risk` | officer's risk rating |
| `released` | released before trial (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `appear` | share of court dates attended, % |

## Question

What is the average effect of pretrial release on share of court dates attended among black defendants?

Court records from jurisdictions where bail judges are assigned by rotation. The data contain 6,000 rows.

`age`, `black`, `charge_sev`, `age_first_arrest`, `household_income` and `gang_area` were recorded at baseline, before `released`. `risk_tool` and `officer_risk` are two separate, imperfect measurements of the defendant's flight risk, which itself is not recorded. `released` was chosen by the defendants and the staff working with them; the choice took account of `age`, `black`, `age_first_arrest` and `household_income`. The choice also depended on the defendant's flight risk, which was not recorded. `police_contacts` was recorded at the follow-up, at the same time as `appear`.

`risk_tool`, the proxy meant to stand in for treatment selection, changes `appear` directly.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `charge_sev` | charge severity score |
| `age_first_arrest` | age at first arrest |
| `household_income` | household income, $1000s |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `risk_tool` | pretrial risk-tool score |
| `officer_risk` | officer's risk rating |
| `released` | released before trial (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `appear` | share of court dates attended, % |

## Question

What is the average effect of pretrial release on share of court dates attended among the defendants who actually received it?

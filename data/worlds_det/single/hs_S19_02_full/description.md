Court records from jurisdictions where bail judges are assigned by rotation. The data contain 3,000 rows.

`age`, `black`, `charge_sev`, `prior_arrests` and `school_years` were recorded at baseline, before `released`. `risk_tool` and `officer_risk` are two separate, imperfect measurements of the defendant's flight risk, which itself is not recorded. `judge_release` is the release rate of the judge the defendant was assigned to; it varies continuously across judges. It is unrelated to the defendant's unrecorded characteristics. `released` was chosen by the defendants and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the defendant's flight risk, which was not recorded. `police_contacts` comes from the follow-up survey. Apart from its effect on `released`, `judge_release` has no effect on `appear`. No defendant is less likely to take `released` because of `judge_release`.

`risk_tool`, the proxy meant to stand in for treatment selection, changes `appear` directly. The effect differs across defendants (it varies with `black` and the defendant's flight risk), so the complier effect is not the population effect.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `charge_sev` | charge severity score |
| `prior_arrests` | prior arrests |
| `school_years` | years of schooling |
| `risk_tool` | pretrial risk-tool score |
| `officer_risk` | officer's risk rating |
| `judge_release` | assigned judge's release rate (higher = more lenient) |
| `released` | released before trial (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `appear` | share of court dates attended, % |

## Question

What is the average effect of pretrial release on share of court dates attended across all defendants?

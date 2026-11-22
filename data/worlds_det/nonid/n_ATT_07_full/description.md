A household survey of young adults with schooling histories, training and earnings. The data contain 6,000 rows.

`age`, `female`, `parent_school`, `prior_wage`, `union`, `region_unemp`, `married`, `months_unemp`, `children` and `experience` were recorded at baseline, before `voc_training`. `math_primary` and `lang_primary` are two separate, imperfect measurements of the person's ability, which itself is not recorded. `voc_training` was chosen by the young adults and the staff working with them; the choice took account of `age`, `female`, `prior_wage`, `union`, `region_unemp` and `married`. The choice also depended on the person's ability, which was not recorded. `job_satisfaction` was recorded at the follow-up, at the same time as `earnings`.

`math_primary`, the proxy meant to stand in for treatment selection, changes `earnings` directly.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `parent_school` | parents' years of schooling |
| `prior_wage` | hourly wage at the last job, $ |
| `union` | union member before baseline (1 = yes) |
| `region_unemp` | regional unemployment rate, % |
| `married` | married (1 = yes) |
| `months_unemp` | months unemployed before baseline |
| `children` | number of children |
| `experience` | years of work experience |
| `math_primary` | primary-school math score |
| `lang_primary` | primary-school language score |
| `voc_training` | completed vocational training (1 = yes) |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `earnings` | monthly earnings, thousands |

## Question

What is the average effect of completing vocational training on monthly earnings among the young adults who actually received it?

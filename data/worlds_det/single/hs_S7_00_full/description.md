A household survey of young adults with schooling histories, training and earnings. The data contain 1,500 rows.

`age`, `female`, `parent_school`, `prior_wage`, `married`, `experience`, `region_unemp`, `children`, `months_unemp` and `union` were recorded at baseline, before `voc_training`. `math_primary` and `lang_primary` are two separate, imperfect measurements of the person's ability, which itself is not recorded. `voc_training` was chosen by the young adults and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `job_satisfaction` comes from the follow-up survey.

`math_primary`, the proxy meant to stand in for treatment selection, changes `earnings` directly.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `parent_school` | parents' years of schooling |
| `prior_wage` | hourly wage at the last job, $ |
| `married` | married (1 = yes) |
| `experience` | years of work experience |
| `region_unemp` | regional unemployment rate, % |
| `children` | number of children |
| `months_unemp` | months unemployed before baseline |
| `union` | union member before baseline (1 = yes) |
| `math_primary` | primary-school math score |
| `lang_primary` | primary-school language score |
| `voc_training` | completed vocational training (1 = yes) |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `earnings` | monthly earnings, thousands |

## Question

What is the average effect of completing vocational training on monthly earnings across all young adults?

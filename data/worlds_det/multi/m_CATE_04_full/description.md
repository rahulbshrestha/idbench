A household survey of young adults with schooling histories, training and earnings. The data contain 6,000 rows.

`age`, `female`, `parent_school`, `months_unemp`, `experience` and `union` were recorded at baseline, before `voc_training`. `math_primary` and `lang_primary` are two separate, imperfect measurements of the person's ability, which itself is not recorded. `voc_training` was assigned by a computer-generated lottery. `job_satisfaction` was recorded at the follow-up, at the same time as `earnings`.

`math_primary`, the proxy meant to stand in for treatment selection, changes `earnings` directly.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `parent_school` | parents' years of schooling |
| `months_unemp` | months unemployed before baseline |
| `experience` | years of work experience |
| `union` | union member before baseline (1 = yes) |
| `math_primary` | primary-school math score |
| `lang_primary` | primary-school language score |
| `voc_training` | completed vocational training (1 = yes) |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `earnings` | monthly earnings, thousands |

## Question

What is the average effect of completing vocational training on monthly earnings among women?

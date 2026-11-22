A household survey of young adults with schooling histories, training and earnings. The data contain 12,000 rows.

`age`, `female`, `parent_school`, `region_unemp`, `children`, `married`, `prior_wage`, `experience`, `union` and `months_unemp` were recorded at baseline, before `voc_training`. `math_primary` and `lang_primary` are two separate, imperfect measurements of the person's ability, which itself is not recorded. `closeness_centre` measures how close the young adult lived to a training centre; it varies continuously across young adults. It is unrelated to the young adult's unrecorded characteristics. `voc_training` was chosen by the young adults and the staff working with them; the choice took account of `age`, `female`, `region_unemp`, `children`, `married`, `prior_wage` and `closeness_centre`. The choice also depended on the person's ability, which was not recorded. `job_satisfaction` was recorded at the follow-up, at the same time as `earnings`. Apart from its effect on `voc_training`, `closeness_centre` has no effect on `earnings`. No young adult is less likely to take `voc_training` because of `closeness_centre`.

`math_primary`, the proxy meant to stand in for treatment selection, changes `earnings` directly. The effect differs across young adults (it varies with `female` and the person's ability), so the complier effect is not the population effect.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `parent_school` | parents' years of schooling |
| `region_unemp` | regional unemployment rate, % |
| `children` | number of children |
| `married` | married (1 = yes) |
| `prior_wage` | hourly wage at the last job, $ |
| `experience` | years of work experience |
| `union` | union member before baseline (1 = yes) |
| `months_unemp` | months unemployed before baseline |
| `math_primary` | primary-school math score |
| `lang_primary` | primary-school language score |
| `closeness_centre` | closeness to the nearest training centre (higher = closer) |
| `voc_training` | completed vocational training (1 = yes) |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `earnings` | monthly earnings, thousands |

## Question

What is the average effect of completing vocational training on monthly earnings across all young adults?

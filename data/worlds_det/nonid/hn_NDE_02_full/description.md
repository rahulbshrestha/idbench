A school deworming programme followed up for two decades with school records and adult earnings. The data contain 1,500 rows.

`age`, `girl`, `worm_load`, `bmi`, `insured_before`, `n_meds`, `household_size`, `smoker` and `distance_km` were recorded at baseline, before `dewormed`. `dewormed` was chosen by the children and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the child's underlying health, which was not recorded. `school_part` also depended on the parents' investment in the child, which was not recorded and which also shapes `earnings`. `nutrition` and `school_part` were measured after `dewormed` began and before `earnings`. `satisfaction` comes from the follow-up survey.

`nutrition` is changed by `dewormed` and then affects both `school_part` and `earnings`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `age` | age at baseline |
| `girl` | girl (1 = yes) |
| `worm_load` | worm-load index at baseline |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `n_meds` | regular medications |
| `household_size` | household members |
| `smoker` | current smoker (1 = yes) |
| `distance_km` | km to the nearest clinic |
| `dewormed` | received deworming (1 = yes) |
| `nutrition` | nutrition score |
| `school_part` | school participation two years later, % |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `earnings` | adult monthly earnings, $10s |

## Question

What is the average effect of deworming on adult monthly earnings that does not run through school participation two years later, that is, with school participation two years later kept at the value it would take without the treatment?

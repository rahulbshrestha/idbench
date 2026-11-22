A school deworming programme followed up for two decades with school records and adult earnings. The data contain 1,500 rows.

`age`, `girl`, `worm_load`, `bmi`, `n_meds` and `sbp` were recorded at baseline, before `dewormed`. `dewormed` was chosen by the children and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the child's underlying health, which was not recorded. `school_part` also depended on the parents' investment in the child, which was not recorded and which also shapes `earnings`. `nutrition` and `school_part` were measured after `dewormed` began and before `earnings`. `satisfaction` comes from the follow-up survey.

Treatment was not randomized: `dewormed` was chosen by the people involved; it depends on `age`, `girl`, `bmi` and `n_meds`, and on the child's underlying health. `school_part` was not assigned at random; it follows from `dewormed`, `age`, `nutrition` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `age` | age at baseline |
| `girl` | girl (1 = yes) |
| `worm_load` | worm-load index at baseline |
| `bmi` | body-mass index |
| `n_meds` | regular medications |
| `sbp` | systolic blood pressure, mmHg |
| `dewormed` | received deworming (1 = yes) |
| `nutrition` | nutrition score |
| `school_part` | school participation two years later, % |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `earnings` | adult monthly earnings, $10s |

## Question

If school participation two years later were held at 80.0 for everyone, what would be the average effect of deworming on adult monthly earnings?

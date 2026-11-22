A school deworming programme followed up for two decades with school records and adult earnings. The data contain 6,000 rows.

`age`, `girl`, `worm_load`, `distance_km`, `n_meds`, `smoker`, `household_size` and `insured_before` were recorded at baseline, before `dewormed`. `dewormed` was chosen by the children and the staff working with them; the choice took account of `age`, `girl`, `distance_km`, `n_meds` and `smoker`. The choice also depended on the child's underlying health, which was not recorded. `school_part` also depended on the parents' investment in the child, which was not recorded and which also shapes `earnings`. `nutrition` and `school_part` were measured after `dewormed` began and before `earnings`. `satisfaction` was recorded at the follow-up, at the same time as `earnings`.

Treatment was not randomized: `dewormed` was chosen by the people involved; it depends on `age`, `girl`, `distance_km`, `n_meds` and `smoker`, and on the child's underlying health. `school_part` was not assigned at random; it follows from `dewormed`, `age`, `nutrition` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `age` | age at baseline |
| `girl` | girl (1 = yes) |
| `worm_load` | worm-load index at baseline |
| `distance_km` | km to the nearest clinic |
| `n_meds` | regular medications |
| `smoker` | current smoker (1 = yes) |
| `household_size` | household members |
| `insured_before` | insured in the year before (1 = yes) |
| `dewormed` | received deworming (1 = yes) |
| `nutrition` | nutrition score |
| `school_part` | school participation two years later, % |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `earnings` | adult monthly earnings, $10s |

## Question

If school participation two years later were held at 80.0 for everyone, what would be the average effect of deworming on adult monthly earnings?

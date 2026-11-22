A school deworming programme followed up for two decades with school records and adult earnings. The data contain 1,500 rows.

`age`, `girl`, `worm_load`, `bmi`, `insured_before`, `sbp`, `smoker`, `distance_km`, `n_meds` and `household_size` were recorded at baseline, before `dewormed`. `school_assigned` records whether the child's school was in the group assigned to the programme. It was determined by chance. The data combine two groups (`in_trial`): a trial (`in_trial` = 1) in which `dewormed` was assigned by lottery and `school_part` was recorded but follow-up ended before `earnings`; and an earlier cohort (`in_trial` = 0), before `dewormed` existed, in which both `school_part` and `earnings` were recorded. `nutrition` and `school_part` were measured after `dewormed` began and before `earnings`. `satisfaction` comes from the follow-up survey. Apart from its effect on `dewormed`, `school_assigned` has no effect on `earnings`. No child is less likely to take `dewormed` because of `school_assigned`. `dewormed` has the same effect on `earnings` for every child. `dewormed` affects `earnings` only through `school_part`. Nothing unrecorded affects both `school_part` and `earnings`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age at baseline |
| `girl` | girl (1 = yes) |
| `worm_load` | worm-load index at baseline |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `smoker` | current smoker (1 = yes) |
| `distance_km` | km to the nearest clinic |
| `n_meds` | regular medications |
| `household_size` | household members |
| `school_assigned` | school assigned to the programme (1 = yes) |
| `dewormed` | received deworming (1 = yes) |
| `nutrition` | nutrition score |
| `school_part` | school participation two years later, % |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `earnings` | adult monthly earnings, $10s |
| `in_trial` | in the programme schools (1) or the earlier cohort (0) |

## Question

What is the average effect of deworming on adult monthly earnings across all children?

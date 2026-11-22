A police department that phased in body-worn cameras by shift. The data contain 6,000 rows.

`tenure`, `female`, `prior_complaints`, `employed_before`, `school_years`, `gang_area` and `prior_arrests` were recorded at baseline, before `camera`. `assigned` records whether the officer was assigned to camera shifts. It was determined by chance. `camera` was chosen by the officers and the staff working with them; the choice took account of `tenure`, `female`, `employed_before` and `school_years`. The choice also depended on the officer's temperament, which was not recorded. `police_contacts` was recorded at the follow-up, at the same time as `complaints`. Apart from its effect on `camera`, `assigned` has no effect on `complaints`. No officer is less likely to take `camera` because of `assigned`.



## Variables

| Column | Meaning |
|---|---|
| `tenure` | years of service |
| `female` | female (1 = yes) |
| `prior_complaints` | complaints in prior years |
| `employed_before` | employed in the year before (1 = yes) |
| `school_years` | years of schooling |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `prior_arrests` | prior arrests |
| `assigned` | assigned to camera shifts (1 = yes) |
| `camera` | wore a body camera (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `complaints` | complaints per year |

## Question

What is the average effect of wearing a body camera on complaints per year among the officers who actually received it?

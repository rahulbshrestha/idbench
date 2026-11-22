A police department that phased in body-worn cameras by shift. The data contain 6,000 rows.

`tenure`, `female`, `prior_complaints`, `school_years`, `gang_area`, `neighbourhood_crime`, `prior_arrests`, `employed_before` and `age_first_arrest` were recorded at baseline, before `camera`. `assigned` records whether the officer was assigned to camera shifts. It was determined by chance. `camera` was chosen by the officers and the staff working with them; the choice took account of `tenure`, `female`, `school_years`, `gang_area`, `neighbourhood_crime` and `assigned`. The choice also depended on the officer's temperament, which was not recorded. `police_contacts` was recorded at the follow-up, at the same time as `complaints`. Apart from its effect on `camera`, `assigned` has no effect on `complaints`. No officer is less likely to take `camera` because of `assigned`.



## Variables

| Column | Meaning |
|---|---|
| `tenure` | years of service |
| `female` | female (1 = yes) |
| `prior_complaints` | complaints in prior years |
| `school_years` | years of schooling |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `prior_arrests` | prior arrests |
| `employed_before` | employed in the year before (1 = yes) |
| `age_first_arrest` | age at first arrest |
| `assigned` | assigned to camera shifts (1 = yes) |
| `camera` | wore a body camera (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `complaints` | complaints per year |

## Question

What is the average effect of wearing a body camera on complaints per year among the officers who would receive the treatment (wearing a body camera) if they are assigned to camera shifts, and would not receive it otherwise?

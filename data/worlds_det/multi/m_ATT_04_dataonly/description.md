A police department that phased in body-worn cameras by shift. The data contain 6,000 rows.

`tenure`, `female`, `prior_complaints`, `age_first_arrest`, `gang_area`, `employed_before`, `prior_arrests`, `neighbourhood_crime`, `school_years` and `household_income` were recorded at baseline, before `camera`. `assigned` records whether the officer was assigned to camera shifts. It was determined by chance. `camera` was chosen by the officers and the staff working with them; the choice took account of `tenure`, `female`, `age_first_arrest`, `gang_area`, `employed_before` and `prior_arrests`. Nothing else entered the choice. `complaints_prev` is the same outcome as `complaints`, measured once earlier; it was measured before `camera` began. `police_contacts` was recorded at the follow-up, at the same time as `complaints`. Apart from its effect on `camera`, `assigned` has no effect on `complaints`. No officer is less likely to take `camera` because of `assigned`. Without `camera`, the change from `complaints_prev` to `complaints` would on average have been the same for officers that took `camera` as for comparable officers that did not.



## Variables

| Column | Meaning |
|---|---|
| `tenure` | years of service |
| `female` | female (1 = yes) |
| `prior_complaints` | complaints in prior years |
| `age_first_arrest` | age at first arrest |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `employed_before` | employed in the year before (1 = yes) |
| `prior_arrests` | prior arrests |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `school_years` | years of schooling |
| `household_income` | household income, $1000s |
| `assigned` | assigned to camera shifts (1 = yes) |
| `camera` | wore a body camera (1 = yes) |
| `complaints_prev` | complaints the year before |
| `police_contacts` | police contacts after baseline |
| `complaints` | complaints per year |

## Question

What is the average effect of wearing a body camera on complaints per year among the officers who actually received it?

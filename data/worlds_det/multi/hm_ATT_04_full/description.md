A police department that phased in body-worn cameras by shift. The data contain 1,500 rows.

`tenure`, `female`, `prior_complaints`, `household_income`, `neighbourhood_crime`, `gang_area`, `prior_arrests`, `employed_before`, `school_years` and `age_first_arrest` were recorded at baseline, before `camera`. `assigned` records whether the officer was assigned to camera shifts. It was determined by chance. `camera` was chosen by the officers and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `complaints_prev` is the same outcome as `complaints`, measured once earlier; it was measured before `camera` began. `police_contacts` comes from the follow-up survey. Apart from its effect on `camera`, `assigned` has no effect on `complaints`. No officer is less likely to take `camera` because of `assigned`. Without `camera`, the change from `complaints_prev` to `complaints` would on average have been the same for officers that took `camera` as for comparable officers that did not.



## Variables

| Column | Meaning |
|---|---|
| `tenure` | years of service |
| `female` | female (1 = yes) |
| `prior_complaints` | complaints in prior years |
| `household_income` | household income, $1000s |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `prior_arrests` | prior arrests |
| `employed_before` | employed in the year before (1 = yes) |
| `school_years` | years of schooling |
| `age_first_arrest` | age at first arrest |
| `assigned` | assigned to camera shifts (1 = yes) |
| `camera` | wore a body camera (1 = yes) |
| `complaints_prev` | complaints the year before |
| `police_contacts` | police contacts after baseline |
| `complaints` | complaints per year |

## Question

What is the average effect of wearing a body camera on complaints per year among the officers who actually received it?

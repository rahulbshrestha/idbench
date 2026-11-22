A police department that phased in body-worn cameras by shift. The data contain 1,500 rows.

`tenure`, `female`, `prior_complaints`, `neighbourhood_crime`, `prior_arrests`, `gang_area`, `employed_before`, `school_years` and `household_income` were recorded at baseline, before `camera`. `assigned` records whether the officer was assigned to camera shifts. It was determined by chance. `camera` was chosen by the officers and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the officer's temperament, which was not recorded. `complaints_prev` is the same outcome as `complaints`, measured once earlier; it was measured before `camera` began. `police_contacts` comes from the follow-up survey. Apart from its effect on `camera`, `assigned` has no effect on `complaints`. No officer is less likely to take `camera` because of `assigned`. `camera` has the same effect on `complaints` for every officer.

The officer's temperament, which was not recorded, matters more for `complaints` than it did for `complaints_prev`, and officers where the officer's temperament is higher take `camera` more often: treated officers were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `tenure` | years of service |
| `female` | female (1 = yes) |
| `prior_complaints` | complaints in prior years |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `prior_arrests` | prior arrests |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `employed_before` | employed in the year before (1 = yes) |
| `school_years` | years of schooling |
| `household_income` | household income, $1000s |
| `assigned` | assigned to camera shifts (1 = yes) |
| `camera` | wore a body camera (1 = yes) |
| `complaints_prev` | complaints the year before |
| `police_contacts` | police contacts after baseline |
| `complaints` | complaints per year |

## Question

What is the average effect of wearing a body camera on complaints per year across all officers?

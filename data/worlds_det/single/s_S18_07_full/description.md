A police department that phased in body-worn cameras by shift. The data contain 6,000 rows.

`tenure`, `female`, `prior_complaints`, `employed_before`, `prior_arrests`, `gang_area`, `school_years`, `household_income`, `neighbourhood_crime` and `age_first_arrest` were recorded at baseline, before `camera`. `assigned` records whether the officer was assigned to camera shifts. It was determined by chance. `camera` was chosen by the officers and the staff working with them; the choice took account of `tenure`, `female`, `employed_before`, `prior_arrests`, `gang_area`, `school_years` and `assigned`. The choice also depended on the officer's temperament, which was not recorded. `complaints_prev` is the same outcome as `complaints`, measured once earlier; officers learned their `camera` status before it was measured. `police_contacts` was recorded at the follow-up, at the same time as `complaints`. Apart from its effect on `camera`, `assigned` has no effect on `complaints`. No officer is less likely to take `camera` because of `assigned`. `camera` has the same effect on `complaints` for every officer. Without `camera`, the change from `complaints_prev` to `complaints` would on average have been the same for officers that took `camera` as for comparable officers that did not.

`complaints_prev` was measured after `camera` was known, and treated officers had already responded.

## Variables

| Column | Meaning |
|---|---|
| `tenure` | years of service |
| `female` | female (1 = yes) |
| `prior_complaints` | complaints in prior years |
| `employed_before` | employed in the year before (1 = yes) |
| `prior_arrests` | prior arrests |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `school_years` | years of schooling |
| `household_income` | household income, $1000s |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `age_first_arrest` | age at first arrest |
| `assigned` | assigned to camera shifts (1 = yes) |
| `camera` | wore a body camera (1 = yes) |
| `complaints_prev` | complaints the year before |
| `police_contacts` | police contacts after baseline |
| `complaints` | complaints per year |

## Question

What is the average effect of wearing a body camera on complaints per year across all officers?

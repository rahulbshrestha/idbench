A police department that phased in body-worn cameras by shift. The data contain 6,000 rows.

`tenure`, `female`, `prior_complaints`, `household_income`, `neighbourhood_crime`, `age_first_arrest`, `employed_before`, `gang_area`, `school_years` and `prior_arrests` were recorded at baseline, before `camera`. `assigned` records whether the officer was assigned to camera shifts. It was determined by chance. `camera` was chosen by the officers and the staff working with them; the choice took account of `tenure`, `female`, `household_income`, `neighbourhood_crime`, `age_first_arrest`, `employed_before` and `assigned`. The choice also depended on the officer's temperament, which was not recorded. `police_contacts` was recorded at the follow-up, at the same time as `complaints`. No officer is less likely to take `camera` because of `assigned`.

`assigned` changes `complaints` directly, whether or not the officer takes `camera`.

## Variables

| Column | Meaning |
|---|---|
| `tenure` | years of service |
| `female` | female (1 = yes) |
| `prior_complaints` | complaints in prior years |
| `household_income` | household income, $1000s |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `age_first_arrest` | age at first arrest |
| `employed_before` | employed in the year before (1 = yes) |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `school_years` | years of schooling |
| `prior_arrests` | prior arrests |
| `assigned` | assigned to camera shifts (1 = yes) |
| `camera` | wore a body camera (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `complaints` | complaints per year |

## Question

What is the average effect of wearing a body camera on complaints per year among the officers who would receive the treatment (wearing a body camera) if they are assigned to camera shifts, and would not receive it otherwise?

A police department that phased in body-worn cameras by shift. The data contain 6,000 rows.

`tenure`, `female`, `prior_complaints`, `school_years`, `age_first_arrest`, `household_income`, `employed_before`, `gang_area`, `prior_arrests` and `neighbourhood_crime` were recorded at baseline, before `camera`. `assigned` records whether the officer was assigned to camera shifts. It was determined by chance. `camera` was chosen by the officers and the staff working with them; the choice took account of `tenure`, `female`, `school_years`, `age_first_arrest`, `household_income`, `employed_before` and `assigned`. The choice also depended on the officer's temperament, which was not recorded. `police_contacts` was recorded at the follow-up, at the same time as `complaints`. Apart from its effect on `camera`, `assigned` has no effect on `complaints`.



## Variables

| Column | Meaning |
|---|---|
| `tenure` | years of service |
| `female` | female (1 = yes) |
| `prior_complaints` | complaints in prior years |
| `school_years` | years of schooling |
| `age_first_arrest` | age at first arrest |
| `household_income` | household income, $1000s |
| `employed_before` | employed in the year before (1 = yes) |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `prior_arrests` | prior arrests |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `assigned` | assigned to camera shifts (1 = yes) |
| `camera` | wore a body camera (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `complaints` | complaints per year |

## Question

By how much does wearing a body camera shift the 75th percentile of complaints per year, comparing everyone receiving it with no one receiving it?

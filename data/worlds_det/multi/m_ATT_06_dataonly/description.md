Misdemeanour court records linked to voter files, with judges assigned by rotation. The data contain 6,000 rows.

`age`, `black`, `prior`, `gang_area`, `household_income`, `school_years`, `neighbourhood_crime`, `employed_before`, `age_first_arrest` and `prior_arrests` were recorded at baseline, before `jailed`. `jailed` was chosen by the defendants and the staff working with them; the choice took account of `age`, `black`, `gang_area`, `household_income`, `school_years` and `neighbourhood_crime`. Nothing else entered the choice. `turnout_prev` is the same outcome as `turnout`, measured once earlier; it was measured before `jailed` began. `police_contacts` was recorded at the follow-up, at the same time as `turnout`. Without `jailed`, the change from `turnout_prev` to `turnout` would on average have been the same for defendants that took `jailed` as for comparable defendants that did not.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `prior` | prior arrests |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `household_income` | household income, $1000s |
| `school_years` | years of schooling |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `employed_before` | employed in the year before (1 = yes) |
| `age_first_arrest` | age at first arrest |
| `prior_arrests` | prior arrests |
| `jailed` | spent time in jail (1 = yes) |
| `turnout_prev` | turnout score before the case |
| `police_contacts` | police contacts after baseline |
| `turnout` | turnout score |

## Question

What is the average effect of spending time in jail on turnout score among the defendants who actually received it?

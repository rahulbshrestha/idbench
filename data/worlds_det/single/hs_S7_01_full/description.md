Misdemeanour court records linked to voter files, with judges assigned by rotation. The data contain 1,500 rows.

`age`, `black`, `prior`, `school_years`, `employed_before`, `neighbourhood_crime`, `age_first_arrest`, `gang_area`, `prior_arrests` and `household_income` were recorded at baseline, before `jailed`. `jailed` was chosen by the defendants and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `turnout_prev` is the same outcome as `turnout`, measured once earlier; defendants learned their `jailed` status before it was measured. `police_contacts` comes from the follow-up survey. Without `jailed`, the change from `turnout_prev` to `turnout` would on average have been the same for defendants that took `jailed` as for comparable defendants that did not.

`turnout_prev` was measured after `jailed` was known, and treated defendants had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `prior` | prior arrests |
| `school_years` | years of schooling |
| `employed_before` | employed in the year before (1 = yes) |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `age_first_arrest` | age at first arrest |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `prior_arrests` | prior arrests |
| `household_income` | household income, $1000s |
| `jailed` | spent time in jail (1 = yes) |
| `turnout_prev` | turnout score before the case |
| `police_contacts` | police contacts after baseline |
| `turnout` | turnout score |

## Question

What is the average effect of spending time in jail on turnout score among the defendants who actually received it?

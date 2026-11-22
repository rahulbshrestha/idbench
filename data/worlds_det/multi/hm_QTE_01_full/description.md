Felony court records linked to voter files, with cases assigned to judges of differing harshness. The data contain 1,500 rows.

`age`, `black`, `prior`, `neighbourhood_crime`, `gang_area`, `employed_before`, `school_years`, `age_first_arrest`, `prior_arrests` and `household_income` were recorded at baseline, before `incarcerated`. `harsh_judge` records whether the defendant's case was assigned to one of the harsher judges. `incarcerated` was chosen by the defendants and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `police_contacts` comes from the follow-up survey. Apart from its effect on `incarcerated`, `harsh_judge` has no effect on `voted`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `prior` | prior convictions |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `employed_before` | employed in the year before (1 = yes) |
| `school_years` | years of schooling |
| `age_first_arrest` | age at first arrest |
| `prior_arrests` | prior arrests |
| `household_income` | household income, $1000s |
| `harsh_judge` | assigned to a harsh judge (1 = yes) |
| `incarcerated` | sentenced to prison (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `voted` | turnout score |

## Question

By how much does being sentenced to prison shift the 75th percentile of turnout score, comparing everyone receiving it with no one receiving it?

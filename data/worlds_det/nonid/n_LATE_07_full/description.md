Felony court records linked to voter files, with cases assigned to judges of differing harshness. The data contain 6,000 rows.

`age`, `black`, `prior`, `neighbourhood_crime`, `prior_arrests`, `household_income`, `gang_area`, `school_years`, `age_first_arrest` and `employed_before` were recorded at baseline, before `incarcerated`. `harsh_judge` records whether the defendant's case was assigned to one of the harsher judges. It was determined by chance. `incarcerated` was chosen by the defendants and the staff working with them; the choice took account of `age`, `black`, `neighbourhood_crime`, `prior_arrests`, `household_income`, `gang_area` and `harsh_judge`. The choice also depended on the defendant's civic engagement, which was not recorded. `police_contacts` was recorded at the follow-up, at the same time as `voted`. No defendant is less likely to take `incarcerated` because of `harsh_judge`.

`harsh_judge` changes `voted` directly, whether or not the defendant takes `incarcerated`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `prior` | prior convictions |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `prior_arrests` | prior arrests |
| `household_income` | household income, $1000s |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `school_years` | years of schooling |
| `age_first_arrest` | age at first arrest |
| `employed_before` | employed in the year before (1 = yes) |
| `harsh_judge` | assigned to a harsh judge (1 = yes) |
| `incarcerated` | sentenced to prison (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `voted` | turnout score |

## Question

What is the average effect of being sentenced to prison on turnout score among the defendants who would receive the treatment (being sentenced to prison) if their case goes to one of the harsher judges, and would not receive it otherwise?

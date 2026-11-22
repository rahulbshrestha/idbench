Felony court records linked to voter files, with cases assigned to judges of differing harshness. The data contain 6,000 rows.

`age`, `black`, `prior`, `age_first_arrest`, `prior_arrests`, `employed_before`, `school_years`, `neighbourhood_crime` and `household_income` were recorded at baseline, before `incarcerated`. `incarcerated` was assigned by a computer-generated lottery. `police_contacts` was recorded at the follow-up, at the same time as `voted`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `prior` | prior convictions |
| `age_first_arrest` | age at first arrest |
| `prior_arrests` | prior arrests |
| `employed_before` | employed in the year before (1 = yes) |
| `school_years` | years of schooling |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `household_income` | household income, $1000s |
| `incarcerated` | sentenced to prison (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `voted` | turnout score |

## Question

What is the average effect of being sentenced to prison on turnout score among black defendants?

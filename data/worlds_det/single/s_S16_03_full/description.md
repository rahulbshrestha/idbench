Felony court records linked to voter files, with cases assigned to judges of differing harshness. The data contain 6,000 rows.

`age`, `black`, `prior`, `prior_arrests`, `household_income` and `school_years` were recorded at baseline, before `incarcerated`. `harsh_judge` records whether the defendant's case was assigned to one of the harsher judges. It was determined by chance. `incarcerated` was chosen by the defendants and the staff working with them; the choice took account of `age`, `black`, `prior_arrests`, `household_income` and `harsh_judge`. The choice also depended on the defendant's civic engagement, which was not recorded. `police_contacts` was recorded at the follow-up, at the same time as `voted`. Apart from its effect on `incarcerated`, `harsh_judge` has no effect on `voted`. No defendant is less likely to take `incarcerated` because of `harsh_judge`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `prior` | prior convictions |
| `prior_arrests` | prior arrests |
| `household_income` | household income, $1000s |
| `school_years` | years of schooling |
| `harsh_judge` | assigned to a harsh judge (1 = yes) |
| `incarcerated` | sentenced to prison (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `voted` | turnout score |

## Question

What is the average effect of being sentenced to prison on turnout score among the defendants who would receive the treatment (being sentenced to prison) if their case goes to one of the harsher judges, and would not receive it otherwise?

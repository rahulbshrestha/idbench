Felony court records linked to voter files, with cases assigned to judges of differing harshness. The data contain 1,500 rows.

`age`, `black`, `prior`, `school_years`, `prior_arrests`, `age_first_arrest`, `neighbourhood_crime`, `gang_area` and `household_income` were recorded at baseline, before `incarcerated`. `harsh_judge` records whether the defendant's case was assigned to one of the harsher judges. `incarcerated` was available only to defendants that received `harsh_judge`; those defendants chose whether to take it up, taking account of information recorded at baseline. The choice also depended on the defendant's civic engagement, which was not recorded. `registered_prev` is the same outcome as `voted`, measured once earlier; defendants learned their `incarcerated` status before it was measured. `police_contacts` comes from the follow-up survey. Apart from its effect on `incarcerated`, `harsh_judge` has no effect on `voted`. No defendant is less likely to take `incarcerated` because of `harsh_judge`. Without `incarcerated`, the change from `registered_prev` to `voted` would on average have been the same for defendants that took `incarcerated` as for comparable defendants that did not.

`registered_prev` was measured after `incarcerated` was known, and treated defendants had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `prior` | prior convictions |
| `school_years` | years of schooling |
| `prior_arrests` | prior arrests |
| `age_first_arrest` | age at first arrest |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `household_income` | household income, $1000s |
| `harsh_judge` | assigned to a harsh judge (1 = yes) |
| `incarcerated` | sentenced to prison (1 = yes) |
| `registered_prev` | registration score before the case |
| `police_contacts` | police contacts after baseline |
| `voted` | turnout score |

## Question

What is the average effect of being sentenced to prison on turnout score among the defendants who actually received it?

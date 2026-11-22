Felony court records linked to voter files, with cases assigned to judges of differing harshness. The data contain 6,000 rows.

`age`, `black`, `prior`, `neighbourhood_crime`, `school_years`, `age_first_arrest`, `gang_area`, `prior_arrests` and `employed_before` were recorded at baseline, before `incarcerated`. `harsh_judge` records whether the defendant's case was assigned to one of the harsher judges. It was determined by chance. `incarcerated` was chosen by the defendants and the staff working with them; the choice took account of `age`, `black`, `neighbourhood_crime`, `school_years`, `age_first_arrest` and `harsh_judge`. The choice also depended on the defendant's civic engagement, which was not recorded. `registered_prev` is the same outcome as `voted`, measured once earlier; it was measured before `incarcerated` began. `police_contacts` was recorded at the follow-up, at the same time as `voted`. Apart from its effect on `incarcerated`, `harsh_judge` has no effect on `voted`. No defendant is less likely to take `incarcerated` because of `harsh_judge`. `incarcerated` has the same effect on `voted` for every defendant.

The defendant's civic engagement, which was not recorded, matters more for `voted` than it did for `registered_prev`, and defendants where the defendant's civic engagement is higher take `incarcerated` more often: treated defendants were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `prior` | prior convictions |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `school_years` | years of schooling |
| `age_first_arrest` | age at first arrest |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `prior_arrests` | prior arrests |
| `employed_before` | employed in the year before (1 = yes) |
| `harsh_judge` | assigned to a harsh judge (1 = yes) |
| `incarcerated` | sentenced to prison (1 = yes) |
| `registered_prev` | registration score before the case |
| `police_contacts` | police contacts after baseline |
| `voted` | turnout score |

## Question

What is the average effect of being sentenced to prison on turnout score across all defendants?

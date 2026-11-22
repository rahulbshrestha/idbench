Misdemeanour court records linked to voter files, with judges assigned by rotation. The data contain 6,000 rows.

`age`, `black`, `prior`, `age_first_arrest`, `prior_arrests`, `neighbourhood_crime` and `gang_area` were recorded at baseline, before `jailed`. `jailed` was chosen by the defendants and the staff working with them; the choice took account of `age`, `black`, `age_first_arrest` and `prior_arrests`. The choice also depended on the defendant's civic engagement, which was not recorded. `turnout_prev` is the same outcome as `turnout`, measured once earlier; it was measured before `jailed` began. `police_contacts` was recorded at the follow-up, at the same time as `turnout`.

The defendant's civic engagement, which was not recorded, matters more for `turnout` than it did for `turnout_prev`, and defendants where the defendant's civic engagement is higher take `jailed` more often: treated defendants were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `prior` | prior arrests |
| `age_first_arrest` | age at first arrest |
| `prior_arrests` | prior arrests |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `jailed` | spent time in jail (1 = yes) |
| `turnout_prev` | turnout score before the case |
| `police_contacts` | police contacts after baseline |
| `turnout` | turnout score |

## Question

What is the average effect of spending time in jail on turnout score among the defendants who actually received it?

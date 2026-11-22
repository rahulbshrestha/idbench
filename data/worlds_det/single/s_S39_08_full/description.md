Felony court records linked to voter files, with cases assigned to judges of differing harshness. The data contain 6,000 rows.

`age`, `black`, `prior`, `school_years`, `gang_area` and `age_first_arrest` were recorded at baseline, before `incarcerated`. `harsh_judge` records whether the defendant's case was assigned to one of the harsher judges. `incarcerated` was chosen by the defendants and the staff working with them; the choice took account of `age`, `black`, `school_years`, `gang_area` and `harsh_judge`. The choice also depended on the defendant's civic engagement, which was not recorded. `registered_prev` is the same outcome as `voted`, measured once earlier; it was measured before `incarcerated` began. `police_contacts` was recorded at the follow-up, at the same time as `voted`. Apart from its effect on `incarcerated`, `harsh_judge` has no effect on `voted`. No defendant is less likely to take `incarcerated` because of `harsh_judge`. `incarcerated` has the same effect on `voted` for every defendant. Without `incarcerated`, the change from `registered_prev` to `voted` would on average have been the same for defendants that took `incarcerated` as for comparable defendants that did not.

`harsh_judge` was not handed out at random: defendants where the defendant's civic engagement, which was not recorded, is higher were more likely to get it, and the defendant's civic engagement also raises `voted`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `prior` | prior convictions |
| `school_years` | years of schooling |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `age_first_arrest` | age at first arrest |
| `harsh_judge` | assigned to a harsh judge (1 = yes) |
| `incarcerated` | sentenced to prison (1 = yes) |
| `registered_prev` | registration score before the case |
| `police_contacts` | police contacts after baseline |
| `voted` | turnout score |

## Question

What is the average effect of being sentenced to prison on turnout score across all defendants?

Misdemeanour court records linked to voter files, with judges assigned by rotation. The data contain 12,000 rows.

`age`, `black`, `prior`, `employed_before`, `age_first_arrest`, `gang_area` and `school_years` were recorded at baseline, before `jailed`. `judge_jail` is the jail rate of the judge the defendant was assigned to; it varies continuously across judges. It is unrelated to the defendant's unrecorded characteristics. `jailed` was chosen by the defendants and the staff working with them; the choice took account of `age`, `black`, `employed_before`, `age_first_arrest` and `judge_jail`. The choice also depended on the defendant's civic engagement, which was not recorded. `turnout_prev` is the same outcome as `turnout`, measured once earlier; defendants learned their `jailed` status before it was measured. `police_contacts` was recorded at the follow-up, at the same time as `turnout`. Apart from its effect on `jailed`, `judge_jail` has no effect on `turnout`. No defendant is less likely to take `jailed` because of `judge_jail`. Without `jailed`, the change from `turnout_prev` to `turnout` would on average have been the same for defendants that took `jailed` as for comparable defendants that did not.

`turnout_prev` was measured after `jailed` was known, and treated defendants had already responded. The effect differs across defendants (it varies with `black` and the defendant's civic engagement), so the complier effect is not the population effect. The effect differs between the kinds of defendants that take `jailed` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `prior` | prior arrests |
| `employed_before` | employed in the year before (1 = yes) |
| `age_first_arrest` | age at first arrest |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `school_years` | years of schooling |
| `judge_jail` | assigned judge's jail rate (higher = harsher) |
| `jailed` | spent time in jail (1 = yes) |
| `turnout_prev` | turnout score before the case |
| `police_contacts` | police contacts after baseline |
| `turnout` | turnout score |

## Question

What is the average effect of spending time in jail on turnout score across all defendants?

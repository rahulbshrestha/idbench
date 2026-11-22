County records of military surplus transfers to local police and crime statistics. The data contain 1,500 rows.

`pop_k`, `south`, `poverty`, `employed_before`, `gang_area`, `prior_arrests` and `household_income` were recorded at baseline, before `received`. Some counties already had `received` at the first measurement (`had_equipment`). Between the two measurements, take-up rose sharply in one group of counties (`near_depot` = 1) and little elsewhere. `crime_prev` is the same outcome as `crime`, measured once earlier; it was measured before `received` began. `police_contacts` comes from the follow-up survey.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `south` | southern county (1 = yes) |
| `poverty` | poverty rate, % |
| `employed_before` | employed in the year before (1 = yes) |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `prior_arrests` | prior arrests |
| `household_income` | household income, $1000s |
| `received` | police received military equipment (1 = yes) |
| `crime_prev` | crimes per 1000 before |
| `police_contacts` | police contacts after baseline |
| `crime` | crimes per 1000 |
| `near_depot` | county near a surplus depot (1 = yes) |
| `had_equipment` | held equipment at the earlier count (1 = yes) |

## Question

What is the average effect of receiving military equipment on crimes per 1000 among the counties in counties near a surplus depot who started the treatment (receiving military equipment) between the two measurements because take-up rose there?

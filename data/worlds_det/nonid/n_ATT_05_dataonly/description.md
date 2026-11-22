County records of military surplus transfers to local police and crime statistics. The data contain 6,000 rows.

`pop_k`, `south`, `poverty`, `prior_arrests`, `gang_area`, `school_years`, `age_first_arrest` and `neighbourhood_crime` were recorded at baseline, before `received`. `received` was chosen by the counties and the staff working with them; the choice took account of `pop_k`, `south`, `prior_arrests`, `gang_area` and `school_years`. The choice also depended on the county's policing culture, which was not recorded. `police_contacts` was recorded at the follow-up, at the same time as `crime`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `south` | southern county (1 = yes) |
| `poverty` | poverty rate, % |
| `prior_arrests` | prior arrests |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `school_years` | years of schooling |
| `age_first_arrest` | age at first arrest |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `received` | police received military equipment (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `crime` | crimes per 1000 |

## Question

What is the average effect of receiving military equipment on crimes per 1000 among the counties who actually received it?

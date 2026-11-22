County records of military surplus transfers to local police and crime statistics. The data contain 6,000 rows.

`pop_k`, `south`, `poverty`, `household_income`, `age_first_arrest`, `school_years`, `gang_area`, `prior_arrests`, `employed_before` and `neighbourhood_crime` were recorded at baseline, before `received`. `received` was chosen by the counties and the staff working with them; the choice took account of `pop_k`, `south`, `household_income`, `age_first_arrest`, `school_years` and `gang_area`. Nothing else entered the choice. `crime_prev` is the same outcome as `crime`, measured once earlier; counties learned their `received` status before it was measured. `police_contacts` was recorded at the follow-up, at the same time as `crime`. Without `received`, the change from `crime_prev` to `crime` would on average have been the same for counties that took `received` as for comparable counties that did not.

`crime_prev` was measured after `received` was known, and treated counties had already responded.

## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `south` | southern county (1 = yes) |
| `poverty` | poverty rate, % |
| `household_income` | household income, $1000s |
| `age_first_arrest` | age at first arrest |
| `school_years` | years of schooling |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `prior_arrests` | prior arrests |
| `employed_before` | employed in the year before (1 = yes) |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `received` | police received military equipment (1 = yes) |
| `crime_prev` | crimes per 1000 before |
| `police_contacts` | police contacts after baseline |
| `crime` | crimes per 1000 |

## Question

What is the average effect of receiving military equipment on crimes per 1000 among the counties who actually received it?

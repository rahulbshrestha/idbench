State-year records of gun deaths as states adopted handgun waiting periods at different dates. The data contain 2,400 rows.

The data follow 300 states over 8 years. Some states adopted `waiting` in year 4, some in year 6, and the rest never did; once adopted, `waiting` stayed in place.

Something else changed for every state at the date treatment began. Treatment was not assigned at random; the treated states were chosen. What sets the treated states apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate.

## Variables

| Column | Meaning |
|---|---|
| `state` | state |
| `year` | year |
| `waiting` | waiting period in force (1 = yes) |
| `gun_deaths` | gun deaths per 100,000 |

## Question

What is the average effect of a handgun waiting period on gun deaths per 100,000 over the state-years in which it was in place?

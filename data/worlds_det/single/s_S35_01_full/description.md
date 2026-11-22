County-year transfer payments across hurricane strikes in coastal counties. The data contain 2,400 rows.

The data follow 300 countys over 8 years. Some countys adopted `hit` in year 4, some in year 6, and the rest never did; once adopted, `hit` stayed in place.

Treatment was not assigned at random; the treated countys were chosen. What sets the treated countys apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. Something else changed for every county at the date treatment began.

## Variables

| Column | Meaning |
|---|---|
| `county` | county |
| `year` | year |
| `hit` | after a hurricane strike (1 = yes) |
| `transfers` | non-disaster transfers per capita, $ |

## Question

What is the average effect of a hurricane strike on non-disaster transfers per capita over the county-years in which it was in place?

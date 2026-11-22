County-year birth records across the years in which counties started the food-stamp programme. The data contain 2,400 rows.

The data follow 300 countys over 8 years. Some countys adopted `fsp` in year 4, some in year 6, and the rest never did; once adopted, `fsp` stayed in place.

Something else changed for every county at the date treatment began. What sets the treated countys apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. Treatment was not assigned at random; the treated countys were chosen.

## Variables

| Column | Meaning |
|---|---|
| `county` | county |
| `year` | year |
| `fsp` | food-stamp programme operating (1 = yes) |
| `lbw` | low-birth-weight births per 1,000 |

## Question

What is the average effect of the food-stamp programme on low-birth-weight births per 1,000 over the county-years in which it was in place?

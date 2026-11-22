County-quarter employment records along state borders as states raised minimum wages at different dates. The data contain 2,400 rows.

The data follow 300 countys over 8 quarters. Some countys adopted `min_wage_up` in quarter 4, some in quarter 6, and the rest never did; once adopted, `min_wage_up` stayed in place.

Treatment was not assigned at random; the treated countys were chosen. What sets the treated countys apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. Something else changed for every county at the date treatment began.

## Variables

| Column | Meaning |
|---|---|
| `county` | county |
| `quarter` | quarter |
| `min_wage_up` | state minimum wage raised (1 = yes) |
| `rest_emp` | restaurant employment, log ×100 |

## Question

What is the average effect of the minimum-wage increase on restaurant employment over the county-quarters in which it was in place?

City-month records of police stops and crime before and after a sharp fall in stops in one city. The data contain 1,066 rows.

The data follow 41 citys over 26 months. Every city adopted `depolicing` at the same time, from month 21 on; there is no city without it.

What sets the treated citys apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. Treatment was not assigned at random; the treated citys were chosen.

## Variables

| Column | Meaning |
|---|---|
| `city` | city |
| `month` | month |
| `depolicing` | after stops fell (1 = yes) |
| `violent` | violent crimes per 100,000 |

## Question

What is the average effect of the fall in police stops on violent crimes per 100,000 over the city-months in which it was in place?

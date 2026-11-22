City-month records of police stops and crime before and after a sharp fall in stops in one city. The data contain 1,066 rows.

The data follow 41 citys over 26 months. One city adopted `depolicing` from month 21 on; none of the other 40 did.

What sets the treated citys apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. Treatment was not assigned at random; the treated citys were chosen. Something else changed for every city at the date treatment began.

## Variables

| Column | Meaning |
|---|---|
| `city` | city |
| `month` | month |
| `depolicing` | after stops fell (1 = yes) |
| `violent` | violent crimes per 100,000 |

## Question

What is the average effect of the fall in police stops on violent crimes per 100,000 over the city-months in which it was in place?

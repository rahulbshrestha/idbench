City-year air-quality records as cities adopted vehicle and industry pollution rules. The data contain 1,066 rows.

The data follow 41 citys over 26 years. One city adopted `rule` from year 21 on; none of the other 40 did.

What sets the treated citys apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. Something else changed for every city at the date treatment began. Treatment was not assigned at random; the treated citys were chosen.

## Variables

| Column | Meaning |
|---|---|
| `city` | city |
| `year` | year |
| `rule` | pollution rule in force (1 = yes) |
| `pm` | particulate matter, µg/m³ |

## Question

What is the average effect of the pollution rule on particulate matter over the city-years in which it was in place?

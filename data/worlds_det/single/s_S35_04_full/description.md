City-year air-quality records as cities adopted vehicle and industry pollution rules. The data contain 2,400 rows.

The data follow 300 citys over 8 years. Some citys adopted `rule` in year 4, some in year 6, and the rest never did; once adopted, `rule` stayed in place.

Something else changed for every city at the date treatment began. Treatment was not assigned at random; the treated citys were chosen. What sets the treated citys apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate.

## Variables

| Column | Meaning |
|---|---|
| `city` | city |
| `year` | year |
| `rule` | pollution rule in force (1 = yes) |
| `pm` | particulate matter, µg/m³ |

## Question

What is the average effect of the pollution rule on particulate matter over the city-years in which it was in place?

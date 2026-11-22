City-month crime records around the months when earned-income refunds are paid out. The data contain 1,066 rows.

The data follow 41 citys over 26 months. Every city adopted `refund_season` at the same time, from month 21 on; there is no city without it.

What sets the treated citys apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. Treatment was not assigned at random; the treated citys were chosen.

## Variables

| Column | Meaning |
|---|---|
| `city` | city |
| `month` | month |
| `refund_season` | after refunds were paid (1 = yes) |
| `property_crime` | property crimes per 100,000 |

## Question

What is the average effect of the refund season on property crimes per 100,000 over the city-months in which it was in place?

Province-year labour-force records across a large universal childcare subsidy introduced in one province. The data contain 1,066 rows.

The data follow 41 provinces over 26 years. One province adopted `subsidy` from year 21 on; none of the other 40 did.

Treatment was not assigned at random; the treated provinces were chosen. What sets the treated provinces apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. Something else changed for every province at the date treatment began.

## Variables

| Column | Meaning |
|---|---|
| `province` | province |
| `year` | year |
| `subsidy` | universal childcare subsidy in place (1 = yes) |
| `mom_emp` | employment rate of mothers of young children, % |

## Question

What is the average effect of the universal childcare subsidy on employment rate of mothers of young children over the province-years in which it was in place?

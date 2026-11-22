State-year records of child mortality across the period in which states expanded Medicaid eligibility at different dates. The data contain 2,400 rows.

The data follow 300 states over 8 years. Some states adopted `expanded` in year 4, some in year 6, and the rest never did; once adopted, `expanded` stayed in place.

What sets the treated states apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. Treatment was not assigned at random; the treated states were chosen. Something else changed for every state at the date treatment began.

## Variables

| Column | Meaning |
|---|---|
| `state` | state |
| `year` | year |
| `expanded` | expanded Medicaid eligibility (1 = yes) |
| `child_mortality` | child deaths per 100,000 |

## Question

What is the average effect of the Medicaid eligibility expansion on child deaths per 100,000 over the state-years in which it was in place?

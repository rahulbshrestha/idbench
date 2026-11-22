Province-year records of opium cultivation across a period of military operations. The data contain 1,066 rows.

The data follow 41 provinces over 26 years. One province adopted `operation` from year 21 on; none of the other 40 did.

Treatment was not assigned at random; the treated provinces were chosen. What sets the treated provinces apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. Something else changed for every province at the date treatment began.

## Variables

| Column | Meaning |
|---|---|
| `province` | province |
| `year` | year |
| `operation` | major military operation under way (1 = yes) |
| `opium_ha` | opium cultivation, log hectares ×10 |

## Question

What is the average effect of the military operation on opium cultivation over the province-years in which it was in place?

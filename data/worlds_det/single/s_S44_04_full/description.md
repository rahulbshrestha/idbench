Precinct-month records of police stops before and after a department memo on stop practices. The data contain 1,066 rows.

The data follow 41 precincts over 26 months. Every precinct adopted `memo` at the same time, from month 21 on; there is no precinct without it.

What sets the treated precincts apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. Treatment was not assigned at random; the treated precincts were chosen.

## Variables

| Column | Meaning |
|---|---|
| `precinct` | precinct |
| `month` | month |
| `memo` | after the memo (1 = yes) |
| `hit_rate` | share of stops that found contraband, % |

## Question

What is the average effect of the memo on stop practices on share of stops that found contraband over the precinct-months in which it was in place?

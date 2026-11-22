A get-out-the-vote campaign randomized across precincts, with varying shares of households contacted. The data contain 6,000 rows.

There are 300 precincts with 20 voters each. `precinct_idx` describes the precinct; `age` describes the voter. `share_contacted_others` is the share of the other members of the voter's precinct who received `contacted`. Each precinct was assigned by lottery a coverage level (`coverage`) of 0.2 or 0.7; within the precinct, each voter received `contacted` by lottery with that probability.

An untreated voter's `turnout_score` rises with the share of the other members of its precinct who are treated, so one voter's treatment changes other voters' outcomes.

## Variables

| Column | Meaning |
|---|---|
| `precinct_id` | precinct |
| `precinct_idx` | precinct turnout history index |
| `coverage` | assigned share of households contacted |
| `age` | age in years |
| `contacted` | household contacted (1 = yes) |
| `share_contacted_others` | share of other households contacted |
| `turnout_score` | turnout score |

## Question

For a voter that does not itself get the treatment (being contacted by the campaign), what is the average change in turnout score if the share of the other members of its precinct receiving it rises from 0.2 to 0.7?

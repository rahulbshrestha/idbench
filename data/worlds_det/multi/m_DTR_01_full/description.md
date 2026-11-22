Bank clients offered a commitment savings account that restricted withdrawals. The data contain 8,000 rows.

`age` and `female` were recorded at enrolment. Treatment had two stages: `opened` at the start, then `balance_6m` was measured, then `kept`. Units were assigned by lottery (`arm`) either to a strategy (give `opened`; then give `kept` only if `balance_6m` is below 27.1) or to no treatment at either stage. Staff could depart from the strategy at stage 2 based on how the client was doing.

`balance_6m` is changed by `opened` and also drives `kept`. A single adjustment set must either adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 confounded); and the rule itself depends on `balance_6m`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `arm` | offered the account (1 = yes) |
| `opened` | opened the account (1 = yes) |
| `balance_6m` | balance after 6 months, $10s |
| `kept` | kept depositing after 6 months (1 = yes) |
| `savings` | total savings after a year, $10s |

## Question

What would be the average total savings after a year if every client had "opened the account" and then had "kept depositing after 6 months" only when balance after 6 months was below 27.1, compared with no client ever having either?

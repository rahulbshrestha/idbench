Administrative records of lottery players who won prizes of different sizes. The data contain 8,000 rows.

`age`, `female` and `income_k` were recorded at enrolment. `tickets` measures how easy it was for the winner to obtain a high `prize`; it varies continuously across winners. `prize` was assigned by lottery to one of five equally spaced levels from 0.0 to 8.0. `earn_prev` is the same outcome as `earnings`, measured once earlier; doses were already known when it was measured.

`earn_prev` was measured after doses were known, and winners had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income_k` | income before the win, $1000s |
| `tickets` | tickets bought, log |
| `prize` | prize, $10,000s |
| `earn_prev` | earnings before the win |
| `earnings` | annual earnings, $1000s |

## Question

Comparing two points on the dose-response curve of the prize: what is the average annual earnings if the prize were set to 6.0 for every winner, minus the average if it were set to 2.0?

A consumer lender that mailed loan offers with randomly varied interest rates. The data contain 8,000 rows.

`age`, `female` and `prior_loans` were recorded at enrolment. `branch_closeness` measures how easy it was for the client to obtain a high `rate_cut`; it varies continuously across clients. `rate_cut` was assigned by lottery to one of five equally spaced levels from 0.0 to 6.0. `borrow_prev` is the same outcome as `borrowed`, measured once earlier; doses were already known when it was measured.

`borrow_prev` was measured after doses were known, and clients had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `prior_loans` | prior loans |
| `branch_closeness` | closeness to a branch (higher = closer) |
| `rate_cut` | interest-rate discount, pp |
| `borrow_prev` | amount borrowed the year before |
| `borrowed` | amount borrowed, $100s |

## Question

Comparing two points on the dose-response curve of the interest-rate discount: what is the average amount borrowed if the interest-rate discount were set to 4.5 for every client, minus the average if it were set to 1.5?

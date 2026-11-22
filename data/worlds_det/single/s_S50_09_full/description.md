Bank customers who opened commitment savings accounts and received text-message reminders. The data contain 6,000 rows.

`age`, `female`, `income`, `credit_score` and `email_opens` were recorded at baseline, before `reminded`. `reminded` was chosen by the savers and the staff working with them; the choice took account of `age`, `female` and `credit_score`. Nothing else entered the choice. `logins` and `deposits` were measured after `reminded` began and before `balance`. `complaints` was recorded at the follow-up, at the same time as `balance`. Nothing unrecorded affects both `deposits` and `balance`.

`deposits` was not assigned at random; it follows from `reminded`, `age`, `logins` and unrecorded factors. Treatment was not randomized: `reminded` was chosen by the people involved; it depends on `age`, `female` and `credit_score`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income` | monthly income, $100s |
| `credit_score` | credit score |
| `email_opens` | share of emails opened before baseline, % |
| `reminded` | received monthly reminders (1 = yes) |
| `logins` | account logins |
| `deposits` | deposits made |
| `complaints` | complaints after baseline |
| `balance` | account balance, $ |

## Question

If deposits made were held at 12.0 for everyone, what would be the average effect of monthly reminders on account balance?

Bank customers who opened commitment savings accounts and received text-message reminders. The data contain 6,000 rows.

`age`, `female`, `income`, `age_band`, `credit_score`, `email_opens`, `past_purchases`, `tenure_months` and `app_user` were recorded at baseline, before `reminded`. `reminded` was chosen by the savers and the staff working with them; the choice took account of `age`, `female`, `age_band`, `credit_score` and `email_opens`. The choice also depended on the saver's discipline, which was not recorded. `logins` and `deposits` were measured after `reminded` began and before `balance`. `complaints` was recorded at the follow-up, at the same time as `balance`. `reminded` has the same effect on `balance` for every saver. `reminded` affects `balance` only through `deposits`. Nothing unrecorded affects both `deposits` and `balance`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income` | monthly income, $100s |
| `age_band` | age band, 1–6 |
| `credit_score` | credit score |
| `email_opens` | share of emails opened before baseline, % |
| `past_purchases` | purchases in the prior year |
| `tenure_months` | months as a customer |
| `app_user` | uses the mobile app (1 = yes) |
| `reminded` | received monthly reminders (1 = yes) |
| `logins` | account logins |
| `deposits` | deposits made |
| `complaints` | complaints after baseline |
| `balance` | account balance, $ |

## Question

What is the average effect of monthly reminders on account balance among the savers who actually received it?

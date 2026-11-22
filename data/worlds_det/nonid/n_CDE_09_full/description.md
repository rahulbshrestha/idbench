Bank customers who opened commitment savings accounts and received text-message reminders. The data contain 6,000 rows.

`age`, `female`, `income`, `email_opens`, `app_user`, `tenure_months`, `age_band`, `urban`, `credit_score` and `past_purchases` were recorded at baseline, before `reminded`. `reminded` was chosen by the savers and the staff working with them; the choice took account of `age`, `female`, `email_opens`, `app_user`, `tenure_months` and `age_band`. The choice also depended on the saver's discipline, which was not recorded. `deposits` also depended on the saver's attention to finances, which was not recorded and which also shapes `balance`. `logins` and `deposits` were measured after `reminded` began and before `balance`. `complaints` was recorded at the follow-up, at the same time as `balance`.

`deposits` was not assigned at random; it follows from `reminded`, `age`, `logins` and unrecorded factors. Treatment was not randomized: `reminded` was chosen by the people involved; it depends on `age`, `female`, `email_opens`, `app_user`, `tenure_months` and `age_band`, and on the saver's discipline.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income` | monthly income, $100s |
| `email_opens` | share of emails opened before baseline, % |
| `app_user` | uses the mobile app (1 = yes) |
| `tenure_months` | months as a customer |
| `age_band` | age band, 1–6 |
| `urban` | lives in a city (1 = yes) |
| `credit_score` | credit score |
| `past_purchases` | purchases in the prior year |
| `reminded` | received monthly reminders (1 = yes) |
| `logins` | account logins |
| `deposits` | deposits made |
| `complaints` | complaints after baseline |
| `balance` | account balance, $ |

## Question

If deposits made were held at 13.0 for everyone, what would be the average effect of monthly reminders on account balance?

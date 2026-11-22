Bank customers who opened commitment savings accounts and received text-message reminders. The data contain 1,500 rows.

`age`, `female`, `income`, `age_band`, `tenure_months`, `app_user`, `credit_score`, `urban` and `email_opens` were recorded at baseline, before `reminded`. `reminded` was chosen by the savers and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the saver's discipline, which was not recorded. `deposits` also depended on the saver's attention to finances, which was not recorded and which also shapes `balance`. `logins` and `deposits` were measured after `reminded` began and before `balance`. `complaints` comes from the follow-up survey.

Treatment was not randomized: `reminded` was chosen by the people involved; it depends on `age`, `female`, `age_band`, `tenure_months` and `app_user`, and on the saver's discipline. `deposits` was not assigned at random; it follows from `reminded`, `age`, `logins` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income` | monthly income, $100s |
| `age_band` | age band, 1–6 |
| `tenure_months` | months as a customer |
| `app_user` | uses the mobile app (1 = yes) |
| `credit_score` | credit score |
| `urban` | lives in a city (1 = yes) |
| `email_opens` | share of emails opened before baseline, % |
| `reminded` | received monthly reminders (1 = yes) |
| `logins` | account logins |
| `deposits` | deposits made |
| `complaints` | complaints after baseline |
| `balance` | account balance, $ |

## Question

If deposits made were held at 11.0 for everyone, what would be the average effect of monthly reminders on account balance?

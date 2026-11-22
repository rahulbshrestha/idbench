Bank customers who opened commitment savings accounts and received text-message reminders. The data contain 6,000 rows.

`age`, `female`, `income`, `app_user`, `urban`, `email_opens`, `tenure_months`, `past_purchases`, `age_band` and `credit_score` were recorded at baseline, before `reminded`. The data combine a trial (`in_trial` = 1), in which `reminded` was assigned by lottery, and an observational sample (`in_trial` = 0), in which savers chose `reminded` themselves. `reached_goal` is recorded as yes or no in both. `complaints` was recorded at the follow-up, at the same time as `reached_goal`. `reminded` has the same effect on `reached_goal` for every saver.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income` | monthly income, $100s |
| `app_user` | uses the mobile app (1 = yes) |
| `urban` | lives in a city (1 = yes) |
| `email_opens` | share of emails opened before baseline, % |
| `tenure_months` | months as a customer |
| `past_purchases` | purchases in the prior year |
| `age_band` | age band, 1–6 |
| `credit_score` | credit score |
| `reminded` | received monthly reminders (1 = yes) |
| `complaints` | complaints after baseline |
| `reached_goal` | reached the savings goal (1 = yes) |
| `in_trial` | in the trial (1) or the bank's other customers (0) |

## Question

Among savers in the observational sample who chose the treatment (monthly reminders) and for whom "reached the savings goal" was yes, what is the probability that it would have been no without the treatment?

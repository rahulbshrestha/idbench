Records of low-income drug-plan enrollees assigned by default to plans priced below a regional benchmark. The data contain 6,000 rows.

`age`, `female`, `drugs`, `app_user`, `tenure_months`, `past_purchases`, `credit_score` and `email_opens` were recorded at baseline, before `defaulted`. `premium_gap` measures how far the plan's premium is below the regional benchmark, which sits at 0.0. `defaulted` was given to every enrollee with `premium_gap` at or above 0.0 and to no enrollee below it. `complaints` was recorded at the follow-up, at the same time as `spending`. `defaulted` has the same effect on `spending` for every enrollee. Nothing else changes for enrollees at the cutoff of `premium_gap`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `drugs` | number of regular prescriptions |
| `app_user` | uses the mobile app (1 = yes) |
| `tenure_months` | months as a customer |
| `past_purchases` | purchases in the prior year |
| `credit_score` | credit score |
| `email_opens` | share of emails opened before baseline, % |
| `premium_gap` | plan premium below the benchmark, $ |
| `defaulted` | assigned to the plan by default (1 = yes) |
| `complaints` | complaints after baseline |
| `spending` | annual drug spending, $100s |

## Question

What is the average effect of default assignment to the plan on annual drug spending among the enrollees who actually received it?

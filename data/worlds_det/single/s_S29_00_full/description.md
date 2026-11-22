Records of low-income drug-plan enrollees assigned by default to plans priced below a regional benchmark. The data contain 6,000 rows.

`age`, `female`, `drugs`, `app_user`, `credit_score`, `email_opens`, `urban`, `age_band`, `tenure_months` and `past_purchases` were recorded at baseline, before `defaulted`. `premium_gap` measures how far the plan's premium is below the regional benchmark, which sits at 0.0. `defaulted` was given to every enrollee with `premium_gap` at or above 0.0 and to no enrollee below it. `complaints` was recorded at the follow-up, at the same time as `spending`. Nothing else changes for enrollees at the cutoff of `premium_gap`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `drugs` | number of regular prescriptions |
| `app_user` | uses the mobile app (1 = yes) |
| `credit_score` | credit score |
| `email_opens` | share of emails opened before baseline, % |
| `urban` | lives in a city (1 = yes) |
| `age_band` | age band, 1–6 |
| `tenure_months` | months as a customer |
| `past_purchases` | purchases in the prior year |
| `premium_gap` | plan premium below the benchmark, $ |
| `defaulted` | assigned to the plan by default (1 = yes) |
| `complaints` | complaints after baseline |
| `spending` | annual drug spending, $100s |

## Question

What is the average effect of default assignment to the plan on annual drug spending for all enrollees exactly at the threshold value 0.0 of the plan premium below the benchmark (every such enrollee, whatever its treatment would have been)?

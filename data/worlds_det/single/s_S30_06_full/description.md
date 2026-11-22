Records of low-income drug-plan enrollees assigned by default to plans priced below a regional benchmark. The data contain 6,000 rows.

`age`, `female`, `drugs`, `tenure_months`, `past_purchases`, `app_user`, `email_opens`, `urban`, `credit_score` and `age_band` were recorded at baseline, before `defaulted`. `premium_gap` measures how far the plan's premium is below the regional benchmark, which sits at 0.0. `defaulted` was chosen by the enrollees and the staff working with them; the choice took account of `age`, `female`, `tenure_months`, `past_purchases`, `app_user`, `email_opens` and whether `premium_gap` is at or above the cutoff 0.0. The choice also depended on the enrollee's health needs, which was not recorded. `complaints` was recorded at the follow-up, at the same time as `spending`. Nothing else changes for enrollees at the cutoff of `premium_gap`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `drugs` | number of regular prescriptions |
| `tenure_months` | months as a customer |
| `past_purchases` | purchases in the prior year |
| `app_user` | uses the mobile app (1 = yes) |
| `email_opens` | share of emails opened before baseline, % |
| `urban` | lives in a city (1 = yes) |
| `credit_score` | credit score |
| `age_band` | age band, 1–6 |
| `premium_gap` | plan premium below the benchmark, $ |
| `defaulted` | assigned to the plan by default (1 = yes) |
| `complaints` | complaints after baseline |
| `spending` | annual drug spending, $100s |

## Question

What is the average effect of default assignment to the plan on annual drug spending among the enrollees at the threshold value 0.0 of the plan premium below the benchmark who would receive the treatment (default assignment to the plan) if they were above the threshold, and would not receive it otherwise?

Records of low-income drug-plan enrollees assigned by default to plans priced below a regional benchmark. The data contain 1,500 rows.

`age`, `female`, `drugs`, `age_band`, `credit_score`, `tenure_months` and `past_purchases` were recorded at baseline, before `defaulted`. `premium_gap` measures how far the plan's premium is below the regional benchmark, which sits at 0.0. `defaulted` was chosen by the enrollees and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the enrollee's health needs, which was not recorded. `complaints` comes from the follow-up survey. Nothing else changes for enrollees at the cutoff of `premium_gap`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `drugs` | number of regular prescriptions |
| `age_band` | age band, 1–6 |
| `credit_score` | credit score |
| `tenure_months` | months as a customer |
| `past_purchases` | purchases in the prior year |
| `premium_gap` | plan premium below the benchmark, $ |
| `defaulted` | assigned to the plan by default (1 = yes) |
| `complaints` | complaints after baseline |
| `spending` | annual drug spending, $100s |

## Question

What is the average effect of default assignment to the plan on annual drug spending among the enrollees at the threshold value 0.0 of the plan premium below the benchmark who would receive the treatment (default assignment to the plan) if they were above the threshold, and would not receive it otherwise?

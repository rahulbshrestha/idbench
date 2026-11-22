Records of low-income drug-plan enrollees assigned by default to plans priced below a regional benchmark. The data contain 1,500 rows.

`age`, `female`, `drugs`, `past_purchases`, `age_band` and `email_opens` were recorded at baseline, before `defaulted`. `premium_gap` measures how far the plan's premium is below the regional benchmark, which sits at 0.0. `defaulted` was given to every enrollee with `premium_gap` at or above 0.0 and to no enrollee below it. `complaints` comes from the follow-up survey. `defaulted` has the same effect on `spending` for every enrollee. Nothing else changes for enrollees at the cutoff of `premium_gap`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `drugs` | number of regular prescriptions |
| `past_purchases` | purchases in the prior year |
| `age_band` | age band, 1–6 |
| `email_opens` | share of emails opened before baseline, % |
| `premium_gap` | plan premium below the benchmark, $ |
| `defaulted` | assigned to the plan by default (1 = yes) |
| `complaints` | complaints after baseline |
| `spending` | annual drug spending, $100s |

## Question

What is the average effect of default assignment to the plan on annual drug spending across all enrollees?

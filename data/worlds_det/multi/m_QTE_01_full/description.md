Households offered free compact fluorescent light bulbs by a utility. The data contain 6,000 rows.

`hh_size`, `owner`, `bill_prev`, `tenure_months`, `credit_score`, `app_user`, `past_purchases` and `age_band` were recorded at baseline, before `installed`. `free_offer` records whether the household was offered free bulbs. It was determined by chance. `installed` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `owner`, `tenure_months`, `credit_score`, `app_user` and `free_offer`. Nothing else entered the choice. `complaints` was recorded at the follow-up, at the same time as `kwh`. Apart from its effect on `installed`, `free_offer` has no effect on `kwh`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `bill_prev` | electric bill before, $ |
| `tenure_months` | months as a customer |
| `credit_score` | credit score |
| `app_user` | uses the mobile app (1 = yes) |
| `past_purchases` | purchases in the prior year |
| `age_band` | age band, 1–6 |
| `free_offer` | offered free bulbs (1 = yes) |
| `installed` | installed the bulbs (1 = yes) |
| `complaints` | complaints after baseline |
| `kwh` | monthly kWh |

## Question

By how much does installing the energy-saving bulbs shift the 75th percentile of monthly kWh, comparing everyone receiving it with no one receiving it?

Households offered free compact fluorescent light bulbs by a utility. The data contain 1,500 rows.

`hh_size`, `owner`, `bill_prev`, `past_purchases`, `credit_score`, `age_band`, `urban`, `app_user`, `email_opens` and `tenure_months` were recorded at baseline, before `installed`. `free_offer` records whether the household was offered free bulbs. It was determined by chance. `installed` was assigned by a computer-generated lottery. `complaints` comes from the follow-up survey. Apart from its effect on `installed`, `free_offer` has no effect on `kwh`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `bill_prev` | electric bill before, $ |
| `past_purchases` | purchases in the prior year |
| `credit_score` | credit score |
| `age_band` | age band, 1–6 |
| `urban` | lives in a city (1 = yes) |
| `app_user` | uses the mobile app (1 = yes) |
| `email_opens` | share of emails opened before baseline, % |
| `tenure_months` | months as a customer |
| `free_offer` | offered free bulbs (1 = yes) |
| `installed` | installed the bulbs (1 = yes) |
| `complaints` | complaints after baseline |
| `kwh` | monthly kWh |

## Question

By how much does installing the energy-saving bulbs shift the 75th percentile of monthly kWh, comparing everyone receiving it with no one receiving it?

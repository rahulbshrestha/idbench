Households offered free compact fluorescent light bulbs by a utility. The data contain 6,000 rows.

`hh_size`, `owner`, `bill_prev`, `urban`, `tenure_months`, `past_purchases`, `email_opens`, `app_user`, `credit_score` and `age_band` were recorded at baseline, before `installed`. `free_offer` records whether the household was offered free bulbs. It was determined by chance. `installed` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `owner`, `urban`, `tenure_months`, `past_purchases`, `email_opens` and `free_offer`. The choice also depended on the household's energy habits, which was not recorded. `complaints` was recorded at the follow-up, at the same time as `kwh`. No household is less likely to take `installed` because of `free_offer`.

`free_offer` changes `kwh` directly, whether or not the household takes `installed`.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `bill_prev` | electric bill before, $ |
| `urban` | lives in a city (1 = yes) |
| `tenure_months` | months as a customer |
| `past_purchases` | purchases in the prior year |
| `email_opens` | share of emails opened before baseline, % |
| `app_user` | uses the mobile app (1 = yes) |
| `credit_score` | credit score |
| `age_band` | age band, 1–6 |
| `free_offer` | offered free bulbs (1 = yes) |
| `installed` | installed the bulbs (1 = yes) |
| `complaints` | complaints after baseline |
| `kwh` | monthly kWh |

## Question

What is the average effect of installing the energy-saving bulbs on monthly kWh among the households who would receive the treatment (installing the energy-saving bulbs) if they are offered free bulbs, and would not receive it otherwise?

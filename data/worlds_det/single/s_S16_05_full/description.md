Households offered free compact fluorescent light bulbs by a utility. The data contain 6,000 rows.

`hh_size`, `owner`, `bill_prev`, `tenure_months`, `email_opens`, `age_band`, `app_user` and `credit_score` were recorded at baseline, before `installed`. `free_offer` records whether the household was offered free bulbs. It was determined by chance. `installed` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `owner`, `tenure_months`, `email_opens`, `age_band` and `free_offer`. The choice also depended on the household's energy habits, which was not recorded. `complaints` was recorded at the follow-up, at the same time as `kwh`. Apart from its effect on `installed`, `free_offer` has no effect on `kwh`. No household is less likely to take `installed` because of `free_offer`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `bill_prev` | electric bill before, $ |
| `tenure_months` | months as a customer |
| `email_opens` | share of emails opened before baseline, % |
| `age_band` | age band, 1–6 |
| `app_user` | uses the mobile app (1 = yes) |
| `credit_score` | credit score |
| `free_offer` | offered free bulbs (1 = yes) |
| `installed` | installed the bulbs (1 = yes) |
| `complaints` | complaints after baseline |
| `kwh` | monthly kWh |

## Question

What is the average effect of installing the energy-saving bulbs on monthly kWh among the households who would receive the treatment (installing the energy-saving bulbs) if they are offered free bulbs, and would not receive it otherwise?

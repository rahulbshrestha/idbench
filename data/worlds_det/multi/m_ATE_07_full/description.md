Households offered free compact fluorescent light bulbs by a utility. The data contain 6,000 rows.

`hh_size`, `owner`, `bill_prev`, `tenure_months`, `email_opens`, `age_band`, `credit_score`, `urban`, `app_user` and `past_purchases` were recorded at baseline, before `installed`. `free_offer` records whether the household was offered free bulbs. It was determined by chance. `installed` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `owner`, `tenure_months`, `email_opens`, `age_band` and `credit_score`. Nothing else entered the choice. `kwh_prev` is the same outcome as `kwh`, measured once earlier; it was measured before `installed` began. `complaints` was recorded at the follow-up, at the same time as `kwh`. Apart from its effect on `installed`, `free_offer` has no effect on `kwh`. No household is less likely to take `installed` because of `free_offer`. `installed` has the same effect on `kwh` for every household. Without `installed`, the change from `kwh_prev` to `kwh` would on average have been the same for households that took `installed` as for comparable households that did not.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `bill_prev` | electric bill before, $ |
| `tenure_months` | months as a customer |
| `email_opens` | share of emails opened before baseline, % |
| `age_band` | age band, 1–6 |
| `credit_score` | credit score |
| `urban` | lives in a city (1 = yes) |
| `app_user` | uses the mobile app (1 = yes) |
| `past_purchases` | purchases in the prior year |
| `free_offer` | offered free bulbs (1 = yes) |
| `installed` | installed the bulbs (1 = yes) |
| `kwh_prev` | monthly kWh before |
| `complaints` | complaints after baseline |
| `kwh` | monthly kWh |

## Question

What is the average effect of installing the energy-saving bulbs on monthly kWh across all households?

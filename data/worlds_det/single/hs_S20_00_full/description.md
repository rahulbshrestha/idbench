Households offered free compact fluorescent light bulbs by a utility. The data contain 1,500 rows.

`hh_size`, `owner`, `bill_prev`, `urban`, `past_purchases`, `tenure_months`, `credit_score`, `app_user`, `email_opens` and `age_band` were recorded at baseline, before `installed`. `free_offer` records whether the household was offered free bulbs. It was determined by chance. `installed` was available only to households that received `free_offer`; those households chose whether to take it up, taking account of information recorded at baseline. The choice also depended on the household's energy habits, which was not recorded. `kwh_prev` is the same outcome as `kwh`, measured once earlier; it was measured before `installed` began. `complaints` comes from the follow-up survey. Apart from its effect on `installed`, `free_offer` has no effect on `kwh`. No household is less likely to take `installed` because of `free_offer`.

The household's energy habits, which was not recorded, matters more for `kwh` than it did for `kwh_prev`, and households where the household's energy habits is higher take `installed` more often: treated households were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `bill_prev` | electric bill before, $ |
| `urban` | lives in a city (1 = yes) |
| `past_purchases` | purchases in the prior year |
| `tenure_months` | months as a customer |
| `credit_score` | credit score |
| `app_user` | uses the mobile app (1 = yes) |
| `email_opens` | share of emails opened before baseline, % |
| `age_band` | age band, 1–6 |
| `free_offer` | offered free bulbs (1 = yes) |
| `installed` | installed the bulbs (1 = yes) |
| `kwh_prev` | monthly kWh before |
| `complaints` | complaints after baseline |
| `kwh` | monthly kWh |

## Question

What is the average effect of installing the energy-saving bulbs on monthly kWh among the households who actually received it?

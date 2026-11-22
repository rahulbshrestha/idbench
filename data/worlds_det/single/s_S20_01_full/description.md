Households offered free compact fluorescent light bulbs by a utility. The data contain 6,000 rows.

`hh_size`, `owner`, `bill_prev`, `tenure_months`, `urban` and `credit_score` were recorded at baseline, before `installed`. `free_offer` records whether the household was offered free bulbs. It was determined by chance. `installed` was available only to households that received `free_offer`; those households chose whether to take it up, taking account of `hh_size`, `owner`, `tenure_months` and `urban`. The choice also depended on the household's energy habits, which was not recorded. `kwh_prev` is the same outcome as `kwh`, measured once earlier; households learned their `installed` status before it was measured. `complaints` was recorded at the follow-up, at the same time as `kwh`. Apart from its effect on `installed`, `free_offer` has no effect on `kwh`. No household is less likely to take `installed` because of `free_offer`. Without `installed`, the change from `kwh_prev` to `kwh` would on average have been the same for households that took `installed` as for comparable households that did not.

`kwh_prev` was measured after `installed` was known, and treated households had already responded.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `bill_prev` | electric bill before, $ |
| `tenure_months` | months as a customer |
| `urban` | lives in a city (1 = yes) |
| `credit_score` | credit score |
| `free_offer` | offered free bulbs (1 = yes) |
| `installed` | installed the bulbs (1 = yes) |
| `kwh_prev` | monthly kWh before |
| `complaints` | complaints after baseline |
| `kwh` | monthly kWh |

## Question

What is the average effect of installing the energy-saving bulbs on monthly kWh among the households who actually received it?

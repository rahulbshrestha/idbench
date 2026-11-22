Sales records from a grocery chain that added fair-trade labels to some products in some stores. The data contain 6,000 rows.

`price`, `premium`, `shelf_m`, `age_band`, `urban`, `email_opens`, `credit_score`, `past_purchases`, `app_user` and `tenure_months` were recorded at baseline, before `labelled`. `labelled` was assigned by a computer-generated lottery. `complaints` was recorded at the follow-up, at the same time as `sales`.



## Variables

| Column | Meaning |
|---|---|
| `price` | price, $ |
| `premium` | premium brand (1 = yes) |
| `shelf_m` | shelf space, m |
| `age_band` | age band, 1–6 |
| `urban` | lives in a city (1 = yes) |
| `email_opens` | share of emails opened before baseline, % |
| `credit_score` | credit score |
| `past_purchases` | purchases in the prior year |
| `app_user` | uses the mobile app (1 = yes) |
| `tenure_months` | months as a customer |
| `labelled` | carried the fair-trade label (1 = yes) |
| `complaints` | complaints after baseline |
| `sales` | weekly units sold |

## Question

By how much does the fair-trade label shift the 75th percentile of weekly product-weeks sold, comparing everyone receiving it with no one receiving it?

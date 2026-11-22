Grocery scanner data from stores that posted tax-inclusive price tags on some aisles. The data contain 6,000 rows.

`price`, `promo`, `shelf_m`, `tenure_months`, `email_opens`, `past_purchases`, `age_band`, `app_user`, `urban` and `credit_score` were recorded at baseline, before `tag`. `tag` was assigned by a computer-generated lottery. `complaints` was recorded at the follow-up, at the same time as `sales`.



## Variables

| Column | Meaning |
|---|---|
| `price` | price, $ |
| `promo` | on promotion (1 = yes) |
| `shelf_m` | shelf space, m |
| `tenure_months` | months as a customer |
| `email_opens` | share of emails opened before baseline, % |
| `past_purchases` | purchases in the prior year |
| `age_band` | age band, 1–6 |
| `app_user` | uses the mobile app (1 = yes) |
| `urban` | lives in a city (1 = yes) |
| `credit_score` | credit score |
| `tag` | tax-inclusive tag shown (1 = yes) |
| `complaints` | complaints after baseline |
| `sales` | weekly units sold |

## Question

By how much does the tax-inclusive price tag shift the 75th percentile of weekly product-weeks sold, comparing everyone receiving it with no one receiving it?

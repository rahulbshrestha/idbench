Grocery scanner data from stores that posted tax-inclusive price tags on some aisles. The data contain 6,000 rows.

`price`, `promo`, `shelf_m`, `app_user`, `tenure_months`, `credit_score`, `age_band`, `past_purchases`, `email_opens` and `urban` were recorded at baseline, before `tag`. `tag` was chosen by the product-weeks and the staff working with them; the choice took account of `price`, `promo`, `app_user`, `tenure_months`, `credit_score` and `age_band`. The choice also depended on the product's popularity, which was not recorded. `complaints` was recorded at the follow-up, at the same time as `sales`.



## Variables

| Column | Meaning |
|---|---|
| `price` | price, $ |
| `promo` | on promotion (1 = yes) |
| `shelf_m` | shelf space, m |
| `app_user` | uses the mobile app (1 = yes) |
| `tenure_months` | months as a customer |
| `credit_score` | credit score |
| `age_band` | age band, 1–6 |
| `past_purchases` | purchases in the prior year |
| `email_opens` | share of emails opened before baseline, % |
| `urban` | lives in a city (1 = yes) |
| `tag` | tax-inclusive tag shown (1 = yes) |
| `complaints` | complaints after baseline |
| `sales` | weekly units sold |

## Question

What is the average effect of the tax-inclusive price tag on weekly product-weeks sold among products on promotion?

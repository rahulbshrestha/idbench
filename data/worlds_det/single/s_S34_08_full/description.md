Grocery scanner data from stores that posted tax-inclusive price tags on some aisles. The data contain 6,000 rows.

`price`, `promo`, `shelf_m`, `email_opens`, `app_user`, `tenure_months`, `age_band`, `credit_score`, `urban` and `past_purchases` were recorded at baseline, before `tag`. `tag` was chosen by the product-weeks and the staff working with them; the choice took account of `price`, `promo`, `email_opens`, `app_user`, `tenure_months` and `age_band`. The choice also depended on the product's popularity, which was not recorded. `sales_prev` is the same outcome as `sales`, measured once earlier; it was measured before `tag` began. `complaints` was recorded at the follow-up, at the same time as `sales`. Without `tag`, the change from `sales_prev` to `sales` would on average have been the same for product-weeks that took `tag` as for comparable product-weeks that did not.



## Variables

| Column | Meaning |
|---|---|
| `price` | price, $ |
| `promo` | on promotion (1 = yes) |
| `shelf_m` | shelf space, m |
| `email_opens` | share of emails opened before baseline, % |
| `app_user` | uses the mobile app (1 = yes) |
| `tenure_months` | months as a customer |
| `age_band` | age band, 1–6 |
| `credit_score` | credit score |
| `urban` | lives in a city (1 = yes) |
| `past_purchases` | purchases in the prior year |
| `tag` | tax-inclusive tag shown (1 = yes) |
| `sales_prev` | weekly units sold before |
| `complaints` | complaints after baseline |
| `sales` | weekly units sold |

## Question

What is the average effect of the tax-inclusive price tag on weekly product-weeks sold among the product-weeks who actually received it?

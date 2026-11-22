Grocery scanner data from stores that posted tax-inclusive price tags on some aisles. The data contain 6,000 rows.

`price`, `promo`, `shelf_m`, `tenure_months`, `email_opens`, `app_user`, `age_band`, `past_purchases` and `urban` were recorded at baseline, before `tag`. `tag` was introduced only in some areas (`treated_store` = 1) and, within those areas, only for eligible product-weeks (`tagged_aisle` = 1). `sales_prev` is the same outcome as `sales`, measured once earlier; it was measured before `tag` began. `complaints` was recorded at the follow-up, at the same time as `sales`.

Adopting areas (`treated_store`) and eligible product-weeks (`tagged_aisle`) each had their own change over time, unrelated to `tag`.

## Variables

| Column | Meaning |
|---|---|
| `price` | price, $ |
| `promo` | on promotion (1 = yes) |
| `shelf_m` | shelf space, m |
| `tenure_months` | months as a customer |
| `email_opens` | share of emails opened before baseline, % |
| `app_user` | uses the mobile app (1 = yes) |
| `age_band` | age band, 1–6 |
| `past_purchases` | purchases in the prior year |
| `urban` | lives in a city (1 = yes) |
| `tag` | tax-inclusive tag shown (1 = yes) |
| `sales_prev` | weekly units sold before |
| `complaints` | complaints after baseline |
| `sales` | weekly units sold |
| `treated_store` | store in the experiment (1 = yes) |
| `tagged_aisle` | product in a tagged aisle (1 = yes) |

## Question

What is the average effect of the tax-inclusive price tag on weekly product-weeks sold among the product-weeks who actually received it?

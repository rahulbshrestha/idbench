Grocery scanner data from stores that posted tax-inclusive price tags on some aisles. The data contain 1,500 rows.

`price`, `promo`, `shelf_m`, `age_band`, `credit_score`, `app_user`, `tenure_months`, `urban`, `email_opens` and `past_purchases` were recorded at baseline, before `tag`. `tag` was chosen by the product-weeks and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the product's popularity, which was not recorded. `sales_prev` is the same outcome as `sales`, measured once earlier; it was measured before `tag` began. `complaints` comes from the follow-up survey.

The effect differs between the kinds of product-weeks that take `tag` and those that do not, so the effect on the treated does not extend to the rest. The product's popularity, which was not recorded, matters more for `sales` than it did for `sales_prev`, and product-weeks where the product's popularity is higher take `tag` more often: treated product-weeks were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `price` | price, $ |
| `promo` | on promotion (1 = yes) |
| `shelf_m` | shelf space, m |
| `age_band` | age band, 1–6 |
| `credit_score` | credit score |
| `app_user` | uses the mobile app (1 = yes) |
| `tenure_months` | months as a customer |
| `urban` | lives in a city (1 = yes) |
| `email_opens` | share of emails opened before baseline, % |
| `past_purchases` | purchases in the prior year |
| `tag` | tax-inclusive tag shown (1 = yes) |
| `sales_prev` | weekly units sold before |
| `complaints` | complaints after baseline |
| `sales` | weekly units sold |

## Question

What is the average effect of the tax-inclusive price tag on weekly product-weeks sold across all product-weeks?

Sales records from a grocery chain that added fair-trade labels to some products in some stores. The data contain 1,500 rows.

`price`, `premium`, `shelf_m`, `urban`, `age_band`, `app_user` and `credit_score` were recorded at baseline, before `labelled`. `labelled` was chosen by the product-weeks and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the product's popularity, which was not recorded. `sales_prev` is the same outcome as `sales`, measured once earlier; it was measured before `labelled` began. `complaints` comes from the follow-up survey. Without `labelled`, the change from `sales_prev` to `sales` would on average have been the same for product-weeks that took `labelled` as for comparable product-weeks that did not.



## Variables

| Column | Meaning |
|---|---|
| `price` | price, $ |
| `premium` | premium brand (1 = yes) |
| `shelf_m` | shelf space, m |
| `urban` | lives in a city (1 = yes) |
| `age_band` | age band, 1–6 |
| `app_user` | uses the mobile app (1 = yes) |
| `credit_score` | credit score |
| `labelled` | carried the fair-trade label (1 = yes) |
| `sales_prev` | weekly units sold before |
| `complaints` | complaints after baseline |
| `sales` | weekly units sold |

## Question

What is the average effect of the fair-trade label on weekly product-weeks sold among the product-weeks who actually received it?

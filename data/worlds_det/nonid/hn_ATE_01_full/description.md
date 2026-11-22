Sales records from a grocery chain that added fair-trade labels to some products in some stores. The data contain 1,500 rows.

`price`, `premium`, `shelf_m`, `urban`, `email_opens`, `past_purchases`, `credit_score`, `age_band`, `tenure_months` and `app_user` were recorded at baseline, before `labelled`. `labelled` was chosen by the product-weeks and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the product's popularity, which was not recorded. `sales_prev` is the same outcome as `sales`, measured once earlier; it was measured before `labelled` began. `complaints` comes from the follow-up survey.

The effect differs between the kinds of product-weeks that take `labelled` and those that do not, so the effect on the treated does not extend to the rest. The product's popularity, which was not recorded, matters more for `sales` than it did for `sales_prev`, and product-weeks where the product's popularity is higher take `labelled` more often: treated product-weeks were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `price` | price, $ |
| `premium` | premium brand (1 = yes) |
| `shelf_m` | shelf space, m |
| `urban` | lives in a city (1 = yes) |
| `email_opens` | share of emails opened before baseline, % |
| `past_purchases` | purchases in the prior year |
| `credit_score` | credit score |
| `age_band` | age band, 1–6 |
| `tenure_months` | months as a customer |
| `app_user` | uses the mobile app (1 = yes) |
| `labelled` | carried the fair-trade label (1 = yes) |
| `sales_prev` | weekly units sold before |
| `complaints` | complaints after baseline |
| `sales` | weekly units sold |

## Question

What is the average effect of the fair-trade label on weekly product-weeks sold across all product-weeks?

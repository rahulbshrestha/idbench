Sales records from a grocery chain that added fair-trade labels to some products in some stores. The data contain 6,000 rows.

`price`, `premium`, `shelf_m`, `email_opens`, `app_user`, `tenure_months`, `past_purchases`, `urban`, `credit_score` and `age_band` were recorded at baseline, before `labelled`. `labelled` was chosen by the product-weeks and the staff working with them; the choice took account of `price`, `premium`, `email_opens`, `app_user`, `tenure_months` and `past_purchases`. The choice also depended on the product's popularity, which was not recorded. `complaints` was recorded at the follow-up, at the same time as `sales`.



## Variables

| Column | Meaning |
|---|---|
| `price` | price, $ |
| `premium` | premium brand (1 = yes) |
| `shelf_m` | shelf space, m |
| `email_opens` | share of emails opened before baseline, % |
| `app_user` | uses the mobile app (1 = yes) |
| `tenure_months` | months as a customer |
| `past_purchases` | purchases in the prior year |
| `urban` | lives in a city (1 = yes) |
| `credit_score` | credit score |
| `age_band` | age band, 1–6 |
| `labelled` | carried the fair-trade label (1 = yes) |
| `complaints` | complaints after baseline |
| `sales` | weekly units sold |

## Question

What is the average effect of the fair-trade label on weekly product-weeks sold among premium-brand products?

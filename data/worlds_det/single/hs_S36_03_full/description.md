Sales records from a grocery chain that added fair-trade labels to some products in some stores. The data contain 1,500 rows.

`price`, `premium`, `shelf_m`, `credit_score` and `email_opens` were recorded at baseline, before `labelled`. `labelled` was introduced only in some areas (`test_store` = 1) and, within those areas, only for eligible product-weeks (`eligible` = 1). `sales_prev` is the same outcome as `sales`, measured once earlier; it was measured before `labelled` began. `complaints` comes from the follow-up survey.

Adopting areas (`test_store`) and eligible product-weeks (`eligible`) each had their own change over time, unrelated to `labelled`.

## Variables

| Column | Meaning |
|---|---|
| `price` | price, $ |
| `premium` | premium brand (1 = yes) |
| `shelf_m` | shelf space, m |
| `credit_score` | credit score |
| `email_opens` | share of emails opened before baseline, % |
| `labelled` | carried the fair-trade label (1 = yes) |
| `sales_prev` | weekly units sold before |
| `complaints` | complaints after baseline |
| `sales` | weekly units sold |
| `test_store` | store in the test group (1 = yes) |
| `eligible` | product eligible for the label (1 = yes) |

## Question

What is the average effect of the fair-trade label on weekly product-weeks sold among the product-weeks who actually received it?

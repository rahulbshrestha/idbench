Tax-credit recipients at tax-preparation offices, some of whom were taught how the credit schedule works. The data contain 6,000 rows.

`age`, `female`, `kids`, `credit_score`, `urban`, `past_purchases` and `tenure_months` were recorded at baseline, before `understood`. `info_session` records whether the recipient got the information session. It was determined by chance. `understood` was available only to recipients that received `info_session`; those recipients chose whether to take it up, taking account of `age`, `female`, `credit_score` and `urban`. The choice also depended on the recipient's work attachment, which was not recorded. `knowledge` also depended on the recipient's financial literacy, which was not recorded and which also shapes `earnings`. `earn_prev` is the same outcome as `earnings`, measured once earlier; it was measured before `understood` began. `planner_use` and `knowledge` were measured after `understood` began and before `earnings`. `complaints` was recorded at the follow-up, at the same time as `earnings`. Apart from its effect on `understood`, `info_session` has no effect on `earnings`. No recipient is less likely to take `understood` because of `info_session`.

`understood` changes `earnings` through routes other than `knowledge`, including through `planner_use`. The recipient's work attachment, which was not recorded, matters more for `earnings` than it did for `earn_prev`, and recipients where the recipient's work attachment is higher take `understood` more often: treated recipients were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `kids` | number of children |
| `credit_score` | credit score |
| `urban` | lives in a city (1 = yes) |
| `past_purchases` | purchases in the prior year |
| `tenure_months` | months as a customer |
| `info_session` | got the information session (1 = yes) |
| `understood` | passed the schedule quiz (1 = yes) |
| `planner_use` | used the earnings planner, times |
| `knowledge` | knowledge score |
| `earn_prev` | earnings the year before |
| `complaints` | complaints after baseline |
| `earnings` | annual earnings, $1000s |

## Question

What is the average effect of understanding the credit schedule on annual earnings among the recipients who actually received it?

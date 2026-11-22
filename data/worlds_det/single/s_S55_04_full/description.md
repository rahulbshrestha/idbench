Tax-credit recipients at tax-preparation offices, some of whom were taught how the credit schedule works. The data contain 6,000 rows.

`age`, `female`, `kids`, `app_user`, `past_purchases`, `age_band`, `credit_score` and `tenure_months` were recorded at baseline, before `understood`. `info_session` records whether the recipient got the information session. It was determined by chance. `followup` records whether the recipient received a separate reminder aimed at `knowledge`, assigned by a separate lottery. `understood` was chosen by the recipients and the staff working with them; the choice took account of `age`, `female`, `app_user`, `past_purchases`, `age_band` and `info_session`. The choice also depended on the recipient's work attachment, which was not recorded. `knowledge` also depended on the recipient's financial literacy, which was not recorded and which also shapes `earnings`. `earn_prev` is the same outcome as `earnings`, measured once earlier; it was measured before `understood` began. `planner_use` and `knowledge` were measured after `understood` began and before `earnings`. `complaints` was recorded at the follow-up, at the same time as `earnings`. Apart from its effect on `understood`, `info_session` has no effect on `earnings`. No recipient is less likely to take `understood` because of `info_session`. `understood` has the same effect on `earnings` for every recipient. Apart from its effect on `knowledge`, `followup` has no effect on `earnings`.

`planner_use` is changed by `understood` and then affects both `knowledge` and `earnings`: a mediator-outcome confounder that treatment itself moves. The recipient's financial literacy, which was not recorded, drives how `knowledge` responds and matters for `earnings` but not equally for `earn_prev`: outcome trends differ across mediator groups.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `kids` | number of children |
| `app_user` | uses the mobile app (1 = yes) |
| `past_purchases` | purchases in the prior year |
| `age_band` | age band, 1–6 |
| `credit_score` | credit score |
| `tenure_months` | months as a customer |
| `info_session` | got the information session (1 = yes) |
| `followup` | got a follow-up letter (1 = yes) |
| `understood` | passed the schedule quiz (1 = yes) |
| `planner_use` | used the earnings planner, times |
| `knowledge` | knowledge score |
| `earn_prev` | earnings the year before |
| `complaints` | complaints after baseline |
| `earnings` | annual earnings, $1000s |

## Question

What is the average effect of understanding the credit schedule on annual earnings that does not run through knowledge score, that is, with knowledge score kept at the value it would take without the treatment?

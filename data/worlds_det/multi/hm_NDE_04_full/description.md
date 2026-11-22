Tax-credit recipients at tax-preparation offices, some of whom were taught how the credit schedule works. The data contain 1,500 rows.

`age`, `female`, `kids`, `tenure_months`, `email_opens`, `app_user`, `credit_score`, `age_band`, `past_purchases` and `urban` were recorded at baseline, before `understood`. `info_session` records whether the recipient got the information session. It was determined by chance. `followup` records whether the recipient received a separate reminder aimed at `knowledge`, assigned by a separate lottery. `understood` was chosen by the recipients and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `earn_prev` is the same outcome as `earnings`, measured once earlier; recipients learned their `understood` status before it was measured. `planner_use` and `knowledge` were measured after `understood` began and before `earnings`. `complaints` comes from the follow-up survey. Apart from its effect on `understood`, `info_session` has no effect on `earnings`. No recipient is less likely to take `understood` because of `info_session`. `understood` has the same effect on `earnings` for every recipient. Without `understood`, the change from `earn_prev` to `earnings` would on average have been the same for recipients that took `understood` as for comparable recipients that did not. Nothing unrecorded affects both `knowledge` and `earnings`. Apart from its effect on `knowledge`, `followup` has no effect on `earnings`.

`earn_prev` was measured after `understood` was known, and treated recipients had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `kids` | number of children |
| `tenure_months` | months as a customer |
| `email_opens` | share of emails opened before baseline, % |
| `app_user` | uses the mobile app (1 = yes) |
| `credit_score` | credit score |
| `age_band` | age band, 1–6 |
| `past_purchases` | purchases in the prior year |
| `urban` | lives in a city (1 = yes) |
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

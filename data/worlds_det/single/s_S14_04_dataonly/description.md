Tax-credit recipients at tax-preparation offices, some of whom were taught how the credit schedule works. The data contain 6,000 rows.

`age`, `female`, `kids`, `age_band`, `app_user` and `credit_score` were recorded at baseline, before `understood`. `info_session` records whether the recipient got the information session. It was determined by chance. `understood` was chosen by the recipients and the staff working with them; the choice took account of `age`, `female`, `age_band`, `app_user` and `info_session`. Nothing else entered the choice. `earn_prev` is the same outcome as `earnings`, measured once earlier; it was measured before `understood` began. `planner_use` and `knowledge` were measured after `understood` began and before `earnings`. `complaints` was recorded at the follow-up, at the same time as `earnings`. Apart from its effect on `understood`, `info_session` has no effect on `earnings`. No recipient is less likely to take `understood` because of `info_session`. `understood` has the same effect on `earnings` for every recipient. Without `understood`, the change from `earn_prev` to `earnings` would on average have been the same for recipients that took `understood` as for comparable recipients that did not. `understood` affects `earnings` only through `knowledge`. Nothing unrecorded affects both `knowledge` and `earnings`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `kids` | number of children |
| `age_band` | age band, 1–6 |
| `app_user` | uses the mobile app (1 = yes) |
| `credit_score` | credit score |
| `info_session` | got the information session (1 = yes) |
| `understood` | passed the schedule quiz (1 = yes) |
| `planner_use` | used the earnings planner, times |
| `knowledge` | knowledge score |
| `earn_prev` | earnings the year before |
| `complaints` | complaints after baseline |
| `earnings` | annual earnings, $1000s |

## Question

What is the average effect of understanding the credit schedule on annual earnings across all recipients?

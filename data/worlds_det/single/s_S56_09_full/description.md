Tax-credit recipients at tax-preparation offices, some of whom were taught how the credit schedule works. The data contain 6,000 rows.

`age`, `female`, `kids`, `tenure_months` and `email_opens` were recorded at baseline, before `understood`. `info_session` records whether the recipient got the information session. It was determined by chance. `followup` records whether the recipient received a separate reminder aimed at `knowledge`, assigned by a separate lottery. `understood` was assigned by a computer-generated lottery. `knowledge` also depended on the recipient's financial literacy, which was not recorded and which also shapes `earnings`. `earn_prev` is the same outcome as `earnings`, measured once earlier; it was measured before `understood` began. `planner_use` and `knowledge` were measured after `understood` began and before `earnings`. `complaints` was recorded at the follow-up, at the same time as `earnings`. Apart from its effect on `understood`, `info_session` has no effect on `earnings`. Without `understood`, the change from `earn_prev` to `earnings` would on average have been the same for recipients that took `understood` as for comparable recipients that did not. Apart from its effect on `knowledge`, `followup` has no effect on `earnings`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `kids` | number of children |
| `tenure_months` | months as a customer |
| `email_opens` | share of emails opened before baseline, % |
| `info_session` | got the information session (1 = yes) |
| `followup` | got a follow-up letter (1 = yes) |
| `understood` | passed the schedule quiz (1 = yes) |
| `planner_use` | used the earnings planner, times |
| `knowledge` | knowledge score |
| `earn_prev` | earnings the year before |
| `complaints` | complaints after baseline |
| `earnings` | annual earnings, $1000s |

## Question

What is the average effect on annual earnings of changing knowledge score from its value without the treatment (understanding the credit schedule) to its value with it, for recipients who receive the treatment?

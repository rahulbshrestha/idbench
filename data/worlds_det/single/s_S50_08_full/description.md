Tax-credit recipients at tax-preparation offices, some of whom were taught how the credit schedule works. The data contain 6,000 rows.

`age`, `female`, `kids`, `urban`, `tenure_months`, `email_opens`, `credit_score`, `past_purchases`, `age_band` and `app_user` were recorded at baseline, before `understood`. `info_session` records whether the recipient got the information session. It was determined by chance. `followup` records whether the recipient received a separate reminder aimed at `knowledge`, assigned by a separate lottery. `understood` was chosen by the recipients and the staff working with them; the choice took account of `age`, `female`, `urban`, `tenure_months`, `email_opens`, `credit_score` and `info_session`. Nothing else entered the choice. `planner_use` and `knowledge` were measured after `understood` began and before `earnings`. `complaints` was recorded at the follow-up, at the same time as `earnings`. No recipient is less likely to take `understood` because of `info_session`. Nothing unrecorded affects both `knowledge` and `earnings`. Apart from its effect on `knowledge`, `followup` has no effect on `earnings`.

`info_session` changes `earnings` directly, whether or not the recipient takes `understood`. Treatment was not randomized: `understood` was chosen by the people involved; it depends on `age`, `female`, `urban`, `tenure_months`, `email_opens`, `credit_score` and `info_session`. `knowledge` was not assigned at random; it follows from `understood`, `age`, `planner_use` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `kids` | number of children |
| `urban` | lives in a city (1 = yes) |
| `tenure_months` | months as a customer |
| `email_opens` | share of emails opened before baseline, % |
| `credit_score` | credit score |
| `past_purchases` | purchases in the prior year |
| `age_band` | age band, 1–6 |
| `app_user` | uses the mobile app (1 = yes) |
| `info_session` | got the information session (1 = yes) |
| `followup` | got a follow-up letter (1 = yes) |
| `understood` | passed the schedule quiz (1 = yes) |
| `planner_use` | used the earnings planner, times |
| `knowledge` | knowledge score |
| `complaints` | complaints after baseline |
| `earnings` | annual earnings, $1000s |

## Question

If knowledge score were held at 10.3 for everyone, what would be the average effect of understanding the credit schedule on annual earnings?

A door-to-door canvassing experiment about transgender rights with follow-up opinion surveys. The data contain 6,000 rows.

`age`, `woman`, `religiosity`, `foreign_born_share` and `news_trust` were recorded at baseline, before `conversation`. `assigned` records whether the voter's household was assigned the canvassing script. It was determined by chance. `mailer` records whether the voter received a separate reminder aimed at `perspective`, assigned by a separate lottery. `conversation` was chosen by the voters and the staff working with them; the choice took account of `age`, `woman` and `foreign_born_share`. The choice also depended on the voter's openness, which was not recorded. `perspective` also depended on the voter's prior contact with transgender people, which was not recorded and which also shapes `therm`. `therm_base` is the same outcome as `therm`, measured once earlier; it was measured before `conversation` began. `recall` and `perspective` were measured after `conversation` began and before `therm`. `followup_mood` was recorded at the follow-up, at the same time as `therm`. Apart from its effect on `conversation`, `assigned` has no effect on `therm`. No voter is less likely to take `conversation` because of `assigned`. Apart from its effect on `perspective`, `mailer` has no effect on `therm`.

`recall` is changed by `conversation` and then affects both `perspective` and `therm`: a mediator-outcome confounder that treatment itself moves. The voter's prior contact with transgender people, which was not recorded, drives how `perspective` responds and matters for `therm` but not equally for `therm_base`: outcome trends differ across mediator groups.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `woman` | woman (1 = yes) |
| `religiosity` | religiosity score |
| `foreign_born_share` | foreign-born share of the area, % |
| `news_trust` | trust in news media, 1–5 |
| `assigned` | assigned the canvassing script (1 = yes) |
| `mailer` | received a follow-up mailer (1 = yes) |
| `conversation` | had the full conversation (1 = yes) |
| `recall` | recalled the conversation, 1–5 |
| `perspective` | perspective-taking score |
| `therm_base` | feeling thermometer at baseline |
| `followup_mood` | mood at follow-up, 1–5 |
| `therm` | feeling thermometer at 3 months |

## Question

What is the average effect of having the full canvassing conversation on feeling thermometer at 3 months that does not run through perspective-taking score, that is, with perspective-taking score kept at the value it would take without the treatment?

A door-to-door canvassing experiment about transgender rights with follow-up opinion surveys. The data contain 6,000 rows.

`age`, `woman`, `religiosity`, `religious`, `ideology`, `income_band` and `contact_score` were recorded at baseline, before `conversation`. `assigned` records whether the voter's household was assigned the canvassing script. It was determined by chance. `mailer` records whether the voter received a separate reminder aimed at `perspective`, assigned by a separate lottery. `conversation` was chosen by the voters and the staff working with them; the choice took account of `age`, `woman`, `religious`, `ideology` and `assigned`. Nothing else entered the choice. `therm_base` is the same outcome as `therm`, measured once earlier; voters learned their `conversation` status before it was measured. `recall` and `perspective` were measured after `conversation` began and before `therm`. `followup_mood` was recorded at the follow-up, at the same time as `therm`. Apart from its effect on `conversation`, `assigned` has no effect on `therm`. No voter is less likely to take `conversation` because of `assigned`. `conversation` has the same effect on `therm` for every voter. Without `conversation`, the change from `therm_base` to `therm` would on average have been the same for voters that took `conversation` as for comparable voters that did not. Nothing unrecorded affects both `perspective` and `therm`. Apart from its effect on `perspective`, `mailer` has no effect on `therm`.

`therm_base` was measured after `conversation` was known, and treated voters had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `woman` | woman (1 = yes) |
| `religiosity` | religiosity score |
| `religious` | religious (1 = yes) |
| `ideology` | self-placed ideology, 1–7 |
| `income_band` | household income band, 1–10 |
| `contact_score` | contact with outgroups, 1–5 |
| `assigned` | assigned the canvassing script (1 = yes) |
| `mailer` | received a follow-up mailer (1 = yes) |
| `conversation` | had the full conversation (1 = yes) |
| `recall` | recalled the conversation, 1–5 |
| `perspective` | perspective-taking score |
| `therm_base` | feeling thermometer at baseline |
| `followup_mood` | mood at follow-up, 1–5 |
| `therm` | feeling thermometer at 3 months |

## Question

What is the average effect on feeling thermometer at 3 months of changing perspective-taking score from its value without the treatment (having the full canvassing conversation) to its value with it, for voters who receive the treatment?

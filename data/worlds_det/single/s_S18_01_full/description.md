A door-to-door canvassing experiment about transgender rights with follow-up opinion surveys. The data contain 6,000 rows.

`age`, `woman`, `religiosity`, `rural`, `contact_score` and `ideology` were recorded at baseline, before `conversation`. `assigned` records whether the voter's household was assigned the canvassing script. It was determined by chance. `conversation` was chosen by the voters and the staff working with them; the choice took account of `age`, `woman`, `rural`, `contact_score` and `assigned`. The choice also depended on the voter's openness, which was not recorded. `perspective` also depended on the voter's prior contact with transgender people, which was not recorded and which also shapes `therm`. `therm_base` is the same outcome as `therm`, measured once earlier; voters learned their `conversation` status before it was measured. `recall` and `perspective` were measured after `conversation` began and before `therm`. `followup_mood` was recorded at the follow-up, at the same time as `therm`. Apart from its effect on `conversation`, `assigned` has no effect on `therm`. No voter is less likely to take `conversation` because of `assigned`. `conversation` has the same effect on `therm` for every voter. Without `conversation`, the change from `therm_base` to `therm` would on average have been the same for voters that took `conversation` as for comparable voters that did not.

`conversation` changes `therm` through routes other than `perspective`, including through `recall`. `therm_base` was measured after `conversation` was known, and treated voters had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `woman` | woman (1 = yes) |
| `religiosity` | religiosity score |
| `rural` | lives in a rural area (1 = yes) |
| `contact_score` | contact with outgroups, 1–5 |
| `ideology` | self-placed ideology, 1–7 |
| `assigned` | assigned the canvassing script (1 = yes) |
| `conversation` | had the full conversation (1 = yes) |
| `recall` | recalled the conversation, 1–5 |
| `perspective` | perspective-taking score |
| `therm_base` | feeling thermometer at baseline |
| `followup_mood` | mood at follow-up, 1–5 |
| `therm` | feeling thermometer at 3 months |

## Question

What is the average effect of having the full canvassing conversation on feeling thermometer at 3 months across all voters?

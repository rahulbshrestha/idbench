A door-to-door canvassing experiment about transgender rights with follow-up opinion surveys. The data contain 1,500 rows.

`age`, `woman`, `religiosity`, `foreign_born_share` and `contact_score` were recorded at baseline, before `conversation`. `assigned` records whether the voter's household was assigned the canvassing script. It was determined by chance. `mailer` records whether the voter received a separate reminder aimed at `perspective`, assigned by a separate lottery. `conversation` was chosen by the voters and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the voter's openness, which was not recorded. `perspective` also depended on the voter's prior contact with transgender people, which was not recorded and which also shapes `therm`. `recall` and `perspective` were measured after `conversation` began and before `therm`. `followup_mood` comes from the follow-up survey. Apart from its effect on `conversation`, `assigned` has no effect on `therm`. No voter is less likely to take `conversation` because of `assigned`. `conversation` has the same effect on `therm` for every voter. Apart from its effect on `perspective`, `mailer` has no effect on `therm`.

`perspective` was not assigned at random; it follows from `conversation`, `age`, `recall` and unrecorded factors. Treatment was not randomized: `conversation` was chosen by the people involved; it depends on `age`, `woman`, `foreign_born_share` and `assigned`, and on the voter's openness.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `woman` | woman (1 = yes) |
| `religiosity` | religiosity score |
| `foreign_born_share` | foreign-born share of the area, % |
| `contact_score` | contact with outgroups, 1–5 |
| `assigned` | assigned the canvassing script (1 = yes) |
| `mailer` | received a follow-up mailer (1 = yes) |
| `conversation` | had the full conversation (1 = yes) |
| `recall` | recalled the conversation, 1–5 |
| `perspective` | perspective-taking score |
| `followup_mood` | mood at follow-up, 1–5 |
| `therm` | feeling thermometer at 3 months |

## Question

If perspective-taking score were held at 5.4 for everyone, what would be the average effect of having the full canvassing conversation on feeling thermometer at 3 months?

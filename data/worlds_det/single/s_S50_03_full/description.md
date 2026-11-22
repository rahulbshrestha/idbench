A door-to-door canvassing experiment about transgender rights with follow-up opinion surveys. The data contain 6,000 rows.

`age`, `woman`, `religiosity`, `contact_score` and `income_band` were recorded at baseline, before `conversation`. `assigned` records whether the voter's household was assigned the canvassing script. It was determined by chance. `mailer` records whether the voter received a separate reminder aimed at `perspective`, assigned by a separate lottery. `conversation` was chosen by the voters and the staff working with them; the choice took account of `age`, `woman` and `contact_score`. Nothing else entered the choice. `recall` and `perspective` were measured after `conversation` began and before `therm`. `followup_mood` was recorded at the follow-up, at the same time as `therm`. Apart from its effect on `conversation`, `assigned` has no effect on `therm`. No voter is less likely to take `conversation` because of `assigned`. Nothing unrecorded affects both `perspective` and `therm`. Apart from its effect on `perspective`, `mailer` has no effect on `therm`.

`perspective` was not assigned at random; it follows from `conversation`, `age`, `recall` and unrecorded factors. Treatment was not randomized: `conversation` was chosen by the people involved; it depends on `age`, `woman` and `contact_score`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `woman` | woman (1 = yes) |
| `religiosity` | religiosity score |
| `contact_score` | contact with outgroups, 1–5 |
| `income_band` | household income band, 1–10 |
| `assigned` | assigned the canvassing script (1 = yes) |
| `mailer` | received a follow-up mailer (1 = yes) |
| `conversation` | had the full conversation (1 = yes) |
| `recall` | recalled the conversation, 1–5 |
| `perspective` | perspective-taking score |
| `followup_mood` | mood at follow-up, 1–5 |
| `therm` | feeling thermometer at 3 months |

## Question

If perspective-taking score were held at 5.9 for everyone, what would be the average effect of having the full canvassing conversation on feeling thermometer at 3 months?

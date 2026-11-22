Non-formal schools in which teacher attendance was monitored with cameras and pay could depend on attendance. The data contain 8,000 rows.

`pupils` and `road` were recorded at enrolment. Treatment had two stages: `camera` at the start, then `attend_rate` was measured, then `pay_link`. At each stage the treatment was assigned by lottery with probability one half.

`attend_rate` is changed by `camera` and also drives `pay_link`. A single adjustment set must either adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 confounded); and the rule itself depends on `attend_rate`.

## Variables

| Column | Meaning |
|---|---|
| `pupils` | pupils enrolled, tens |
| `road` | on a paved road (1 = yes) |
| `camera` | attendance monitored by camera (1 = yes) |
| `attend_rate` | teacher attendance after 6 months, % |
| `pay_link` | pay linked to attendance (1 = yes) |
| `test` | pupil test score after 2 years |

## Question

What would be the average pupil test score after 2 years if every school had "attendance monitored by camera" and then had "pay linked to attendance" only when teacher attendance after 6 months was below 73.6, compared with no school ever having either?

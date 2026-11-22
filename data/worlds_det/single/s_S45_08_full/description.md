Rural primary schools in a two-year programme of teacher performance pay. The data contain 8,000 rows.

`enrol` and `remote` were recorded at enrolment. Treatment had two stages: `bonus_y1` at the start, then `score_y1` was measured, then `bonus_y2`. Both stages were decided by the schools and the staff working with them, based on `enrol`, `remote` and, at stage 2, on `score_y1`.

Neither stage was randomized: `bonus_y1` depends on `enrol`, and `bonus_y2` was given more often when `score_y1` was low. A single adjustment set must either adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 confounded); and the rule itself depends on `score_y1`. `score_y1` is changed by `bonus_y1` and also drives `bonus_y2`. No strategy was assigned at random; both stages were chosen by the people involved.

## Variables

| Column | Meaning |
|---|---|
| `enrol` | enrolment index |
| `remote` | remote school (1 = yes) |
| `bonus_y1` | teachers offered bonuses in year 1 (1 = yes) |
| `score_y1` | test score after year 1 |
| `bonus_y2` | teachers offered bonuses in year 2 (1 = yes) |
| `score_y2` | test score after year 2 |

## Question

What would be the average test score after year 2 if every school had "teachers offered bonuses in year 1" and then had "teachers offered bonuses in year 2" only when test score after year 1 was below 52.4, compared with no school ever having either?

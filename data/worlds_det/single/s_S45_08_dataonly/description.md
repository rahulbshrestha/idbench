Rural primary schools in a two-year programme of teacher performance pay. The data contain 8,000 rows.

`enrol` and `remote` were recorded at enrolment. Treatment had two stages: `bonus_y1` at the start, then `score_y1` was measured, then `bonus_y2`. Both stages were decided by the schools and the staff working with them, based on `enrol`, `remote` and, at stage 2, on `score_y1`.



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

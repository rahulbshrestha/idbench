Census microdata on men born across several decades, with schooling and weekly earnings. The data contain 6,000 rows.

`birth_year`, `black`, `state_income`, `siblings`, `commute_min`, `attendance_prev` and `books_home` were recorded at baseline, before `extra_year`. `born_q1` records whether the man was born in the first quarter of the year. It was determined by chance. `extra_year` was available only to men that received `born_q1`; those men chose whether to take it up, taking account of `birth_year`, `black`, `siblings` and `commute_min`. The choice also depended on the man's ability, which was not recorded. `homework_hrs` was recorded at the follow-up, at the same time as `log_wage`. Apart from its effect on `extra_year`, `born_q1` has no effect on `log_wage`. No man is less likely to take `extra_year` because of `born_q1`.



## Variables

| Column | Meaning |
|---|---|
| `birth_year` | year of birth, offset |
| `black` | black (1 = yes) |
| `state_income` | state income index |
| `siblings` | number of siblings |
| `commute_min` | commute to school, minutes |
| `attendance_prev` | attendance rate the year before, % |
| `books_home` | books at home, tens |
| `born_q1` | born in the first quarter of the year (1 = yes) |
| `extra_year` | completed an extra year of school (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `log_wage` | weekly log wage, ×100 |

## Question

What is the average effect of completing an extra year of school on weekly log wage among the men who actually received it?

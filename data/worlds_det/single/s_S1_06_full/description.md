Census microdata on men born across several decades, with schooling and weekly earnings. The data contain 6,000 rows.

`birth_year`, `black`, `state_income`, `attendance_prev`, `urban`, `parent_income`, `siblings`, `commute_min`, `special_ed` and `books_home` were recorded at baseline, before `extra_year`. `extra_year` was assigned by a computer-generated lottery. `homework_hrs` was recorded at the follow-up, at the same time as `log_wage`.



## Variables

| Column | Meaning |
|---|---|
| `birth_year` | year of birth, offset |
| `black` | black (1 = yes) |
| `state_income` | state income index |
| `attendance_prev` | attendance rate the year before, % |
| `urban` | lives in an urban area (1 = yes) |
| `parent_income` | parents' income, $1000s |
| `siblings` | number of siblings |
| `commute_min` | commute to school, minutes |
| `special_ed` | special-education status (1 = yes) |
| `books_home` | books at home, tens |
| `extra_year` | completed an extra year of school (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `log_wage` | weekly log wage, ×100 |

## Question

What is the average effect of completing an extra year of school on weekly log wage among black men?

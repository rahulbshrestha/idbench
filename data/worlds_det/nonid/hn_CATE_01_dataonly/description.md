Census microdata on men born across several decades, with schooling and weekly earnings. The data contain 1,500 rows.

`birth_year`, `black`, `state_income`, `parent_income`, `attendance_prev`, `books_home`, `siblings`, `commute_min`, `urban` and `special_ed` were recorded at baseline, before `extra_year`. `extra_year` was chosen by the men and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the man's ability, which was not recorded. `homework_hrs` comes from the follow-up survey.



## Variables

| Column | Meaning |
|---|---|
| `birth_year` | year of birth, offset |
| `black` | black (1 = yes) |
| `state_income` | state income index |
| `parent_income` | parents' income, $1000s |
| `attendance_prev` | attendance rate the year before, % |
| `books_home` | books at home, tens |
| `siblings` | number of siblings |
| `commute_min` | commute to school, minutes |
| `urban` | lives in an urban area (1 = yes) |
| `special_ed` | special-education status (1 = yes) |
| `extra_year` | completed an extra year of school (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `log_wage` | weekly log wage, ×100 |

## Question

What is the average effect of completing an extra year of school on weekly log wage among black men?

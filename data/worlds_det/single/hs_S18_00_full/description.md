Census microdata on men born across several decades, with schooling and weekly earnings. The data contain 1,500 rows.

`birth_year`, `black`, `state_income`, `books_home`, `attendance_prev`, `commute_min`, `urban`, `special_ed` and `parent_income` were recorded at baseline, before `extra_year`. `born_q1` records whether the man was born in the first quarter of the year. `extra_year` was chosen by the men and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the man's ability, which was not recorded. `homework_hrs` comes from the follow-up survey. Apart from its effect on `extra_year`, `born_q1` has no effect on `log_wage`. No man is less likely to take `extra_year` because of `born_q1`. `extra_year` has the same effect on `log_wage` for every man.



## Variables

| Column | Meaning |
|---|---|
| `birth_year` | year of birth, offset |
| `black` | black (1 = yes) |
| `state_income` | state income index |
| `books_home` | books at home, tens |
| `attendance_prev` | attendance rate the year before, % |
| `commute_min` | commute to school, minutes |
| `urban` | lives in an urban area (1 = yes) |
| `special_ed` | special-education status (1 = yes) |
| `parent_income` | parents' income, $1000s |
| `born_q1` | born in the first quarter of the year (1 = yes) |
| `extra_year` | completed an extra year of school (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `log_wage` | weekly log wage, ×100 |

## Question

What is the average effect of completing an extra year of school on weekly log wage across all men?

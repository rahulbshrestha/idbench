Census microdata on men born across several decades, with schooling and weekly earnings. The data contain 6,000 rows.

`birth_year`, `black`, `state_income`, `urban`, `special_ed`, `parent_income`, `commute_min`, `books_home` and `attendance_prev` were recorded at baseline, before `extra_year`. `born_q1` records whether the man was born in the first quarter of the year. It was determined by chance. `extra_year` was chosen by the men and the staff working with them; the choice took account of `birth_year`, `black`, `urban`, `special_ed`, `parent_income` and `born_q1`. The choice also depended on the man's ability, which was not recorded. `homework_hrs` was recorded at the follow-up, at the same time as `log_wage`. No man is less likely to take `extra_year` because of `born_q1`.

`born_q1` changes `log_wage` directly, whether or not the man takes `extra_year`.

## Variables

| Column | Meaning |
|---|---|
| `birth_year` | year of birth, offset |
| `black` | black (1 = yes) |
| `state_income` | state income index |
| `urban` | lives in an urban area (1 = yes) |
| `special_ed` | special-education status (1 = yes) |
| `parent_income` | parents' income, $1000s |
| `commute_min` | commute to school, minutes |
| `books_home` | books at home, tens |
| `attendance_prev` | attendance rate the year before, % |
| `born_q1` | born in the first quarter of the year (1 = yes) |
| `extra_year` | completed an extra year of school (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `log_wage` | weekly log wage, ×100 |

## Question

What is the average effect of completing an extra year of school on weekly log wage among the men who would receive the treatment (completing an extra year of school) if they are born in the first quarter of the year, and would not receive it otherwise?

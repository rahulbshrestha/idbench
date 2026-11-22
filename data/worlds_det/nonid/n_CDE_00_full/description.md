Admission lotteries at oversubscribed urban charter schools, linked to state test and college records. The data contain 6,000 rows.

`age`, `girl`, `attend_base`, `attendance_prev`, `urban`, `special_ed` and `books_home` were recorded at baseline, before `attended`. `attended` was chosen by the students and the staff working with them; the choice took account of `age`, `girl`, `attendance_prev` and `urban`. The choice also depended on the student's ability, which was not recorded. `math_g8` also depended on the family's support, which was not recorded and which also shapes `college_credits`. `days_absent` and `math_g8` were measured after `attended` began and before `college_credits`. `homework_hrs` was recorded at the follow-up, at the same time as `college_credits`.

Treatment was not randomized: `attended` was chosen by the people involved; it depends on `age`, `girl`, `attendance_prev` and `urban`, and on the student's ability. `math_g8` was not assigned at random; it follows from `attended`, `age`, `days_absent` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `age` | age at application |
| `girl` | girl (1 = yes) |
| `attend_base` | baseline attendance rate, % |
| `attendance_prev` | attendance rate the year before, % |
| `urban` | lives in an urban area (1 = yes) |
| `special_ed` | special-education status (1 = yes) |
| `books_home` | books at home, tens |
| `attended` | attended the charter school (1 = yes) |
| `days_absent` | days absent in grade 7 |
| `math_g8` | grade-8 math score |
| `homework_hrs` | weekly homework hours at follow-up |
| `college_credits` | college credits by age 20 |

## Question

If grade-8 math score were held at 60.0 for everyone, what would be the average effect of attending the charter school on college credits by age 20?

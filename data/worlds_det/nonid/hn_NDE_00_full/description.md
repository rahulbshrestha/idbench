Admission lotteries at oversubscribed urban charter schools, linked to state test and college records. The data contain 1,500 rows.

`age`, `girl`, `attend_base`, `books_home`, `parent_income`, `siblings`, `attendance_prev`, `special_ed`, `commute_min` and `urban` were recorded at baseline, before `attended`. `attended` was chosen by the students and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the student's ability, which was not recorded. `math_g8` also depended on the family's support, which was not recorded and which also shapes `college_credits`. `days_absent` and `math_g8` were measured after `attended` began and before `college_credits`. `homework_hrs` comes from the follow-up survey.

`days_absent` is changed by `attended` and then affects both `math_g8` and `college_credits`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `age` | age at application |
| `girl` | girl (1 = yes) |
| `attend_base` | baseline attendance rate, % |
| `books_home` | books at home, tens |
| `parent_income` | parents' income, $1000s |
| `siblings` | number of siblings |
| `attendance_prev` | attendance rate the year before, % |
| `special_ed` | special-education status (1 = yes) |
| `commute_min` | commute to school, minutes |
| `urban` | lives in an urban area (1 = yes) |
| `attended` | attended the charter school (1 = yes) |
| `days_absent` | days absent in grade 7 |
| `math_g8` | grade-8 math score |
| `homework_hrs` | weekly homework hours at follow-up |
| `college_credits` | college credits by age 20 |

## Question

What is the average effect of attending the charter school on college credits by age 20 that does not run through grade-8 math score, that is, with grade-8 math score kept at the value it would take without the treatment?

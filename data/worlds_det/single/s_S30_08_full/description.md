National test records for primary-school classes in a country that caps class size by rule. The data contain 6,000 rows.

`pct_disadv`, `religious`, `town_k`, `attendance_prev`, `commute_min`, `books_home` and `parent_income` were recorded at baseline, before `split`. `enrolment` is grade enrolment; the class-size cap sits at an enrolment of 40.0. `split` was chosen by the classes and the staff working with them; the choice took account of `pct_disadv`, `religious`, `attendance_prev`, `commute_min` and whether `enrolment` is at or above the cutoff 40.0. The choice also depended on the school's teaching quality, which was not recorded. `homework_hrs` was recorded at the follow-up, at the same time as `math`. Nothing else changes for classes at the cutoff of `enrolment`.



## Variables

| Column | Meaning |
|---|---|
| `pct_disadv` | share of disadvantaged pupils, % |
| `religious` | religious school (1 = yes) |
| `town_k` | town population, thousands |
| `attendance_prev` | attendance rate the year before, % |
| `commute_min` | commute to school, minutes |
| `books_home` | books at home, tens |
| `parent_income` | parents' income, $1000s |
| `enrolment` | grade enrolment |
| `split` | class split under the rule (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `math` | average math score |

## Question

What is the average effect of splitting the class under the class-size rule on average math score among the classes at the threshold value 40.0 of the grade enrolment who would receive the treatment (splitting the class under the class-size rule) if they were above the threshold, and would not receive it otherwise?

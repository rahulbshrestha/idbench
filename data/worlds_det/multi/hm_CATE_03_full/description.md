National test records for primary-school classes in a country that caps class size by rule. The data contain 1,500 rows.

`pct_disadv`, `religious`, `town_k`, `attendance_prev`, `parent_income`, `commute_min`, `siblings`, `urban`, `books_home` and `special_ed` were recorded at baseline, before `split`. `enrolment` is grade enrolment; the class-size cap sits at an enrolment of 40.0. `split` was given to every class with `enrolment` at or above 40.0 and to no class below it. `homework_hrs` comes from the follow-up survey. Nothing else changes for classes at the cutoff of `enrolment`.



## Variables

| Column | Meaning |
|---|---|
| `pct_disadv` | share of disadvantaged pupils, % |
| `religious` | religious school (1 = yes) |
| `town_k` | town population, thousands |
| `attendance_prev` | attendance rate the year before, % |
| `parent_income` | parents' income, $1000s |
| `commute_min` | commute to school, minutes |
| `siblings` | number of siblings |
| `urban` | lives in an urban area (1 = yes) |
| `books_home` | books at home, tens |
| `special_ed` | special-education status (1 = yes) |
| `enrolment` | grade enrolment |
| `split` | class split under the rule (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `math` | average math score |

## Question

What is the average effect of splitting the class under the class-size rule on average math score for classes whose value of the grade enrolment lies within 2.8 of the threshold 40.0?

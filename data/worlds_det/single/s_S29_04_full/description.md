National test records for primary-school classes in a country that caps class size by rule. The data contain 6,000 rows.

`pct_disadv`, `religious`, `town_k`, `urban`, `commute_min`, `siblings`, `special_ed`, `books_home`, `parent_income` and `attendance_prev` were recorded at baseline, before `split`. `enrolment` is grade enrolment; the class-size cap sits at an enrolment of 40.0. `split` was given to every class with `enrolment` at or above 40.0 and to no class below it. `homework_hrs` was recorded at the follow-up, at the same time as `math`. Nothing else changes for classes at the cutoff of `enrolment`.



## Variables

| Column | Meaning |
|---|---|
| `pct_disadv` | share of disadvantaged pupils, % |
| `religious` | religious school (1 = yes) |
| `town_k` | town population, thousands |
| `urban` | lives in an urban area (1 = yes) |
| `commute_min` | commute to school, minutes |
| `siblings` | number of siblings |
| `special_ed` | special-education status (1 = yes) |
| `books_home` | books at home, tens |
| `parent_income` | parents' income, $1000s |
| `attendance_prev` | attendance rate the year before, % |
| `enrolment` | grade enrolment |
| `split` | class split under the rule (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `math` | average math score |

## Question

What is the average effect of splitting the class under the class-size rule on average math score for all classes exactly at the threshold value 40.0 of the grade enrolment (every such class, whatever its treatment would have been)?

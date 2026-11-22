National test records for primary-school classes in a country that caps class size by rule. The data contain 6,000 rows.

`pct_disadv`, `religious`, `town_k`, `parent_income`, `urban`, `special_ed`, `attendance_prev`, `books_home` and `commute_min` were recorded at baseline, before `split`. `enrolment` is grade enrolment; the class-size cap sits at an enrolment of 40.0. `split` was given to every class with `enrolment` at or above 40.0 and to no class below it. `math_prev` is the same outcome as `math`, measured once earlier; classes learned their `split` status before it was measured. `homework_hrs` was recorded at the follow-up, at the same time as `math`. `split` has the same effect on `math` for every class. Nothing else changes for classes at the cutoff of `enrolment`. Without `split`, the change from `math_prev` to `math` would on average have been the same for classes that took `split` as for comparable classes that did not.

`math_prev` was measured after `split` was known, and treated classes had already responded.

## Variables

| Column | Meaning |
|---|---|
| `pct_disadv` | share of disadvantaged pupils, % |
| `religious` | religious school (1 = yes) |
| `town_k` | town population, thousands |
| `parent_income` | parents' income, $1000s |
| `urban` | lives in an urban area (1 = yes) |
| `special_ed` | special-education status (1 = yes) |
| `attendance_prev` | attendance rate the year before, % |
| `books_home` | books at home, tens |
| `commute_min` | commute to school, minutes |
| `enrolment` | grade enrolment |
| `split` | class split under the rule (1 = yes) |
| `math_prev` | average math score the year before |
| `homework_hrs` | weekly homework hours at follow-up |
| `math` | average math score |

## Question

What is the average effect of splitting the class under the class-size rule on average math score among the classes who actually received it?

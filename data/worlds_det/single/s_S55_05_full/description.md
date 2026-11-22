First-year students at a university that offered advising, peer support and grade incentives to a random subset. The data contain 6,000 rows.

`hs_avg`, `female`, `age`, `siblings`, `books_home`, `attendance_prev` and `special_ed` were recorded at baseline, before `used_services`. `offered` records whether the student was offered the services. It was determined by chance. `study_nudge` records whether the student received a separate reminder aimed at `credits`, assigned by a separate lottery. `used_services` was chosen by the students and the staff working with them; the choice took account of `hs_avg`, `female`, `siblings`, `books_home` and `offered`. The choice also depended on the student's ability, which was not recorded. `credits` also depended on the student's study habits, which was not recorded and which also shapes `gpa2`. `advisor_meetings` and `credits` were measured after `used_services` began and before `gpa2`. `homework_hrs` was recorded at the follow-up, at the same time as `gpa2`. Apart from its effect on `used_services`, `offered` has no effect on `gpa2`. No student is less likely to take `used_services` because of `offered`. `used_services` has the same effect on `gpa2` for every student. Apart from its effect on `credits`, `study_nudge` has no effect on `gpa2`.

`advisor_meetings` is changed by `used_services` and then affects both `credits` and `gpa2`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `hs_avg` | high-school grade average |
| `female` | female (1 = yes) |
| `age` | age |
| `siblings` | number of siblings |
| `books_home` | books at home, tens |
| `attendance_prev` | attendance rate the year before, % |
| `special_ed` | special-education status (1 = yes) |
| `offered` | offered services and incentives (1 = yes) |
| `study_nudge` | got weekly email nudges about study time (1 = yes) |
| `used_services` | used the advising services (1 = yes) |
| `advisor_meetings` | advisor meetings |
| `credits` | credits earned in the first year |
| `homework_hrs` | weekly homework hours at follow-up |
| `gpa2` | second-year grade-point average |

## Question

What is the average effect on second-year grade-point average of changing credits earned in the first year from its value without the treatment (using the advising services) to its value with it, for students who receive the treatment?

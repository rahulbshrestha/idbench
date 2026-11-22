First-year students at a university that offered advising, peer support and grade incentives to a random subset. The data contain 6,000 rows.

`hs_avg`, `female`, `age`, `attendance_prev`, `special_ed`, `urban`, `commute_min`, `parent_income` and `books_home` were recorded at baseline, before `used_services`. `offered` records whether the student was offered the services. It was determined by chance. `study_nudge` records whether the student received a separate reminder aimed at `credits`, assigned by a separate lottery. `used_services` was assigned by a computer-generated lottery. `credits` was set by the study team at random for each student, independently of `used_services`. `advisor_meetings` and `credits` were measured after `used_services` began and before `gpa2`. `homework_hrs` was recorded at the follow-up, at the same time as `gpa2`. Apart from its effect on `used_services`, `offered` has no effect on `gpa2`. Apart from its effect on `credits`, `study_nudge` has no effect on `gpa2`.



## Variables

| Column | Meaning |
|---|---|
| `hs_avg` | high-school grade average |
| `female` | female (1 = yes) |
| `age` | age |
| `attendance_prev` | attendance rate the year before, % |
| `special_ed` | special-education status (1 = yes) |
| `urban` | lives in an urban area (1 = yes) |
| `commute_min` | commute to school, minutes |
| `parent_income` | parents' income, $1000s |
| `books_home` | books at home, tens |
| `offered` | offered services and incentives (1 = yes) |
| `study_nudge` | got weekly email nudges about study time (1 = yes) |
| `used_services` | used the advising services (1 = yes) |
| `advisor_meetings` | advisor meetings |
| `credits` | credits earned in the first year |
| `homework_hrs` | weekly homework hours at follow-up |
| `gpa2` | second-year grade-point average |

## Question

If credits earned in the first year were held at 10.0 for everyone, what would be the average effect of using the advising services on second-year grade-point average?

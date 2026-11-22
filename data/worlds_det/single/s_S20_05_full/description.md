First-year students at a university that offered advising, peer support and grade incentives to a random subset. The data contain 6,000 rows.

`hs_avg`, `female`, `age`, `parent_income`, `commute_min` and `attendance_prev` were recorded at baseline, before `used_services`. `offered` records whether the student was offered the services. It was determined by chance. `used_services` was available only to students that received `offered`; those students chose whether to take it up, taking account of `hs_avg`, `female`, `parent_income` and `commute_min`. The choice also depended on the student's ability, which was not recorded. `credits` also depended on the student's study habits, which was not recorded and which also shapes `gpa2`. `advisor_meetings` and `credits` were measured after `used_services` began and before `gpa2`. `homework_hrs` was recorded at the follow-up, at the same time as `gpa2`. Apart from its effect on `used_services`, `offered` has no effect on `gpa2`. No student is less likely to take `used_services` because of `offered`.

`used_services` changes `gpa2` through routes other than `credits`, including through `advisor_meetings`.

## Variables

| Column | Meaning |
|---|---|
| `hs_avg` | high-school grade average |
| `female` | female (1 = yes) |
| `age` | age |
| `parent_income` | parents' income, $1000s |
| `commute_min` | commute to school, minutes |
| `attendance_prev` | attendance rate the year before, % |
| `offered` | offered services and incentives (1 = yes) |
| `used_services` | used the advising services (1 = yes) |
| `advisor_meetings` | advisor meetings |
| `credits` | credits earned in the first year |
| `homework_hrs` | weekly homework hours at follow-up |
| `gpa2` | second-year grade-point average |

## Question

What is the average effect of using the advising services on second-year grade-point average among the students who actually received it?

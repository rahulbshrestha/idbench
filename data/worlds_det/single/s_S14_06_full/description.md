First-year students at a university that offered advising, peer support and grade incentives to a random subset. The data contain 6,000 rows.

`hs_avg`, `female`, `age`, `special_ed`, `attendance_prev`, `siblings`, `books_home`, `parent_income`, `commute_min` and `urban` were recorded at baseline, before `used_services`. `offered` records whether the student was offered the services. It was determined by chance. `used_services` was chosen by the students and the staff working with them; the choice took account of `hs_avg`, `female`, `special_ed`, `attendance_prev`, `siblings`, `books_home` and `offered`. The choice also depended on the student's ability, which was not recorded. `advisor_meetings` and `credits` were measured after `used_services` began and before `gpa2`. `homework_hrs` was recorded at the follow-up, at the same time as `gpa2`. No student is less likely to take `used_services` because of `offered`. `used_services` has the same effect on `gpa2` for every student. `used_services` affects `gpa2` only through `credits`. Nothing unrecorded affects both `credits` and `gpa2`.

`offered` changes `gpa2` directly, whether or not the student takes `used_services`.

## Variables

| Column | Meaning |
|---|---|
| `hs_avg` | high-school grade average |
| `female` | female (1 = yes) |
| `age` | age |
| `special_ed` | special-education status (1 = yes) |
| `attendance_prev` | attendance rate the year before, % |
| `siblings` | number of siblings |
| `books_home` | books at home, tens |
| `parent_income` | parents' income, $1000s |
| `commute_min` | commute to school, minutes |
| `urban` | lives in an urban area (1 = yes) |
| `offered` | offered services and incentives (1 = yes) |
| `used_services` | used the advising services (1 = yes) |
| `advisor_meetings` | advisor meetings |
| `credits` | credits earned in the first year |
| `homework_hrs` | weekly homework hours at follow-up |
| `gpa2` | second-year grade-point average |

## Question

What is the average effect of using the advising services on second-year grade-point average across all students?

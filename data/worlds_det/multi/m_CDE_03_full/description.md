First-year students at a university that offered advising, peer support and grade incentives to a random subset. The data contain 6,000 rows.

`hs_avg`, `female`, `age`, `books_home` and `parent_income` were recorded at baseline, before `used_services`. `offered` records whether the student was offered the services. It was determined by chance. `study_nudge` records whether the student received a separate reminder aimed at `credits`, assigned by a separate lottery. `used_services` was chosen by the students and the staff working with them; the choice took account of `hs_avg`, `female`, `books_home` and `offered`. Nothing else entered the choice. `advisor_meetings` and `credits` were measured after `used_services` began and before `gpa2`. `homework_hrs` was recorded at the follow-up, at the same time as `gpa2`. Apart from its effect on `used_services`, `offered` has no effect on `gpa2`. No student is less likely to take `used_services` because of `offered`. `used_services` has the same effect on `gpa2` for every student. Nothing unrecorded affects both `credits` and `gpa2`. Apart from its effect on `credits`, `study_nudge` has no effect on `gpa2`.

Treatment was not randomized: `used_services` was chosen by the people involved; it depends on `hs_avg`, `female`, `books_home` and `offered`. `credits` was not assigned at random; it follows from `used_services`, `hs_avg`, `advisor_meetings` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `hs_avg` | high-school grade average |
| `female` | female (1 = yes) |
| `age` | age |
| `books_home` | books at home, tens |
| `parent_income` | parents' income, $1000s |
| `offered` | offered services and incentives (1 = yes) |
| `study_nudge` | got weekly email nudges about study time (1 = yes) |
| `used_services` | used the advising services (1 = yes) |
| `advisor_meetings` | advisor meetings |
| `credits` | credits earned in the first year |
| `homework_hrs` | weekly homework hours at follow-up |
| `gpa2` | second-year grade-point average |

## Question

If credits earned in the first year were held at 13.7 for everyone, what would be the average effect of using the advising services on second-year grade-point average?

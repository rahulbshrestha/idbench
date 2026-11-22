First-year students at a university that offered advising, peer support and grade incentives to a random subset. The data contain 1,500 rows.

`hs_avg`, `female`, `age`, `parent_income` and `commute_min` were recorded at baseline, before `used_services`. `offered` records whether the student was offered the services. It was determined by chance. `study_nudge` records whether the student received a separate reminder aimed at `credits`, assigned by a separate lottery. `used_services` was chosen by the students and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `advisor_meetings` and `credits` were measured after `used_services` began and before `gpa2`. `homework_hrs` comes from the follow-up survey. No student is less likely to take `used_services` because of `offered`. Nothing unrecorded affects both `credits` and `gpa2`. Apart from its effect on `credits`, `study_nudge` has no effect on `gpa2`.

`credits` was not assigned at random; it follows from `used_services`, `hs_avg`, `advisor_meetings` and unrecorded factors. `offered` changes `gpa2` directly, whether or not the student takes `used_services`. Treatment was not randomized: `used_services` was chosen by the people involved; it depends on `hs_avg`, `female`, `parent_income` and `offered`.

## Variables

| Column | Meaning |
|---|---|
| `hs_avg` | high-school grade average |
| `female` | female (1 = yes) |
| `age` | age |
| `parent_income` | parents' income, $1000s |
| `commute_min` | commute to school, minutes |
| `offered` | offered services and incentives (1 = yes) |
| `study_nudge` | got weekly email nudges about study time (1 = yes) |
| `used_services` | used the advising services (1 = yes) |
| `advisor_meetings` | advisor meetings |
| `credits` | credits earned in the first year |
| `homework_hrs` | weekly homework hours at follow-up |
| `gpa2` | second-year grade-point average |

## Question

If credits earned in the first year were held at 10.5 for everyone, what would be the average effect of using the advising services on second-year grade-point average?

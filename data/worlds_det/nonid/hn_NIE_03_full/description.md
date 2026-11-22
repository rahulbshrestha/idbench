A city summer-jobs programme that admitted applicants by lottery, followed with arrest records. The data contain 1,500 rows.

`age`, `male`, `gpa`, `gang_area`, `prior_arrests`, `household_income`, `neighbourhood_crime`, `age_first_arrest`, `employed_before` and `school_years` were recorded at baseline, before `worked`. `worked` was chosen by the youths and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the youth's exposure to risk, which was not recorded. `work_hours` also depended on the youth's peer network, which was not recorded and which also shapes `violent_arrests`. `school_days` and `work_hours` were measured after `worked` began and before `violent_arrests`. `police_contacts` comes from the follow-up survey.

`school_days` is changed by `worked` and then affects both `work_hours` and `violent_arrests`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `gpa` | grade-point average |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `prior_arrests` | prior arrests |
| `household_income` | household income, $1000s |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `age_first_arrest` | age at first arrest |
| `employed_before` | employed in the year before (1 = yes) |
| `school_years` | years of schooling |
| `worked` | worked in the programme (1 = yes) |
| `school_days` | school days attended next year |
| `work_hours` | hours worked in the following year |
| `police_contacts` | police contacts after baseline |
| `violent_arrests` | violent-crime arrests per 100 |

## Question

What is the average effect on violent-crime arrests per 100 of changing hours worked in the following year from its value without the treatment (working in the summer-jobs programme) to its value with it, for youths who receive the treatment?

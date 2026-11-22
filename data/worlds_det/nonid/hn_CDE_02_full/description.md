A city summer-jobs programme that admitted applicants by lottery, followed with arrest records. The data contain 1,500 rows.

`age`, `male`, `gpa`, `household_income`, `employed_before`, `gang_area`, `neighbourhood_crime`, `prior_arrests`, `school_years` and `age_first_arrest` were recorded at baseline, before `worked`. `worked` was chosen by the youths and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the youth's exposure to risk, which was not recorded. `work_hours` also depended on the youth's peer network, which was not recorded and which also shapes `violent_arrests`. `school_days` and `work_hours` were measured after `worked` began and before `violent_arrests`. `police_contacts` comes from the follow-up survey.

Treatment was not randomized: `worked` was chosen by the people involved; it depends on `age`, `male`, `household_income`, `employed_before`, `gang_area` and `neighbourhood_crime`, and on the youth's exposure to risk. `work_hours` was not assigned at random; it follows from `worked`, `age`, `school_days` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `gpa` | grade-point average |
| `household_income` | household income, $1000s |
| `employed_before` | employed in the year before (1 = yes) |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `prior_arrests` | prior arrests |
| `school_years` | years of schooling |
| `age_first_arrest` | age at first arrest |
| `worked` | worked in the programme (1 = yes) |
| `school_days` | school days attended next year |
| `work_hours` | hours worked in the following year |
| `police_contacts` | police contacts after baseline |
| `violent_arrests` | violent-crime arrests per 100 |

## Question

If hours worked in the following year were held at 377.0 for everyone, what would be the average effect of working in the summer-jobs programme on violent-crime arrests per 100?

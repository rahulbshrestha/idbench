A city summer-jobs programme that admitted applicants by lottery, followed with arrest records. The data contain 6,000 rows.

`age`, `male`, `gpa`, `prior_arrests`, `gang_area`, `household_income`, `school_years`, `age_first_arrest`, `neighbourhood_crime` and `employed_before` were recorded at baseline, before `worked`. `worked` was chosen by the youths and the staff working with them; the choice took account of `age`, `male`, `prior_arrests`, `gang_area`, `household_income` and `school_years`. Nothing else entered the choice. `school_days` and `work_hours` were measured after `worked` began and before `violent_arrests`. `police_contacts` was recorded at the follow-up, at the same time as `violent_arrests`. Nothing unrecorded affects both `work_hours` and `violent_arrests`.

`work_hours` was not assigned at random; it follows from `worked`, `age`, `school_days` and unrecorded factors. Treatment was not randomized: `worked` was chosen by the people involved; it depends on `age`, `male`, `prior_arrests`, `gang_area`, `household_income` and `school_years`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `gpa` | grade-point average |
| `prior_arrests` | prior arrests |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `household_income` | household income, $1000s |
| `school_years` | years of schooling |
| `age_first_arrest` | age at first arrest |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `employed_before` | employed in the year before (1 = yes) |
| `worked` | worked in the programme (1 = yes) |
| `school_days` | school days attended next year |
| `work_hours` | hours worked in the following year |
| `police_contacts` | police contacts after baseline |
| `violent_arrests` | violent-crime arrests per 100 |

## Question

If hours worked in the following year were held at 433.0 for everyone, what would be the average effect of working in the summer-jobs programme on violent-crime arrests per 100?

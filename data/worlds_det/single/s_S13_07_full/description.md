A city summer-jobs programme that admitted applicants by lottery, followed with arrest records. The data contain 6,000 rows.

`age`, `male`, `gpa`, `school_years`, `neighbourhood_crime`, `household_income`, `age_first_arrest`, `gang_area`, `employed_before` and `prior_arrests` were recorded at baseline, before `worked`. `lottery` records whether the youth won a programme slot. It was determined by chance. The data combine two groups (`in_lottery`): a trial (`in_lottery` = 1) in which `worked` was assigned by lottery and `work_hours` was recorded but follow-up ended before `violent_arrests`; and an earlier cohort (`in_lottery` = 0), before `worked` existed, in which both `work_hours` and `violent_arrests` were recorded. `school_days` and `work_hours` were measured after `worked` began and before `violent_arrests`. `police_contacts` was recorded at the follow-up, at the same time as `violent_arrests`. Apart from its effect on `worked`, `lottery` has no effect on `violent_arrests`. No youth is less likely to take `worked` because of `lottery`. `worked` has the same effect on `violent_arrests` for every youth. `worked` affects `violent_arrests` only through `work_hours`. Nothing unrecorded affects both `work_hours` and `violent_arrests`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `gpa` | grade-point average |
| `school_years` | years of schooling |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `household_income` | household income, $1000s |
| `age_first_arrest` | age at first arrest |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `employed_before` | employed in the year before (1 = yes) |
| `prior_arrests` | prior arrests |
| `lottery` | won a programme slot (1 = yes) |
| `worked` | worked in the programme (1 = yes) |
| `school_days` | school days attended next year |
| `work_hours` | hours worked in the following year |
| `police_contacts` | police contacts after baseline |
| `violent_arrests` | violent-crime arrests per 100 |
| `in_lottery` | in the lottery cohort (1) or the earlier cohort (0) |

## Question

What is the average effect of working in the summer-jobs programme on violent-crime arrests per 100 among the trial youths who actually received it?

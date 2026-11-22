A city summer-jobs programme that admitted applicants by lottery, followed with arrest records. The data contain 6,000 rows.

`age`, `male`, `gpa`, `age_first_arrest`, `employed_before`, `household_income`, `prior_arrests` and `neighbourhood_crime` were recorded at baseline, before `worked`. `lottery` records whether the youth won a programme slot. It was determined by chance. `worked` was assigned by a computer-generated lottery. `work_hours` also depended on the youth's peer network, which was not recorded and which also shapes `violent_arrests`. `school_days` and `work_hours` were measured after `worked` began and before `violent_arrests`. `police_contacts` was recorded at the follow-up, at the same time as `violent_arrests`. Apart from its effect on `worked`, `lottery` has no effect on `violent_arrests`.

`worked` changes `violent_arrests` through routes other than `work_hours`, including through `school_days`. The effect differs across youths (it varies with `male` and the youth's exposure to risk), so the complier effect is not the population effect.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `gpa` | grade-point average |
| `age_first_arrest` | age at first arrest |
| `employed_before` | employed in the year before (1 = yes) |
| `household_income` | household income, $1000s |
| `prior_arrests` | prior arrests |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `lottery` | won a programme slot (1 = yes) |
| `worked` | worked in the programme (1 = yes) |
| `school_days` | school days attended next year |
| `work_hours` | hours worked in the following year |
| `police_contacts` | police contacts after baseline |
| `violent_arrests` | violent-crime arrests per 100 |

## Question

What is the average effect of working in the summer-jobs programme on violent-crime arrests per 100 across all youths?

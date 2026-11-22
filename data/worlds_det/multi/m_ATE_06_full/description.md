A city summer-jobs programme that admitted applicants by lottery, followed with arrest records. The data contain 6,000 rows.

`age`, `male`, `gpa`, `gang_area` and `school_years` were recorded at baseline, before `worked`. `lottery` records whether the youth won a programme slot. It was determined by chance. `worked` was chosen by the youths and the staff working with them; the choice took account of `age`, `male`, `gang_area` and `lottery`. Nothing else entered the choice. `school_days` and `work_hours` were measured after `worked` began and before `violent_arrests`. `police_contacts` was recorded at the follow-up, at the same time as `violent_arrests`. No youth is less likely to take `worked` because of `lottery`. `worked` has the same effect on `violent_arrests` for every youth. `worked` affects `violent_arrests` only through `work_hours`. Nothing unrecorded affects both `work_hours` and `violent_arrests`.

`lottery` changes `violent_arrests` directly, whether or not the youth takes `worked`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `gpa` | grade-point average |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `school_years` | years of schooling |
| `lottery` | won a programme slot (1 = yes) |
| `worked` | worked in the programme (1 = yes) |
| `school_days` | school days attended next year |
| `work_hours` | hours worked in the following year |
| `police_contacts` | police contacts after baseline |
| `violent_arrests` | violent-crime arrests per 100 |

## Question

What is the average effect of working in the summer-jobs programme on violent-crime arrests per 100 across all youths?

Primary schools that split first-grade pupils into two sections by baseline test score. The data contain 6,000 rows.

`age`, `girl`, `parent_school`, `attendance_prev`, `parent_income`, `books_home`, `siblings`, `commute_min`, `special_ed` and `urban` were recorded at baseline, before `upper`. `base_pct` is the pupil's baseline percentile within the school; the section boundary sits at 50.0. `upper` was chosen by the pupils and the staff working with them; the choice took account of `age`, `girl`, `attendance_prev`, `parent_income`, `books_home`, `siblings` and whether `base_pct` is at or above the cutoff 50.0. The choice also depended on the pupil's ability, which was not recorded. `homework_hrs` was recorded at the follow-up, at the same time as `endline`. Nothing else changes for pupils at the cutoff of `base_pct`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `girl` | girl (1 = yes) |
| `parent_school` | parents' years of schooling |
| `attendance_prev` | attendance rate the year before, % |
| `parent_income` | parents' income, $1000s |
| `books_home` | books at home, tens |
| `siblings` | number of siblings |
| `commute_min` | commute to school, minutes |
| `special_ed` | special-education status (1 = yes) |
| `urban` | lives in an urban area (1 = yes) |
| `base_pct` | baseline score, percentile within school |
| `upper` | placed in the upper section (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `endline` | endline test score |

## Question

What is the average effect of placement in the upper section on endline test score among the pupils at the threshold value 50.0 of the baseline score who would receive the treatment (placement in the upper section) if they were above the threshold, and would not receive it otherwise?

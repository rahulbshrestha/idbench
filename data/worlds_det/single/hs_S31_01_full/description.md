Primary schools that split first-grade pupils into two sections by baseline test score. The data contain 1,500 rows.

`age`, `girl`, `parent_school`, `books_home`, `urban`, `parent_income`, `special_ed`, `commute_min`, `siblings` and `attendance_prev` were recorded at baseline, before `upper`. `read_base` and `math_base` are two separate, imperfect measurements of the pupil's ability, which itself is not recorded. `base_pct` is the pupil's baseline percentile within the school; the section boundary sits at 50.0. `upper` was given to every pupil with `base_pct` at or above 50.0 and to no pupil below it. `homework_hrs` comes from the follow-up survey. Nothing else changes for pupils at the cutoff of `base_pct`.

`read_base`, the proxy meant to stand in for treatment selection, changes `endline` directly.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `girl` | girl (1 = yes) |
| `parent_school` | parents' years of schooling |
| `books_home` | books at home, tens |
| `urban` | lives in an urban area (1 = yes) |
| `parent_income` | parents' income, $1000s |
| `special_ed` | special-education status (1 = yes) |
| `commute_min` | commute to school, minutes |
| `siblings` | number of siblings |
| `attendance_prev` | attendance rate the year before, % |
| `read_base` | baseline reading test |
| `math_base` | baseline math test |
| `base_pct` | baseline score, percentile within school |
| `upper` | placed in the upper section (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `endline` | endline test score |

## Question

What is the average effect of placement in the upper section on endline test score for pupils whose value of the baseline score lies within 5.6 of the threshold 50.0?

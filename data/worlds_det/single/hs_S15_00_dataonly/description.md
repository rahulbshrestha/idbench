Primary schools that split first-grade pupils into two sections by baseline test score. The data contain 1,500 rows.

`age`, `girl`, `parent_school`, `commute_min` and `attendance_prev` were recorded at baseline, before `upper`. `read_base` and `math_base` are two separate, imperfect measurements of the pupil's ability, which itself is not recorded. `base_pct` is the pupil's baseline percentile within the school; the section boundary sits at 50.0. `upper` was chosen by the pupils and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the pupil's ability, which was not recorded. `homework_hrs` comes from the follow-up survey. `upper` has the same effect on `endline` for every pupil. Nothing else changes for pupils at the cutoff of `base_pct`. `read_base` and `math_base` have no effect on `endline` themselves.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `girl` | girl (1 = yes) |
| `parent_school` | parents' years of schooling |
| `commute_min` | commute to school, minutes |
| `attendance_prev` | attendance rate the year before, % |
| `read_base` | baseline reading test |
| `math_base` | baseline math test |
| `base_pct` | baseline score, percentile within school |
| `upper` | placed in the upper section (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `endline` | endline test score |

## Question

What is the average effect of placement in the upper section on endline test score across all pupils?

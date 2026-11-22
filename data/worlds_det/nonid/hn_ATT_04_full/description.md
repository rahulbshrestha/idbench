Primary schools that split first-grade pupils into two sections by baseline test score. The data contain 1,500 rows.

`age`, `girl`, `parent_school`, `parent_income`, `attendance_prev`, `commute_min`, `books_home`, `urban`, `siblings` and `special_ed` were recorded at baseline, before `upper`. `read_base` and `math_base` are two separate, imperfect measurements of the pupil's ability, which itself is not recorded. `base_pct` is the pupil's baseline percentile within the school; the section boundary sits at 50.0. `upper` was chosen by the pupils and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the pupil's ability, which was not recorded. `homework_hrs` comes from the follow-up survey. Nothing else changes for pupils at the cutoff of `base_pct`.

The effect differs across pupils (it varies with `girl` and the pupil's ability), so the effect at the cutoff does not extend to pupils away from it. `read_base`, the proxy meant to stand in for treatment selection, changes `endline` directly.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `girl` | girl (1 = yes) |
| `parent_school` | parents' years of schooling |
| `parent_income` | parents' income, $1000s |
| `attendance_prev` | attendance rate the year before, % |
| `commute_min` | commute to school, minutes |
| `books_home` | books at home, tens |
| `urban` | lives in an urban area (1 = yes) |
| `siblings` | number of siblings |
| `special_ed` | special-education status (1 = yes) |
| `read_base` | baseline reading test |
| `math_base` | baseline math test |
| `base_pct` | baseline score, percentile within school |
| `upper` | placed in the upper section (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `endline` | endline test score |

## Question

What is the average effect of placement in the upper section on endline test score among the pupils who actually received it?

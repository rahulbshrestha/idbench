Census microdata on married mothers with at least two children. The data contain 6,000 rows.

`age_first`, `black`, `school_years`, `commute_min`, `books_home`, `parent_income`, `siblings`, `attendance_prev`, `urban` and `special_ed` were recorded at baseline, before `third_child`. `same_sex` records whether the mother's first two children are of the same sex. It was determined by chance. `third_child` was chosen by the mothers and the staff working with them; the choice took account of `age_first`, `black`, `commute_min`, `books_home`, `parent_income`, `siblings` and `same_sex`. Nothing else entered the choice. `homework_hrs` was recorded at the follow-up, at the same time as `weeks_worked`. Apart from its effect on `third_child`, `same_sex` has no effect on `weeks_worked`. No mother is less likely to take `third_child` because of `same_sex`. `third_child` has the same effect on `weeks_worked` for every mother.



## Variables

| Column | Meaning |
|---|---|
| `age_first` | age at first birth |
| `black` | black (1 = yes) |
| `school_years` | years of schooling |
| `commute_min` | commute to school, minutes |
| `books_home` | books at home, tens |
| `parent_income` | parents' income, $1000s |
| `siblings` | number of siblings |
| `attendance_prev` | attendance rate the year before, % |
| `urban` | lives in an urban area (1 = yes) |
| `special_ed` | special-education status (1 = yes) |
| `same_sex` | first two children are the same sex (1 = yes) |
| `third_child` | had a third child (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `weeks_worked` | weeks worked last year |

## Question

What is the average effect of having a third child on weeks worked last year across all mothers?

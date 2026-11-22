Census microdata on married mothers with at least two children. The data contain 6,000 rows.

`age_first`, `black`, `school_years`, `siblings`, `commute_min`, `special_ed`, `books_home`, `urban`, `parent_income` and `attendance_prev` were recorded at baseline, before `third_child`. `same_sex` records whether the mother's first two children are of the same sex. It was determined by chance. `third_child` was chosen by the mothers and the staff working with them; the choice took account of `age_first`, `black`, `siblings`, `commute_min`, `special_ed`, `books_home` and `same_sex`. The choice also depended on the mother's career orientation, which was not recorded. `homework_hrs` was recorded at the follow-up, at the same time as `weeks_worked`. Apart from its effect on `third_child`, `same_sex` has no effect on `weeks_worked`. No mother is less likely to take `third_child` because of `same_sex`.



## Variables

| Column | Meaning |
|---|---|
| `age_first` | age at first birth |
| `black` | black (1 = yes) |
| `school_years` | years of schooling |
| `siblings` | number of siblings |
| `commute_min` | commute to school, minutes |
| `special_ed` | special-education status (1 = yes) |
| `books_home` | books at home, tens |
| `urban` | lives in an urban area (1 = yes) |
| `parent_income` | parents' income, $1000s |
| `attendance_prev` | attendance rate the year before, % |
| `same_sex` | first two children are the same sex (1 = yes) |
| `third_child` | had a third child (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `weeks_worked` | weeks worked last year |

## Question

What is the average effect of having a third child on weeks worked last year among the mothers who would receive the treatment (having a third child) if their first two children are the same sex, and would not receive it otherwise?

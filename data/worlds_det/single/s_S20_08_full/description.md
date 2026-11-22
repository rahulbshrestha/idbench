Census microdata on married mothers with at least two children. The data contain 6,000 rows.

`age_first`, `black`, `school_years`, `urban`, `special_ed`, `books_home`, `parent_income` and `commute_min` were recorded at baseline, before `third_child`. `same_sex` records whether the mother's first two children are of the same sex. It was determined by chance. `third_child` was available only to mothers that received `same_sex`; those mothers chose whether to take it up, taking account of `age_first`, `black`, `urban`, `special_ed` and `books_home`. The choice also depended on the mother's career orientation, which was not recorded. `homework_hrs` was recorded at the follow-up, at the same time as `weeks_worked`. Apart from its effect on `third_child`, `same_sex` has no effect on `weeks_worked`. No mother is less likely to take `third_child` because of `same_sex`.



## Variables

| Column | Meaning |
|---|---|
| `age_first` | age at first birth |
| `black` | black (1 = yes) |
| `school_years` | years of schooling |
| `urban` | lives in an urban area (1 = yes) |
| `special_ed` | special-education status (1 = yes) |
| `books_home` | books at home, tens |
| `parent_income` | parents' income, $1000s |
| `commute_min` | commute to school, minutes |
| `same_sex` | first two children are the same sex (1 = yes) |
| `third_child` | had a third child (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `weeks_worked` | weeks worked last year |

## Question

What is the average effect of having a third child on weeks worked last year among the mothers who actually received it?

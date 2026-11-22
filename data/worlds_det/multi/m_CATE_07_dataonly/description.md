Records of a national lottery for private-secondary-school vouchers, followed to young adulthood. The data contain 6,000 rows.

`age`, `girl`, `hh_income`, `books_home`, `attendance_prev`, `parent_income`, `siblings`, `urban`, `special_ed` and `commute_min` were recorded at baseline, before `private`. `poverty_stratum` measures how far the family's poverty score was below the voucher threshold, which sits at 0.00. `private` was given to every student with `poverty_stratum` at or above 0.00 and to no student below it. `homework_hrs` was recorded at the follow-up, at the same time as `years_school`. Nothing else changes for students at the cutoff of `poverty_stratum`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age at the lottery |
| `girl` | girl (1 = yes) |
| `hh_income` | household income index |
| `books_home` | books at home, tens |
| `attendance_prev` | attendance rate the year before, % |
| `parent_income` | parents' income, $1000s |
| `siblings` | number of siblings |
| `urban` | lives in an urban area (1 = yes) |
| `special_ed` | special-education status (1 = yes) |
| `commute_min` | commute to school, minutes |
| `poverty_stratum` | poverty score below the voucher threshold |
| `private` | attended a private school (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `years_school` | years of schooling completed by 21 |

## Question

What is the average effect of attending a private school on years of schooling completed by 21 for students whose value of the poverty score below the voucher threshold lies within 0.29 of the threshold 0.00?

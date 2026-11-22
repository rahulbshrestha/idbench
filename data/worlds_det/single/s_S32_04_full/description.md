Records of a national lottery for private-secondary-school vouchers, followed to young adulthood. The data contain 6,000 rows.

`age`, `girl`, `hh_income`, `commute_min`, `attendance_prev`, `urban`, `parent_income`, `siblings`, `books_home` and `special_ed` were recorded at baseline, before `private`. `poverty_stratum` measures how far the family's poverty score was below the voucher threshold, which sits at 0.00. `won_voucher` records whether the student won the voucher lottery. It was determined by chance. `private` was given to every student with `poverty_stratum` at or above 0.00 and to no student below it. `test_3y` also depended on the parents' involvement, which was not recorded and which also shapes `years_school`. `repeat_grades` and `test_3y` were measured after `private` began and before `years_school`. `homework_hrs` was recorded at the follow-up, at the same time as `years_school`. Apart from its effect on `private`, `won_voucher` has no effect on `years_school`. `private` has the same effect on `years_school` for every student. Nothing else changes for students at the cutoff of `poverty_stratum`.

`private` changes `years_school` through routes other than `test_3y`, including through `repeat_grades`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age at the lottery |
| `girl` | girl (1 = yes) |
| `hh_income` | household income index |
| `commute_min` | commute to school, minutes |
| `attendance_prev` | attendance rate the year before, % |
| `urban` | lives in an urban area (1 = yes) |
| `parent_income` | parents' income, $1000s |
| `siblings` | number of siblings |
| `books_home` | books at home, tens |
| `special_ed` | special-education status (1 = yes) |
| `poverty_stratum` | poverty score below the voucher threshold |
| `won_voucher` | won the voucher lottery (1 = yes) |
| `private` | attended a private school (1 = yes) |
| `repeat_grades` | grades repeated |
| `test_3y` | test score three years later |
| `homework_hrs` | weekly homework hours at follow-up |
| `years_school` | years of schooling completed by 21 |

## Question

What is the average effect of attending a private school on years of schooling completed by 21 across all students?

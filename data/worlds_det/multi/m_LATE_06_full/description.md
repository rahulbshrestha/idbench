Records of a national lottery for private-secondary-school vouchers, followed to young adulthood. The data contain 6,000 rows.

`age`, `girl`, `hh_income`, `books_home`, `attendance_prev`, `siblings`, `parent_income`, `special_ed`, `urban` and `commute_min` were recorded at baseline, before `private`. `poverty_stratum` measures how far the family's poverty score was below the voucher threshold, which sits at 0.00. `won_voucher` records whether the student won the voucher lottery. It was determined by chance. `private` was chosen by the students and the staff working with them; the choice took account of `age`, `girl`, `books_home`, `attendance_prev`, `siblings`, `parent_income`, `won_voucher` and whether `poverty_stratum` is at or above the cutoff 0.00. The choice also depended on the child's motivation, which was not recorded. `homework_hrs` was recorded at the follow-up, at the same time as `years_school`. Apart from its effect on `private`, `won_voucher` has no effect on `years_school`. No student is less likely to take `private` because of `won_voucher`. Nothing else changes for students at the cutoff of `poverty_stratum`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age at the lottery |
| `girl` | girl (1 = yes) |
| `hh_income` | household income index |
| `books_home` | books at home, tens |
| `attendance_prev` | attendance rate the year before, % |
| `siblings` | number of siblings |
| `parent_income` | parents' income, $1000s |
| `special_ed` | special-education status (1 = yes) |
| `urban` | lives in an urban area (1 = yes) |
| `commute_min` | commute to school, minutes |
| `poverty_stratum` | poverty score below the voucher threshold |
| `won_voucher` | won the voucher lottery (1 = yes) |
| `private` | attended a private school (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `years_school` | years of schooling completed by 21 |

## Question

What is the average effect of attending a private school on years of schooling completed by 21 among the students at the threshold value 0.00 of the poverty score below the voucher threshold who would receive the treatment (attending a private school) if they were above the threshold, and would not receive it otherwise?

Records of a national lottery for private-secondary-school vouchers, followed to young adulthood. The data contain 6,000 rows.

`age`, `girl`, `hh_income`, `special_ed`, `siblings`, `parent_income`, `books_home` and `attendance_prev` were recorded at baseline, before `private`. `poverty_stratum` measures how far the family's poverty score was below the voucher threshold, which sits at 0.00. `won_voucher` records whether the student won the voucher lottery. It was determined by chance. The data combine two groups (`in_lottery`): a trial (`in_lottery` = 1) in which `private` was assigned by lottery and `test_3y` was recorded but follow-up ended before `years_school`; and an earlier cohort (`in_lottery` = 0), before `private` existed, in which both `test_3y` and `years_school` were recorded. `repeat_grades` and `test_3y` were measured after `private` began and before `years_school`. `homework_hrs` was recorded at the follow-up, at the same time as `years_school`. Apart from its effect on `private`, `won_voucher` has no effect on `years_school`. No student is less likely to take `private` because of `won_voucher`. `private` has the same effect on `years_school` for every student. Nothing else changes for students at the cutoff of `poverty_stratum`. `private` affects `years_school` only through `test_3y`. Nothing unrecorded affects both `test_3y` and `years_school`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age at the lottery |
| `girl` | girl (1 = yes) |
| `hh_income` | household income index |
| `special_ed` | special-education status (1 = yes) |
| `siblings` | number of siblings |
| `parent_income` | parents' income, $1000s |
| `books_home` | books at home, tens |
| `attendance_prev` | attendance rate the year before, % |
| `poverty_stratum` | poverty score below the voucher threshold |
| `won_voucher` | won the voucher lottery (1 = yes) |
| `private` | attended a private school (1 = yes) |
| `repeat_grades` | grades repeated |
| `test_3y` | test score three years later |
| `homework_hrs` | weekly homework hours at follow-up |
| `years_school` | years of schooling completed by 21 |
| `in_lottery` | in the lottery cohort (1) or the earlier cohort (0) |

## Question

What is the average effect of attending a private school on years of schooling completed by 21 among the trial students who actually received it?

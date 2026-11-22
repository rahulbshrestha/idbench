Admission lotteries at oversubscribed urban charter schools, linked to state test and college records. The data contain 1,500 rows.

`age`, `girl`, `attend_base`, `attendance_prev`, `commute_min` and `parent_income` were recorded at baseline, before `attended`. `math_base` and `read_base` are two separate, imperfect measurements of the student's ability, which itself is not recorded. `offer` records whether the student was offered a seat in the admission lottery. It was determined by chance. The data combine two groups (`in_lottery`): a trial (`in_lottery` = 1) in which `attended` was assigned by lottery and `math_g8` was recorded but follow-up ended before `college_credits`; and an earlier cohort (`in_lottery` = 0), before `attended` existed, in which both `math_g8` and `college_credits` were recorded. `days_absent` and `math_g8` were measured after `attended` began and before `college_credits`. `homework_hrs` comes from the follow-up survey. Apart from its effect on `attended`, `offer` has no effect on `college_credits`. No student is less likely to take `attended` because of `offer`. `attended` has the same effect on `college_credits` for every student. `attended` affects `college_credits` only through `math_g8`. Nothing unrecorded affects both `math_g8` and `college_credits`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age at application |
| `girl` | girl (1 = yes) |
| `attend_base` | baseline attendance rate, % |
| `attendance_prev` | attendance rate the year before, % |
| `commute_min` | commute to school, minutes |
| `parent_income` | parents' income, $1000s |
| `math_base` | baseline math score |
| `read_base` | baseline reading score |
| `offer` | offered a seat in the lottery (1 = yes) |
| `attended` | attended the charter school (1 = yes) |
| `days_absent` | days absent in grade 7 |
| `math_g8` | grade-8 math score |
| `homework_hrs` | weekly homework hours at follow-up |
| `college_credits` | college credits by age 20 |
| `in_lottery` | in the lottery cohort (1) or an earlier cohort (0) |

## Question

What is the average effect of attending the charter school on college credits by age 20 across all students?

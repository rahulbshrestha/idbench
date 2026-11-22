Payroll records across states with and without large state earned-income credits. The data contain 6,000 rows.

`age`, `female`, `school_years`, `moves`, `single_parent`, `disabled`, `benefit_months` and `children` were recorded at baseline, before `credit_eligible`. `credit_eligible` was chosen by the workers and the staff working with them; the choice took account of `age`, `female`, `moves`, `single_parent` and `disabled`. The choice also depended on the worker's productivity, which was not recorded. `wage_prev` is the same outcome as `wage`, measured once earlier; it was measured before `credit_eligible` began. `wellbeing` was recorded at the follow-up, at the same time as `wage`. Without `credit_eligible`, the change from `wage_prev` to `wage` would on average have been the same for workers that took `credit_eligible` as for comparable workers that did not.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `moves` | residential moves in the past 3 years |
| `single_parent` | single parent (1 = yes) |
| `disabled` | household member with a disability (1 = yes) |
| `benefit_months` | months on benefits before baseline |
| `children` | number of children |
| `credit_eligible` | eligible for the enlarged credit (1 = yes) |
| `wage_prev` | hourly wage before |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `wage` | hourly wage, $ |

## Question

What is the average effect of eligibility for the enlarged credit on hourly wage among the workers who actually received it?

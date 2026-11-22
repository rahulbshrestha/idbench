Payroll records across states with and without large state earned-income credits. The data contain 6,000 rows.

`age`, `female`, `school_years`, `moves` and `benefit_months` were recorded at baseline, before `credit_eligible`. `credit_eligible` was introduced only in some areas (`high_credit_state` = 1) and, within those areas, only for eligible workers (`low_skill` = 1). `wage_prev` is the same outcome as `wage`, measured once earlier; it was measured before `credit_eligible` began. `wellbeing` was recorded at the follow-up, at the same time as `wage`.

Adopting areas (`high_credit_state`) and eligible workers (`low_skill`) each had their own change over time, unrelated to `credit_eligible`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `moves` | residential moves in the past 3 years |
| `benefit_months` | months on benefits before baseline |
| `credit_eligible` | eligible for the enlarged credit (1 = yes) |
| `wage_prev` | hourly wage before |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `wage` | hourly wage, $ |
| `high_credit_state` | state with a large state credit (1 = yes) |
| `low_skill` | low-skill worker (1 = yes) |

## Question

What is the average effect of eligibility for the enlarged credit on hourly wage among the workers who actually received it?

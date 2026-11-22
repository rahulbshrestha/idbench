Payroll records across states with and without large state earned-income credits. The data contain 1,500 rows.

`age`, `female`, `school_years`, `disabled`, `single_parent`, `hh_income`, `children`, `benefit_months`, `rent_burden` and `moves` were recorded at baseline, before `credit_eligible`. `credit_eligible` was assigned by a computer-generated lottery. `wage_prev` is the same outcome as `wage`, measured once earlier; workers learned their `credit_eligible` status before it was measured. `wellbeing` comes from the follow-up survey. Without `credit_eligible`, the change from `wage_prev` to `wage` would on average have been the same for workers that took `credit_eligible` as for comparable workers that did not.

The effect differs between the kinds of workers that take `credit_eligible` and those that do not, so the effect on the treated does not extend to the rest. `wage_prev` was measured after `credit_eligible` was known, and treated workers had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `disabled` | household member with a disability (1 = yes) |
| `single_parent` | single parent (1 = yes) |
| `hh_income` | household income, $1000s |
| `children` | number of children |
| `benefit_months` | months on benefits before baseline |
| `rent_burden` | rent as share of income, % |
| `moves` | residential moves in the past 3 years |
| `credit_eligible` | eligible for the enlarged credit (1 = yes) |
| `wage_prev` | hourly wage before |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `wage` | hourly wage, $ |

## Question

What is the average effect of eligibility for the enlarged credit on hourly wage across all workers?

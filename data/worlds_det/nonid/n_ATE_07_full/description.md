Payroll records across states with and without large state earned-income credits. The data contain 6,000 rows.

`age`, `female`, `school_years`, `hh_income`, `rent_burden`, `single_parent`, `disabled`, `benefit_months`, `children` and `moves` were recorded at baseline, before `credit_eligible`. `credit_eligible` was chosen by the workers and the staff working with them; the choice took account of `age`, `female`, `hh_income`, `rent_burden`, `single_parent` and `disabled`. The choice also depended on the worker's productivity, which was not recorded. `wage_prev` is the same outcome as `wage`, measured once earlier; it was measured before `credit_eligible` began. `wellbeing` was recorded at the follow-up, at the same time as `wage`.

The worker's productivity, which was not recorded, matters more for `wage` than it did for `wage_prev`, and workers where the worker's productivity is higher take `credit_eligible` more often: treated workers were on a steeper path anyway. The effect differs between the kinds of workers that take `credit_eligible` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `hh_income` | household income, $1000s |
| `rent_burden` | rent as share of income, % |
| `single_parent` | single parent (1 = yes) |
| `disabled` | household member with a disability (1 = yes) |
| `benefit_months` | months on benefits before baseline |
| `children` | number of children |
| `moves` | residential moves in the past 3 years |
| `credit_eligible` | eligible for the enlarged credit (1 = yes) |
| `wage_prev` | hourly wage before |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `wage` | hourly wage, $ |

## Question

What is the average effect of eligibility for the enlarged credit on hourly wage across all workers?

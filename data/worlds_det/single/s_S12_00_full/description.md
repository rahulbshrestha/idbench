Household surveys from a conditional cash transfer programme phased into some rural villages before others. The data contain 6,000 rows.

`hh_size`, `indigenous`, `land_ha`, `siblings`, `books_home`, `special_ed`, `attendance_prev`, `commute_min`, `parent_income` and `urban` were recorded at baseline, before `transfers`. The data combine two groups (`in_eval`): a trial (`in_eval` = 1), in which `transfers` was assigned by lottery and `school_days` was recorded, and a second population (`in_eval` = 0) for which only baseline measurements are available. The question concerns the second population. `days_prev` is the same outcome as `school_days`, measured once earlier; children learned their `transfers` status before it was measured. `homework_hrs` was recorded at the follow-up, at the same time as `school_days`. Without `transfers`, the change from `days_prev` to `school_days` would on average have been the same for children that took `transfers` as for comparable children that did not.

`days_prev` was measured after `transfers` was known, and treated children had already responded. The effect differs between the kinds of children that take `transfers` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `indigenous` | indigenous household (1 = yes) |
| `land_ha` | land, hectares |
| `siblings` | number of siblings |
| `books_home` | books at home, tens |
| `special_ed` | special-education status (1 = yes) |
| `attendance_prev` | attendance rate the year before, % |
| `commute_min` | commute to school, minutes |
| `parent_income` | parents' income, $1000s |
| `urban` | lives in an urban area (1 = yes) |
| `transfers` | received transfers (1 = yes) |
| `days_prev` | school days attended the year before |
| `homework_hrs` | weekly homework hours at follow-up |
| `school_days` | school days attended per year |
| `in_eval` | in the evaluation villages (1) or the national survey (0) |

## Question

What is the average effect of the cash transfers on school days attended per year across all children in the second population (the children who were not in the trial)?

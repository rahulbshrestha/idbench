Household surveys from a conditional cash transfer programme phased into some rural villages before others. The data contain 6,000 rows.

`hh_size`, `indigenous`, `land_ha`, `commute_min`, `urban`, `books_home`, `parent_income` and `special_ed` were recorded at baseline, before `transfers`. `transfers` was chosen by the children and the staff working with them; the choice took account of `hh_size`, `indigenous`, `commute_min`, `urban` and `books_home`. The choice also depended on the household's aspirations for the child, which was not recorded. `days_prev` is the same outcome as `school_days`, measured once earlier; it was measured before `transfers` began. `homework_hrs` was recorded at the follow-up, at the same time as `school_days`.

The household's aspirations for the child, which was not recorded, matters more for `school_days` than it did for `days_prev`, and children where the household's aspirations for the child is higher take `transfers` more often: treated children were on a steeper path anyway. The effect differs between the kinds of children that take `transfers` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `indigenous` | indigenous household (1 = yes) |
| `land_ha` | land, hectares |
| `commute_min` | commute to school, minutes |
| `urban` | lives in an urban area (1 = yes) |
| `books_home` | books at home, tens |
| `parent_income` | parents' income, $1000s |
| `special_ed` | special-education status (1 = yes) |
| `transfers` | received transfers (1 = yes) |
| `days_prev` | school days attended the year before |
| `homework_hrs` | weekly homework hours at follow-up |
| `school_days` | school days attended per year |

## Question

What is the average effect of the cash transfers on school days attended per year across all children?

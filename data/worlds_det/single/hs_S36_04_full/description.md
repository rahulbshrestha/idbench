Household surveys from a conditional cash transfer programme phased into some rural villages before others. The data contain 1,500 rows.

`hh_size`, `indigenous`, `land_ha`, `parent_income` and `siblings` were recorded at baseline, before `transfers`. `transfers` was introduced only in some areas (`early_village` = 1) and, within those areas, only for eligible children (`poor` = 1). `days_prev` is the same outcome as `school_days`, measured once earlier; it was measured before `transfers` began. `homework_hrs` comes from the follow-up survey.

Adopting areas (`early_village`) and eligible children (`poor`) each had their own change over time, unrelated to `transfers`.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `indigenous` | indigenous household (1 = yes) |
| `land_ha` | land, hectares |
| `parent_income` | parents' income, $1000s |
| `siblings` | number of siblings |
| `transfers` | received transfers (1 = yes) |
| `days_prev` | school days attended the year before |
| `homework_hrs` | weekly homework hours at follow-up |
| `school_days` | school days attended per year |
| `early_village` | village in the first phase (1 = yes) |
| `poor` | household classified as poor (1 = yes) |

## Question

What is the average effect of the cash transfers on school days attended per year among the children who actually received it?

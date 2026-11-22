Labour-force survey records of mothers across provinces that extended job-protected leave at different times. The data contain 6,000 rows.

`age`, `married`, `school_years`, `benefit_months`, `moves`, `rent_burden` and `hh_income` were recorded at baseline, before `extended`. `extended` was chosen by the mothers and the staff working with them; the choice took account of `age`, `married`, `benefit_months` and `moves`. The choice also depended on the mother's attachment to work, which was not recorded. `home_prev` is the same outcome as `months_home`, measured once earlier; it was measured before `extended` began. `wellbeing` was recorded at the follow-up, at the same time as `months_home`.

The effect differs between the kinds of mothers that take `extended` and those that do not, so the effect on the treated does not extend to the rest. The mother's attachment to work, which was not recorded, matters more for `months_home` than it did for `home_prev`, and mothers where the mother's attachment to work is higher take `extended` more often: treated mothers were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `married` | married (1 = yes) |
| `school_years` | years of schooling |
| `benefit_months` | months on benefits before baseline |
| `moves` | residential moves in the past 3 years |
| `rent_burden` | rent as share of income, % |
| `hh_income` | household income, $1000s |
| `extended` | covered by the extended leave (1 = yes) |
| `home_prev` | months at home after an earlier birth |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `months_home` | months at home after the birth |

## Question

What is the average effect of coverage by the extended leave on months at home after the birth across all mothers?

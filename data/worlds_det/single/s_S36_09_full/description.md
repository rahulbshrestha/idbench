Labour-force survey records of mothers across provinces that extended job-protected leave at different times. The data contain 6,000 rows.

`age`, `married`, `school_years`, `hh_income`, `moves`, `benefit_months`, `children`, `single_parent`, `disabled` and `rent_burden` were recorded at baseline, before `extended`. `extended` was introduced only in some areas (`extended_prov` = 1) and, within those areas, only for eligible mothers (`eligible` = 1). `home_prev` is the same outcome as `months_home`, measured once earlier; it was measured before `extended` began. `wellbeing` was recorded at the follow-up, at the same time as `months_home`.

Adopting areas (`extended_prov`) and eligible mothers (`eligible`) each had their own change over time, unrelated to `extended`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `married` | married (1 = yes) |
| `school_years` | years of schooling |
| `hh_income` | household income, $1000s |
| `moves` | residential moves in the past 3 years |
| `benefit_months` | months on benefits before baseline |
| `children` | number of children |
| `single_parent` | single parent (1 = yes) |
| `disabled` | household member with a disability (1 = yes) |
| `rent_burden` | rent as share of income, % |
| `extended` | covered by the extended leave (1 = yes) |
| `home_prev` | months at home after an earlier birth |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `months_home` | months at home after the birth |
| `extended_prov` | province extended leave (1 = yes) |
| `eligible` | mother eligible through prior work (1 = yes) |

## Question

What is the average effect of coverage by the extended leave on months at home after the birth among the mothers who actually received it?

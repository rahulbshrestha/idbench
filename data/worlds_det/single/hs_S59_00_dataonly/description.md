Tax filers eligible for an earned-income credit who received simplified reminder notices. The data contain 1,500 rows.

`age`, `has_child`, `income_k`, `disabled`, `single_parent`, `hh_income`, `moves`, `benefit_months`, `rent_burden` and `children` were recorded at baseline, before `claimed`. The data combine a trial (`in_mailing` = 1), in which `claimed` was assigned by lottery, and an observational sample (`in_mailing` = 0), in which filers chose `claimed` themselves. `filed_next` is recorded as yes or no in both. `wellbeing` comes from the follow-up survey. `claimed` has the same effect on `filed_next` for every filer.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `has_child` | has a child (1 = yes) |
| `income_k` | income, $1000s |
| `disabled` | household member with a disability (1 = yes) |
| `single_parent` | single parent (1 = yes) |
| `hh_income` | household income, $1000s |
| `moves` | residential moves in the past 3 years |
| `benefit_months` | months on benefits before baseline |
| `rent_burden` | rent as share of income, % |
| `children` | number of children |
| `claimed` | claimed the credit (1 = yes) |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `filed_next` | filed a return the next year (1 = yes) |
| `in_mailing` | in the mailing experiment (1) or the administrative sample (0) |

## Question

Among filers in the observational sample who chose the treatment (claiming the credit) and for whom "filed a return the next year" was yes, what is the probability that it would have been no without the treatment?

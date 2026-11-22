Tax filers eligible for an earned-income credit who received simplified reminder notices. The data contain 6,000 rows.

`age`, `has_child`, `income_k`, `children`, `rent_burden`, `disabled`, `benefit_months` and `hh_income` were recorded at baseline, before `claimed`. The data combine a trial (`in_mailing` = 1), in which `claimed` was assigned by lottery, and an observational sample (`in_mailing` = 0), in which filers chose `claimed` themselves. `filed_next` is recorded as yes or no in both. `wellbeing` was recorded at the follow-up, at the same time as `filed_next`. `claimed` has the same effect on `filed_next` for every filer.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `has_child` | has a child (1 = yes) |
| `income_k` | income, $1000s |
| `children` | number of children |
| `rent_burden` | rent as share of income, % |
| `disabled` | household member with a disability (1 = yes) |
| `benefit_months` | months on benefits before baseline |
| `hh_income` | household income, $1000s |
| `claimed` | claimed the credit (1 = yes) |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `filed_next` | filed a return the next year (1 = yes) |
| `in_mailing` | in the mailing experiment (1) or the administrative sample (0) |

## Question

Among filers in the observational sample who chose the treatment (claiming the credit) and for whom "filed a return the next year" was yes, what is the probability that it would have been no without the treatment?

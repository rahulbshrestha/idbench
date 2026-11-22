Tax filers eligible for an earned-income credit who received simplified reminder notices. The data contain 6,000 rows.

`age`, `has_child`, `income_k`, `children`, `benefit_months`, `disabled` and `hh_income` were recorded at baseline, before `claimed`. `notice` records whether the filer got the simplified notice. It was determined by chance. `claimed` was chosen by the filers and the staff working with them; the choice took account of `age`, `has_child`, `children`, `benefit_months` and `notice`. The choice also depended on the filer's attention to taxes, which was not recorded. `wellbeing` was recorded at the follow-up, at the same time as `refund`. Apart from its effect on `claimed`, `notice` has no effect on `refund`. No filer is less likely to take `claimed` because of `notice`. `claimed` has the same effect on `refund` for every filer.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `has_child` | has a child (1 = yes) |
| `income_k` | income, $1000s |
| `children` | number of children |
| `benefit_months` | months on benefits before baseline |
| `disabled` | household member with a disability (1 = yes) |
| `hh_income` | household income, $1000s |
| `notice` | got the simplified notice (1 = yes) |
| `claimed` | claimed the credit (1 = yes) |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `refund` | refund received, $100s |

## Question

What is the average effect of claiming the credit on refund received across all filers?

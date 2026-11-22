Tax filers eligible for an earned-income credit who received simplified reminder notices. The data contain 1,500 rows.

`age`, `has_child`, `income_k`, `benefit_months`, `moves` and `disabled` were recorded at baseline, before `claimed`. `notice` records whether the filer got the simplified notice. It was determined by chance. `claimed` was chosen by the filers and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the filer's attention to taxes, which was not recorded. `wellbeing` comes from the follow-up survey. Apart from its effect on `claimed`, `notice` has no effect on `refund`. No filer is less likely to take `claimed` because of `notice`. `claimed` has the same effect on `refund` for every filer.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `has_child` | has a child (1 = yes) |
| `income_k` | income, $1000s |
| `benefit_months` | months on benefits before baseline |
| `moves` | residential moves in the past 3 years |
| `disabled` | household member with a disability (1 = yes) |
| `notice` | got the simplified notice (1 = yes) |
| `claimed` | claimed the credit (1 = yes) |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `refund` | refund received, $100s |

## Question

What is the average effect of claiming the credit on refund received across all filers?

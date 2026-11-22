Tax filers eligible for an earned-income credit who received simplified reminder notices. The data contain 6,000 rows.

`age`, `has_child`, `income_k`, `children`, `benefit_months`, `rent_burden`, `disabled`, `single_parent`, `hh_income` and `moves` were recorded at baseline, before `claimed`. `notice` records whether the filer got the simplified notice. It was determined by chance. `claimed` was assigned by a computer-generated lottery. `wellbeing` was recorded at the follow-up, at the same time as `refund`. Apart from its effect on `claimed`, `notice` has no effect on `refund`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `has_child` | has a child (1 = yes) |
| `income_k` | income, $1000s |
| `children` | number of children |
| `benefit_months` | months on benefits before baseline |
| `rent_burden` | rent as share of income, % |
| `disabled` | household member with a disability (1 = yes) |
| `single_parent` | single parent (1 = yes) |
| `hh_income` | household income, $1000s |
| `moves` | residential moves in the past 3 years |
| `notice` | got the simplified notice (1 = yes) |
| `claimed` | claimed the credit (1 = yes) |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `refund` | refund received, $100s |

## Question

What is the average effect of claiming the credit on refund received among the filers who actually received it?

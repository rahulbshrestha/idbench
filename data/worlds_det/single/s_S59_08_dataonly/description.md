Survey and administrative records from a state lottery that offered public health insurance to low-income uninsured adults. The data contain 6,000 rows.

`age`, `female`, `income_fpl`, `n_meds`, `household_size`, `insured_before` and `smoker` were recorded at baseline, before `medicaid`. The data combine a trial (`in_lottery` = 1), in which `medicaid` was assigned by lottery, and an observational sample (`in_lottery` = 0), in which adults chose `medicaid` themselves. `no_er_visit` is recorded as yes or no in both. `satisfaction` was recorded at the follow-up, at the same time as `no_er_visit`. `medicaid` has the same effect on `no_er_visit` for every adult.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income_fpl` | household income, % of the poverty line |
| `n_meds` | regular medications |
| `household_size` | household members |
| `insured_before` | insured in the year before (1 = yes) |
| `smoker` | current smoker (1 = yes) |
| `medicaid` | enrolled in public insurance (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `no_er_visit` | no emergency-room visit in 12 months (1 = yes) |
| `in_lottery` | in the lottery sample (1) or the comparison survey (0) |

## Question

Among adults in the observational sample who chose the treatment (enrolment in public insurance) and for whom "no emergency-room visit in 12 months" was yes, what is the probability that it would have been no without the treatment?

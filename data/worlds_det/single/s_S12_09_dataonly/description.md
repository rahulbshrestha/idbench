Survey and administrative records from a state lottery that offered public health insurance to low-income uninsured adults. The data contain 6,000 rows.

`age`, `female`, `income_fpl`, `household_size`, `sbp` and `n_meds` were recorded at baseline, before `medicaid`. `income_gap` measures how far the adult's income was below the programme's eligibility line, which sits at 0.0. The data combine two groups (`in_lottery`): a trial (`in_lottery` = 1), in which `medicaid` was assigned by lottery and `health_12m` was recorded, and a second population (`in_lottery` = 0) for which only baseline measurements are available. The question concerns the second population. `satisfaction` was recorded at the follow-up, at the same time as `health_12m`. Nothing else changes for adults at the cutoff of `income_gap`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income_fpl` | household income, % of the poverty line |
| `household_size` | household members |
| `sbp` | systolic blood pressure, mmHg |
| `n_meds` | regular medications |
| `income_gap` | income below the eligibility line, % of the poverty line |
| `medicaid` | enrolled in public insurance (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_12m` | self-rated health score at 12 months |
| `in_lottery` | in the lottery sample (1) or the statewide survey (0) |

## Question

What is the average effect of enrolment in public insurance on self-rated health score at 12 months among women?

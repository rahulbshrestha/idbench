Survey and administrative records from a state lottery that offered public health insurance to low-income uninsured adults. The data contain 6,000 rows.

`age`, `female`, `income_fpl`, `household_size`, `smoker`, `insured_before`, `bmi`, `sbp`, `n_meds` and `distance_km` were recorded at baseline, before `medicaid`. `income_gap` measures how far the adult's income was below the programme's eligibility line, which sits at 0.0. `lottery_win` records whether the adult was selected in the coverage lottery. It was determined by chance. `medicaid` was chosen by the adults and the staff working with them; the choice took account of `age`, `female`, `household_size`, `smoker`, `insured_before`, `bmi`, `lottery_win` and whether `income_gap` is at or above the cutoff 0.0. The choice also depended on the person's underlying health, which was not recorded. `satisfaction` was recorded at the follow-up, at the same time as `health_12m`. Apart from its effect on `medicaid`, `lottery_win` has no effect on `health_12m`. No adult is less likely to take `medicaid` because of `lottery_win`. Nothing else changes for adults at the cutoff of `income_gap`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income_fpl` | household income, % of the poverty line |
| `household_size` | household members |
| `smoker` | current smoker (1 = yes) |
| `insured_before` | insured in the year before (1 = yes) |
| `bmi` | body-mass index |
| `sbp` | systolic blood pressure, mmHg |
| `n_meds` | regular medications |
| `distance_km` | km to the nearest clinic |
| `income_gap` | income below the eligibility line, % of the poverty line |
| `lottery_win` | selected in the coverage lottery (1 = yes) |
| `medicaid` | enrolled in public insurance (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_12m` | self-rated health score at 12 months |

## Question

What is the average effect of enrolment in public insurance on self-rated health score at 12 months among the adults at the threshold value 0.0 of the income below the eligibility line who would receive the treatment (enrolment in public insurance) if they were above the threshold, and would not receive it otherwise?

Survey and administrative records from a state lottery that offered public health insurance to low-income uninsured adults. The data contain 6,000 rows.

`age`, `female`, `income_fpl`, `bmi`, `insured_before`, `sbp`, `smoker`, `household_size` and `n_meds` were recorded at baseline, before `medicaid`. `lottery_win` records whether the adult was selected in the coverage lottery. It was determined by chance. `medicaid` was chosen by the adults and the staff working with them; the choice took account of `age`, `female`, `bmi`, `insured_before` and `sbp`. Nothing else entered the choice. `satisfaction` was recorded at the follow-up, at the same time as `health_12m`. Apart from its effect on `medicaid`, `lottery_win` has no effect on `health_12m`. No adult is less likely to take `medicaid` because of `lottery_win`.

The adults who select into `medicaid` gain a different amount from it (the gain varies with `female`, which also drives take-up), so a adult's rank in the outcome distribution shifts with treatment.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income_fpl` | household income, % of the poverty line |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `smoker` | current smoker (1 = yes) |
| `household_size` | household members |
| `n_meds` | regular medications |
| `lottery_win` | selected in the coverage lottery (1 = yes) |
| `medicaid` | enrolled in public insurance (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_12m` | self-rated health score at 12 months |

## Question

By how much does enrolment in public insurance shift the 75th percentile of self-rated health score at 12 months, comparing everyone receiving it with no one receiving it?

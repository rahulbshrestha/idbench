Survey and administrative records from a state lottery that offered public health insurance to low-income uninsured adults. The data contain 6,000 rows.

`age`, `female`, `income_fpl`, `bmi` and `sbp` were recorded at baseline, before `medicaid`. `income_gap` measures how far the adult's income was below the programme's eligibility line, which sits at 0.0. `lottery_win` records whether the adult was selected in the coverage lottery. It was determined by chance. The data combine two groups (`in_lottery`): a trial (`in_lottery` = 1), in which `medicaid` was assigned by lottery and `health_12m` was recorded, and a second population (`in_lottery` = 0) for which only baseline measurements are available. The question concerns the second population. `health_base` is the same outcome as `health_12m`, measured once earlier; it was measured before `medicaid` began. `new_diagnoses` and `doctor_visits` were measured after `medicaid` began and before `health_12m`. `satisfaction` was recorded at the follow-up, at the same time as `health_12m`. Apart from its effect on `medicaid`, `lottery_win` has no effect on `health_12m`. `medicaid` has the same effect on `health_12m` for every adult. Nothing else changes for adults at the cutoff of `income_gap`. Without `medicaid`, the change from `health_base` to `health_12m` would on average have been the same for adults that took `medicaid` as for comparable adults that did not. `medicaid` affects `health_12m` only through `doctor_visits`. Nothing unrecorded affects both `doctor_visits` and `health_12m`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income_fpl` | household income, % of the poverty line |
| `bmi` | body-mass index |
| `sbp` | systolic blood pressure, mmHg |
| `income_gap` | income below the eligibility line, % of the poverty line |
| `lottery_win` | selected in the coverage lottery (1 = yes) |
| `medicaid` | enrolled in public insurance (1 = yes) |
| `new_diagnoses` | new chronic-condition diagnoses score |
| `doctor_visits` | outpatient visits in the past six months |
| `health_base` | self-rated health score at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_12m` | self-rated health score at 12 months |
| `in_lottery` | in the lottery sample (1) or the statewide survey (0) |

## Question

What is the average effect of enrolment in public insurance on self-rated health score at 12 months across all adults in the second population (the adults who were not in the trial)?

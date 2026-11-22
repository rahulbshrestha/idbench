Survey and administrative records from a state lottery that offered public health insurance to low-income uninsured adults. The data contain 6,000 rows.

`age`, `female`, `income_fpl`, `distance_km`, `household_size`, `smoker` and `insured_before` were recorded at baseline, before `medicaid`. `income_gap` measures how far the adult's income was below the programme's eligibility line, which sits at 0.0. `lottery_win` records whether the adult was selected in the coverage lottery. It was determined by chance. `medicaid` was given to every adult with `income_gap` at or above 0.0 and to no adult below it. `doctor_visits` also depended on the person's habits of seeking care, which was not recorded and which also shapes `health_12m`. `health_base` is the same outcome as `health_12m`, measured once earlier; adults learned their `medicaid` status before it was measured. `new_diagnoses` and `doctor_visits` were measured after `medicaid` began and before `health_12m`. `satisfaction` was recorded at the follow-up, at the same time as `health_12m`. Apart from its effect on `medicaid`, `lottery_win` has no effect on `health_12m`. `medicaid` has the same effect on `health_12m` for every adult. Nothing else changes for adults at the cutoff of `income_gap`. Without `medicaid`, the change from `health_base` to `health_12m` would on average have been the same for adults that took `medicaid` as for comparable adults that did not.

`medicaid` changes `health_12m` through routes other than `doctor_visits`, including through `new_diagnoses`. `health_base` was measured after `medicaid` was known, and treated adults had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income_fpl` | household income, % of the poverty line |
| `distance_km` | km to the nearest clinic |
| `household_size` | household members |
| `smoker` | current smoker (1 = yes) |
| `insured_before` | insured in the year before (1 = yes) |
| `income_gap` | income below the eligibility line, % of the poverty line |
| `lottery_win` | selected in the coverage lottery (1 = yes) |
| `medicaid` | enrolled in public insurance (1 = yes) |
| `new_diagnoses` | new chronic-condition diagnoses score |
| `doctor_visits` | outpatient visits in the past six months |
| `health_base` | self-rated health score at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_12m` | self-rated health score at 12 months |

## Question

What is the average effect of enrolment in public insurance on self-rated health score at 12 months among the adults who actually received it?

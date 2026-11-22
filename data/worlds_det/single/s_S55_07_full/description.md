Survey and administrative records from a state lottery that offered public health insurance to low-income uninsured adults. The data contain 6,000 rows.

`age`, `female`, `income_fpl`, `smoker`, `bmi`, `sbp` and `n_meds` were recorded at baseline, before `medicaid`. `lottery_win` records whether the adult was selected in the coverage lottery. It was determined by chance. `clinic_letter` records whether the adult received a separate reminder aimed at `doctor_visits`, assigned by a separate lottery. `medicaid` was chosen by the adults and the staff working with them; the choice took account of `age`, `female`, `smoker`, `bmi` and `lottery_win`. The choice also depended on the person's underlying health, which was not recorded. `doctor_visits` also depended on the person's habits of seeking care, which was not recorded and which also shapes `health_12m`. `health_base` is the same outcome as `health_12m`, measured once earlier; adults learned their `medicaid` status before it was measured. `new_diagnoses` and `doctor_visits` were measured after `medicaid` began and before `health_12m`. `satisfaction` was recorded at the follow-up, at the same time as `health_12m`. Apart from its effect on `medicaid`, `lottery_win` has no effect on `health_12m`. No adult is less likely to take `medicaid` because of `lottery_win`. `medicaid` has the same effect on `health_12m` for every adult. Without `medicaid`, the change from `health_base` to `health_12m` would on average have been the same for adults that took `medicaid` as for comparable adults that did not. Apart from its effect on `doctor_visits`, `clinic_letter` has no effect on `health_12m`.

`health_base` was measured after `medicaid` was known, and treated adults had already responded. `new_diagnoses` is changed by `medicaid` and then affects both `doctor_visits` and `health_12m`: a mediator-outcome confounder that treatment itself moves. The person's habits of seeking care, which was not recorded, drives how `doctor_visits` responds and matters for `health_12m` but not equally for `health_base`: outcome trends differ across mediator groups.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income_fpl` | household income, % of the poverty line |
| `smoker` | current smoker (1 = yes) |
| `bmi` | body-mass index |
| `sbp` | systolic blood pressure, mmHg |
| `n_meds` | regular medications |
| `lottery_win` | selected in the coverage lottery (1 = yes) |
| `clinic_letter` | received a letter listing nearby clinics (1 = yes) |
| `medicaid` | enrolled in public insurance (1 = yes) |
| `new_diagnoses` | new chronic-condition diagnoses score |
| `doctor_visits` | outpatient visits in the past six months |
| `health_base` | self-rated health score at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_12m` | self-rated health score at 12 months |

## Question

What is the average effect of enrolment in public insurance on self-rated health score at 12 months that does not run through outpatient visits in the past six months, that is, with outpatient visits in the past six months kept at the value it would take without the treatment?

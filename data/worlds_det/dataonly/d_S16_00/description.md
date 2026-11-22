# d_S16_00

Records from the 9 hospitals of the (invented) Norvale Regional Health Service, 2019–2023. The data contain 6,000 rows.

`age`, `female` and `creatinine` were recorded at enrolment. `frailty_nurse` and `frailty_physio` are two separate, imperfect measurements of patient's underlying physical resilience, which itself is not recorded. `risk_score` is a score computed at enrolment; patients with `risk_score` at or above 40.0 are flagged for priority. `invited` records whether the patient received an invitation encouraging `rehab`, handed out by lottery. `reminder` records whether the patient received a separate reminder aimed at `exercise_hours`, handed out by lottery. `rehab` was chosen by the patients and the staff working with them; the choice took account of `age`, `female`, the invitation `invited` and whether `risk_score` is at or above the cutoff 40.0. `fitness_base` is the same outcome as `fitness_12m`, measured once earlier; it was measured before `rehab` began. `bp_change` and `exercise_hours` were measured after `rehab` began and before `fitness_12m`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `creatinine` | serum creatinine, mg/dL |
| `frailty_nurse` | frailty score from the admission nurse |
| `frailty_physio` | frailty score from the physiotherapy screen |
| `risk_score` | admission risk score |
| `invited` | received an invitation letter (1 = yes) |
| `reminder` | received the text-message reminder to exercise (1 = yes) |
| `rehab` | enrolled in cardiac rehabilitation (1 = yes) |
| `bp_change` | change in systolic BP at 6 weeks, mmHg |
| `exercise_hours` | weekly exercise hours at 3 months |
| `fitness_base` | fitness score at the earlier visit |
| `fitness_12m` | fitness score at 12 months |

## Question

What is the average effect of `rehab` on `fitness_12m` among the patients who take `rehab` if invited by `invited` and not otherwise?

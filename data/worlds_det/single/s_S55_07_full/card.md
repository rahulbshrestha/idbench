# s_S55_07_full: S55 for NDE

**PASSED** verification after 1 attempt(s). Domain: oregon. Archetype: xs. Generated deterministically by `idbench.det` (seed 3059052297, replicate 7); no language model was used.

| Field | Value |
|---|---|
| Estimand | **NDE**: Natural Direct Effect (NDE) |
| Target strategies | **S55** IV mediation |
| Question | What is the average effect of enrolment in public insurance on self-rated health score at 12 months that does not run through outpatient visits in the past six months, that is, with outpatient visits in the past six months kept at the value it would take without the treatment? |
| Truth | 12.5760 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'nojump', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 33 |

## Target

- **S55 IV mediation**: estimate 10.138 (SE 1.895), z = 1.29. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 29.110 | 0.687 | 8.02 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 24.724 | 0.577 | 7.02 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 8.452 | 0.372 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 14.612 | 2.874 | — |
| S18 IV with homogeneity | absent |  | 14.612 | 2.874 | — |
| S19 IV with full support | absent |  | 14.612 | 2.874 | — |
| S20 IV with no always-takers | absent |  | 14.612 | 2.874 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 16.678 | 3.546 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 10.784 | 0.514 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 10.784 | 0.514 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 15.423 | 0.543 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 17.289 | 0.487 | — |
| S51 Imai et al. sequential ignorability | violated | S51.2, S51.3, S51.5 | 14.719 | 0.495 | 1.44 |
| S55 IV mediation | **target** |  | 10.138 | 1.895 | — |
| S56 DiD mediation | violated | S56.2, S56.4, S56.4 | 2.616 | 0.345 | 9.64 |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `medicaid` was chosen by the people involved; it depends on `age`, `female`, `smoker`, `bmi` and `lottery_win`, and on the person's underlying health. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.96} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The person's underlying health, which was not recorded, raises both the chance of `medicaid` and `health_12m`; {P1} and {P2} measure it only with error. | `T index += 0.96·U ;  Y += 0.98·U` | {"t_u": 0.96, "bu": 0.98} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S51 Imai et al. sequential ignorability

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S51.1 Positivity for treatment and mediator | Testable | no | | | | |
| S51.2 Treatment is unconfounded given X | Untestable | **yes** | The person's underlying health, which was not recorded, raises both the chance of `medicaid` and `health_12m`; {P1} and {P2} measure it only with error. | `T index += 0.96·U ;  Y += 0.98·U` | {"t_u": 0.96, "bu": 0.98} | description |
| S51.3 Mediator is unconfounded given treatment and X | Untestable | **yes** | The person's habits of seeking care, which was not recorded, moves both `doctor_visits` and `health_12m`. | `M += 0.63·W ;  Y += 0.74·W` | {"m_w": 0.63, "y_w": 0.74} | description |
| S51.4 Cross-world independence: Y(t, m) ⫫ M(t′) | X | Untestable | no | | | | |
| S51.5 No mediator-outcome confounder is affected by treatment | Untestable | **yes** | `new_diagnoses` is changed by `medicaid` and then affects both `doctor_visits` and `health_12m`: a mediator-outcome confounder that treatment itself moves. | `L = 0.63·T + … ;  M += 0.46·L ;  Y += 0.52·L` | {"l_t": 0.63, "l_m": 0.46, "l_y": 0.52} | description |
| S51.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S51.7 No interference between units | Untestable | no | | | | |

### S56 DiD mediation

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S56.1 Treatment affects the mediator | Testable | no | | | | |
| S56.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `medicaid` was chosen by the people involved; it depends on `age`, `female`, `smoker`, `bmi` and `lottery_win`, and on the person's underlying health. | `` | {"t_mode": "index"} | description |
| S56.3 Treatment moves the mediator in the same direction for everyone | Untestable | no | | | | |
| S56.4 Without treatment, outcome trends would be parallel across groups defined by how the mediator responds | Untestable | **yes** | The person's habits of seeking care, which was not recorded, drives how `doctor_visits` responds and matters for `health_12m` but not equally for `health_base`: outcome trends differ across mediator groups. | `Y += 0.74·W ;  Ypre += 0.0·W` | {"y_w": 0.74, "y_w_pre": 0.0} | description |
| S56.4 Without treatment, outcome trends would be parallel across groups defined by how the mediator responds | Untestable | **yes** | `health_base` was measured after `medicaid` was known, and treated adults had already responded. | `Ypre += 0.58·T` | {"ant": 0.58} | description |
| S56.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S56.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All adults come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `health_12m` is recorded for the same adults as `medicaid`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per adult and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are adult-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are adult-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are adult-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 342.5
- P(T=1 | Z off): 0.379
- P(T=1 | Z on): 0.611
- effect of T on M (difference in means): 1.227
- baseline outcome gap, treated minus untreated: 1.609
- first_stage_F (Z2 on M): 443.4

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.17 + 0.87(0.6·X1 + X2 − 0.45) + 0.96·U + 1.2·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.63·T + 0.5·X1 + N(0,1)
M = 0.71·T + 0.4·X1 + 0·U + 0.63·W + 0.46·L + 0.86·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.98·U + 0.74·W + 0.57·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.52·L + 0.45·M + εy
effect_i = 0.93 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.98 − 0)·U + 0·W + (0.57 − 0)·Rf + 0.58·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.39·C1 + -0.36·C2
Y0part and Ypre += 0.47·C1 + 0.43·C2
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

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

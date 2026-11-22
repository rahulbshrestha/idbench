# n_CDE_00_full:  for CDE

**PASSED** verification after 1 attempt(s). Domain: charter. Archetype: xs. Generated deterministically by `idbench.det` (seed 1674884392, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CDE**: Controlled Direct Effect (CDE) |
| Target strategies |  |
| Question | If grade-8 math score were held at 60.0 for everyone, what would be the average effect of attending the charter school on college credits by age 20? |
| Truth | 14.1390 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'nojump', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 34 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 37.782 | 0.637 | 12.36 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 30.079 | 0.560 | 9.49 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 9.666 | 0.339 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | — | — | — |
| S18 IV with homogeneity | absent |  | — | — | — |
| S19 IV with full support | absent |  | — | — | — |
| S20 IV with no always-takers | absent |  | — | — | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | — | — | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | — | — | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | — | — | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | violated | S49.2 | 22.491 | 0.630 | 4.42 |
| S50 No unmeasured treatment or mediator confounding | violated | S50.2, S50.3 | 21.771 | 0.557 | 4.57 |
| S51 Imai et al. sequential ignorability | absent |  | 18.926 | 0.562 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `attended` was chosen by the people involved; it depends on `age`, `girl`, `attendance_prev` and `urban`, and on the student's ability. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.99} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The student's ability, which was not recorded, raises both the chance of `attended` and `college_credits`; {P1} and {P2} measure it only with error. | `T index += 0.99·U ;  Y += 1.09·U` | {"t_u": 0.99, "bu": 1.09} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S49 Randomized treatment and mediator

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S49.1 Each treatment and mediator combination occurs | Testable | no | | | | |
| S49.2 Treatment and mediator were randomly assigned | By design | **yes** | `math_g8` was not assigned at random; it follows from `attended`, `age`, `days_absent` and unrecorded factors. Treatment was not randomized: `attended` was chosen by the people involved; it depends on `age`, `girl`, `attendance_prev` and `urban`, and on the student's ability. | `M = m_t·T + 0.4·X1 + m_w·W + l_m·L + noise` | {"m_mode": "natural", "t_mode": "index"} | description |
| S49.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S49.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S49.5 No interference between units | Untestable | no | | | | |

### S50 No unmeasured treatment or mediator confounding

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S50.1 Positivity for treatment and mediator | Testable | no | | | | |
| S50.2 Treatment is unconfounded given X | Untestable | **yes** | The student's ability, which was not recorded, raises both the chance of `attended` and `college_credits`; {P1} and {P2} measure it only with error. | `T index += 0.99·U ;  Y += 1.09·U` | {"t_u": 0.99, "bu": 1.09} | description |
| S50.3 Mediator is unconfounded given treatment and X | Untestable | **yes** | The family's support, which was not recorded, moves both `math_g8` and `college_credits`. | `M += 0.58·W ;  Y += 0.78·W` | {"m_w": 0.58, "y_w": 0.78} | description |
| S50.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S50.5 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All students come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `college_credits` is recorded for the same students as `attended`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `attended` from outside the student's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `attended` from outside the student's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `attended` from outside the student's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `attended` from outside the student's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `attended` from outside the student's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `college_credits` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per student and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `college_credits` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are student-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are student-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are student-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S55 IV mediation | No instrument is recorded: no variable shifts `attended` from outside the student's own choice. |
| S56 DiD mediation | `college_credits` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- effect of T on M (difference in means): 1.34

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.23 + 0.86(0.6·X1 + X2 − 0.45) + 0.99·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.58·T + 0.5·X1 + N(0,1)
M = 0.86·T + 0.4·X1 + 0·U + 0.58·W + 0.43·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.09·U + 0.78·W + 0.54·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.56·L + 0.42·M + εy
effect_i = 0.86 + 0.51·X2 + 0.46·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.09 − 0.49)·U + 0·W + (0.54 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.45·C1 + -0.4·C2
Y0part and Ypre += 0.48·C1 + 0.46·C2
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Admission lotteries at oversubscribed urban charter schools, linked to state test and college records. The data contain 6,000 rows.

`age`, `girl`, `attend_base`, `attendance_prev`, `urban`, `special_ed` and `books_home` were recorded at baseline, before `attended`. `attended` was chosen by the students and the staff working with them; the choice took account of `age`, `girl`, `attendance_prev` and `urban`. The choice also depended on the student's ability, which was not recorded. `math_g8` also depended on the family's support, which was not recorded and which also shapes `college_credits`. `days_absent` and `math_g8` were measured after `attended` began and before `college_credits`. `homework_hrs` was recorded at the follow-up, at the same time as `college_credits`.

Treatment was not randomized: `attended` was chosen by the people involved; it depends on `age`, `girl`, `attendance_prev` and `urban`, and on the student's ability. `math_g8` was not assigned at random; it follows from `attended`, `age`, `days_absent` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `age` | age at application |
| `girl` | girl (1 = yes) |
| `attend_base` | baseline attendance rate, % |
| `attendance_prev` | attendance rate the year before, % |
| `urban` | lives in an urban area (1 = yes) |
| `special_ed` | special-education status (1 = yes) |
| `books_home` | books at home, tens |
| `attended` | attended the charter school (1 = yes) |
| `days_absent` | days absent in grade 7 |
| `math_g8` | grade-8 math score |
| `homework_hrs` | weekly homework hours at follow-up |
| `college_credits` | college credits by age 20 |

## Question

If grade-8 math score were held at 60.0 for everyone, what would be the average effect of attending the charter school on college credits by age 20?

# hm_CDE_04_dataonly: S49 + S50 for CDE

**PASSED** verification after 1 attempt(s). Domain: charter. Archetype: xs. Generated deterministically by `idbench.det` (seed 2393284265, replicate 4); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CDE**: Controlled Direct Effect (CDE) |
| Target strategies | **S49** Randomized treatment and mediator, **S50** No unmeasured treatment or mediator confounding |
| Question | If grade-8 math score were held at 60.0 for everyone, what would be the average effect of attending the charter school on college credits by age 20? |
| Truth | 17.4780 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | S1, S7 |
| Violated / absent | 0 / 34 |

## Target

- **S49 Randomized treatment and mediator**: estimate 17.868 (SE 1.896), z = 0.21. Every assumption holds.
- **S50 No unmeasured treatment or mediator confounding**: estimate 16.508 (SE 1.160), z = 0.84. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | also holds |  | 11.522 | 1.595 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 11.759 | 1.014 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | -0.128 | 0.451 | — |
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
| S49 Randomized treatment and mediator | **target** |  | 17.868 | 1.896 | — |
| S50 No unmeasured treatment or mediator confounding | **target** |  | 16.508 | 1.160 | — |
| S51 Imai et al. sequential ignorability | absent |  | 10.158 | 0.969 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S1**: Treatment is randomized; this identifies the total effect only.
- **S7**: Treatment is unconfounded given the covariates; this identifies the total effect only.

## How each strategy was violated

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

- effect of T on M (difference in means): -0.011

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T ~ Bernoulli(0.5)
L = 0.51·T + 0.5·X1 + N(0,1)
M ~ N(0,1)  (assigned at random)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.91·U + 0.82·W + 0.44·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.47·L + 0.56·M + εy
effect_i = 0.81 + 0.53·X2 + 0.42·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0.46·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.91 − 0)·U + 0·W + (0.44 − 0)·Rf + 0.285·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.39·C1 + -0.38·C2 + 0.35·C3 + -0.35·C4
Y0part and Ypre += 0.53·C1 + 0.49·C2 + 0.45·C3 + 0.59·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.56·(X1² − 1);  Y0part and Ypre += 0.83·(X1² − 1) + 0.83·X3·(X2 − 0.45)
```

## Description the tested model sees

Admission lotteries at oversubscribed urban charter schools, linked to state test and college records. The data contain 1,500 rows.

`age`, `girl`, `attend_base`, `urban`, `books_home`, `attendance_prev`, `siblings`, `commute_min`, `parent_income` and `special_ed` were recorded at baseline, before `attended`. `attended` was assigned by a computer-generated lottery. `math_g8` was set by the study team at random for each student, independently of `attended`. `days_absent` and `math_g8` were measured after `attended` began and before `college_credits`. `homework_hrs` comes from the follow-up survey.



## Variables

| Column | Meaning |
|---|---|
| `age` | age at application |
| `girl` | girl (1 = yes) |
| `attend_base` | baseline attendance rate, % |
| `urban` | lives in an urban area (1 = yes) |
| `books_home` | books at home, tens |
| `attendance_prev` | attendance rate the year before, % |
| `siblings` | number of siblings |
| `commute_min` | commute to school, minutes |
| `parent_income` | parents' income, $1000s |
| `special_ed` | special-education status (1 = yes) |
| `attended` | attended the charter school (1 = yes) |
| `days_absent` | days absent in grade 7 |
| `math_g8` | grade-8 math score |
| `homework_hrs` | weekly homework hours at follow-up |
| `college_credits` | college credits by age 20 |

## Question

If grade-8 math score were held at 60.0 for everyone, what would be the average effect of attending the charter school on college credits by age 20?

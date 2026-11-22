# hs_S59_01_full: S59 for PN

**PASSED** verification after 1 attempt(s). Domain: nsw. Archetype: xs. Generated deterministically by `idbench.det` (seed 1903205887, replicate 1); no language model was used.

| Field | Value |
|---|---|
| Estimand | **PN**: Probability of Necessity (PN) |
| Target strategies | **S59** Experimental and observational data plus monotonicity |
| Question | Among workers in the observational sample who chose the treatment (joining the supported-work programme) and for whom "employed two years later" was yes, what is the probability that it would have been no without the treatment? |
| Truth | 0.3266 |
| Decoy violations picked (rotation) | {'iv': 'conf', 'rd': 'nojump', 'did': 'ant'} |
| Also hold (logically implied) | S1 |
| Violated / absent | 1 / 35 |

## Target

- **S59 Experimental and observational data plus monotonicity**: estimate 0.243 (SE 0.101), z = 0.83. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | also holds |  | — | — | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | — | — | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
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
| S49 Randomized treatment and mediator | absent |  | — | — | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | — | — | — |
| S51 Imai et al. sequential ignorability | absent |  | — | — | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | **target** |  | 0.243 | 0.101 | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S1**: Holds in the experimental sample; it identifies the average effect there, which is one input to the probability of necessity.

## How each strategy was violated

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The worker's motivation, which was not recorded, raises both the chance of `trained` and `employed`; {P1} and {P2} measure it only with error. | `T index += 0.5·U ;  Y += 1.09·U` | {"t_u": 0.5, "bu": 1.09} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All workers come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `employed` is recorded for the same workers as `trained`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `trained` to `employed` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `trained` from outside the worker's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `trained` from outside the worker's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `trained` from outside the worker's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `trained` from outside the worker's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `trained` from outside the worker's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `employed` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per worker and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `employed` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are worker-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are worker-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are worker-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `trained` to `employed` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `trained` to `employed` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `trained` to `employed` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `trained` from outside the worker's own choice. |
| S56 DiD mediation | No variable on the path from `trained` to `employed` is recorded. |

## Data diagnostics


## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
S ~ Bernoulli(0.5)  (1 = trial);  T ~ Bernoulli(0.5) if S = 1, else T = 1{-0.23 + 0.74(0.6·X1 + X2 − 0.45) + 0.5·U + 1.27·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.63·T + 0.5·X1 + N(0,1)
M = 0.66·T + 0.4·X1 + 0·U + 0.355·W + 0.43·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.09·U + 0.78·W + 0.53·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.53·L + 0.59·M + εy
effect_i = 0.98 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = 1{Ycont > 1.2}
Ypre = X1 + 0.6·X2 + (1.09 − 0)·U + 0·W + (0.53 − 0)·Rf + 0.28·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.45·C1 + -0.36·C2 + 0.4·C3 + -0.39·C4
Y0part and Ypre += 0.46·C1 + 0.54·C2 + 0.51·C3 + 0.57·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.57·(X1² − 1);  Y0part and Ypre += 0.76·(X1² − 1) + 0.76·X3·(X2 − 0.45)
```

## Description the tested model sees

A supported-work job programme for disadvantaged workers, with a comparison sample from a national survey. The data contain 1,500 rows.

`age`, `black`, `school_years`, `region_unemp`, `married`, `months_unemp`, `experience`, `children`, `prior_wage` and `union` were recorded at baseline, before `trained`. The data combine a trial (`in_experiment` = 1), in which `trained` was assigned by lottery, and an observational sample (`in_experiment` = 0), in which workers chose `trained` themselves. `employed` is recorded as yes or no in both. `job_satisfaction` comes from the follow-up survey. `trained` has the same effect on `employed` for every worker.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `school_years` | years of schooling |
| `region_unemp` | regional unemployment rate, % |
| `married` | married (1 = yes) |
| `months_unemp` | months unemployed before baseline |
| `experience` | years of work experience |
| `children` | number of children |
| `prior_wage` | hourly wage at the last job, $ |
| `union` | union member before baseline (1 = yes) |
| `trained` | joined the supported-work programme (1 = yes) |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `employed` | employed two years later (1 = yes) |
| `in_experiment` | in the randomized experiment (1) or the national survey (0) |

## Question

Among workers in the observational sample who chose the treatment (joining the supported-work programme) and for whom "employed two years later" was yes, what is the probability that it would have been no without the treatment?

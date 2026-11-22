# s_S30_00_full: S30 for LATE

**PASSED** verification after 1 attempt(s). Domain: maimonides. Archetype: xs. Generated deterministically by `idbench.det` (seed 2427453240, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **LATE**: Local Average Treatment Effect (LATE) |
| Target strategies | **S30** Fuzzy RDD |
| Question | What is the average effect of splitting the class under the class-size rule on average math score among the classes at the threshold value 40.0 of the grade enrolment who would receive the treatment (splitting the class under the class-size rule) if they were above the threshold, and would not receive it otherwise? |
| Truth | 18.0206 |
| Decoy violations picked (rotation) | {'iv': 'excl', 'rd': 'protected', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 35 |

## Target

- **S30 Fuzzy RDD**: estimate 26.990 (SE 3.961), z = 2.26. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 33.632 | 0.613 | 8.49 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 25.160 | 0.548 | 4.34 |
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
| S29 Sharp RDD | absent |  | 10.641 | 2.119 | — |
| S30 Fuzzy RDD | **target** |  | 26.990 | 3.961 | — |
| S31 Local randomization RDD | absent |  | 28.040 | 3.808 | — |
| S32 RDD with strong assumptions | absent |  | 10.641 | 2.119 | — |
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
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `split` was chosen by the people involved; it depends on `pct_disadv`, `religious`, `attendance_prev`, `special_ed`, `books_home`, `urban` and whether `enrolment` is at or above the cutoff 40.0, and on the school's teaching quality. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.88} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The school's teaching quality, which was not recorded, raises both the chance of `split` and `math`; {P1} and {P2} measure it only with error. | `T index += 0.88·U ;  Y += 1.08·U` | {"t_u": 0.88, "bu": 1.08} | description |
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
| S12 Transportability | All classes come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `math` is recorded for the same classes as `split`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `split` to `math` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `split` from outside the class's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `split` from outside the class's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `split` from outside the class's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `split` from outside the class's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `split` from outside the class's own choice. |
| S29 Sharp RDD | Identifies a different estimand (CATE), not the one asked for. |
| S31 Local randomization RDD | Identifies a different estimand (CATE), not the one asked for. |
| S32 RDD with strong assumptions | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S34 DiD | `math` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per class and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `math` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are class-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are class-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are class-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `split` to `math` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `split` to `math` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `split` to `math` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `split` from outside the class's own choice. |
| S56 DiD mediation | No variable on the path from `split` to `math` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- jump in P(T) at the cutoff (|R| < 0.25): 0.439
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 1.02

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.18 + 0.86(0.6·X1 + X2 − 0.45) + 0.88·U + 1.6·s·Zc + 2.69(E − 0.5) + logistic > 0}
L = 0.69·T + 0.5·X1 + N(0,1)
M = 0.84·T + 0.4·X1 + 0·U + 0.58·W + 0.44·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.08·U + 0.74·W + 0.4·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.47·L + 0.46·M + εy
effect_i = 1.13 + 0.51·X2 + 0.51·U + 0.47·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.08 − 0.55)·U + 0·W + (0.4 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.41·C1 + -0.47·C2 + 0.35·C3 + -0.42·C4
Y0part and Ypre += 0.5·C1 + 0.5·C2 + 0.48·C3 + 0.48·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

National test records for primary-school classes in a country that caps class size by rule. The data contain 6,000 rows.

`pct_disadv`, `religious`, `town_k`, `attendance_prev`, `special_ed`, `books_home`, `urban`, `siblings`, `commute_min` and `parent_income` were recorded at baseline, before `split`. `enrolment` is grade enrolment; the class-size cap sits at an enrolment of 40.0. `split` was chosen by the classes and the staff working with them; the choice took account of `pct_disadv`, `religious`, `attendance_prev`, `special_ed`, `books_home`, `urban` and whether `enrolment` is at or above the cutoff 40.0. The choice also depended on the school's teaching quality, which was not recorded. `homework_hrs` was recorded at the follow-up, at the same time as `math`. Nothing else changes for classes at the cutoff of `enrolment`.



## Variables

| Column | Meaning |
|---|---|
| `pct_disadv` | share of disadvantaged pupils, % |
| `religious` | religious school (1 = yes) |
| `town_k` | town population, thousands |
| `attendance_prev` | attendance rate the year before, % |
| `special_ed` | special-education status (1 = yes) |
| `books_home` | books at home, tens |
| `urban` | lives in an urban area (1 = yes) |
| `siblings` | number of siblings |
| `commute_min` | commute to school, minutes |
| `parent_income` | parents' income, $1000s |
| `enrolment` | grade enrolment |
| `split` | class split under the rule (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `math` | average math score |

## Question

What is the average effect of splitting the class under the class-size rule on average math score among the classes at the threshold value 40.0 of the grade enrolment who would receive the treatment (splitting the class under the class-size rule) if they were above the threshold, and would not receive it otherwise?

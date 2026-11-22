# hn_ATT_01_dataonly:  for ATT

**PASSED** verification after 1 attempt(s). Domain: angrist_evans. Archetype: xs. Generated deterministically by `idbench.det` (seed 3050204086, replicate 1); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies |  |
| Question | What is the average effect of having a third child on weeks worked last year among the mothers who actually received it? |
| Truth | 37.1509 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'manip', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 35 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 60.307 | 2.310 | 3.34 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 44.433 | 1.766 | 1.37 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 25.103 | 33710.316 | — |
| S18 IV with homogeneity | absent |  | 25.103 | 33710.316 | — |
| S19 IV with full support | absent |  | 25.103 | 33710.316 | — |
| S20 IV with no always-takers | violated | S20.1, S20.2 | 25.103 | 33710.316 | 0.00 (imprecise) |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 4.000 | 40.817 | — |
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
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `third_child` was chosen by the people involved; it depends on `age_first`, `black`, `siblings`, `urban`, `parent_income` and `commute_min`, and on the mother's career orientation. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.515} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The mother's career orientation, which was not recorded, raises both the chance of `third_child` and `weeks_worked`; {P1} and {P2} measure it only with error. | `T index += 0.515·U ;  Y += 0.85·U` | {"t_u": 0.515, "bu": 0.85} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S20 IV with no always-takers

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S20.1 Instrument affects treatment | Testable | **yes** | `same_sex` does not change who gets `third_child`: `third_child` was chosen by the people involved; it depends on `age_first`, `black`, `siblings`, `urban`, `parent_income` and `commute_min`, and on the mother's career orientation. | `no Z term in the treatment equation` | {"t_mode": "index", "t_z": 0.0} | data |
| S20.2 No treated units when the instrument is off | Testable | **yes** | Units without `same_sex` can still get `third_child` (always-takers exist). | `P(T=1 | Z=0) > 0` | {"t_mode": "index"} | data |
| S20.3 Instrument is as good as random | Untestable | no | | | | |
| S20.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S20.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S20.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All mothers come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `weeks_worked` is recorded for the same mothers as `third_child`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `third_child` to `weeks_worked` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `weeks_worked` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per mother and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `weeks_worked` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are mother-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are mother-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are mother-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `third_child` to `weeks_worked` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `third_child` to `weeks_worked` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `third_child` to `weeks_worked` is recorded. |
| S55 IV mediation | No variable on the path from `third_child` to `weeks_worked` is recorded. |
| S56 DiD mediation | No variable on the path from `third_child` to `weeks_worked` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 0.9
- P(T=1 | Z off): 0.394
- P(T=1 | Z on): 0.419

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.21 + 0.65(0.6·X1 + X2 − 0.45) + 0.515·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.67·T + 0.5·X1 + N(0,1)
M = 0.86·T + 0.4·X1 + 0·U + 0.31·W + 0.49·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.85·U + 0.69·W + 0.51·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.42·L + 0.48·M + εy
effect_i = 1.14 + 0.71·X2 + 0.48·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.85 − 0.315)·U + 0·W + (0.51 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.35·C1 + -0.43·C2 + 0.34·C3 + -0.32·C4
Y0part and Ypre += 0.59·C1 + 0.59·C2 + 0.59·C3 + 0.45·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.51·(X1² − 1);  Y0part and Ypre += 0.86·(X1² − 1) + 0.86·X3·(X2 − 0.45)
```

## Description the tested model sees

Census microdata on married mothers with at least two children. The data contain 1,500 rows.

`age_first`, `black`, `school_years`, `siblings`, `urban`, `parent_income`, `commute_min`, `special_ed`, `attendance_prev` and `books_home` were recorded at baseline, before `third_child`. `same_sex` records whether the mother's first two children are of the same sex. `third_child` was chosen by the mothers and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the mother's career orientation, which was not recorded. `homework_hrs` comes from the follow-up survey. Apart from its effect on `third_child`, `same_sex` has no effect on `weeks_worked`. No mother is less likely to take `third_child` because of `same_sex`.



## Variables

| Column | Meaning |
|---|---|
| `age_first` | age at first birth |
| `black` | black (1 = yes) |
| `school_years` | years of schooling |
| `siblings` | number of siblings |
| `urban` | lives in an urban area (1 = yes) |
| `parent_income` | parents' income, $1000s |
| `commute_min` | commute to school, minutes |
| `special_ed` | special-education status (1 = yes) |
| `attendance_prev` | attendance rate the year before, % |
| `books_home` | books at home, tens |
| `same_sex` | first two children are the same sex (1 = yes) |
| `third_child` | had a third child (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `weeks_worked` | weeks worked last year |

## Question

What is the average effect of having a third child on weeks worked last year among the mothers who actually received it?

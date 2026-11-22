# n_NDE_07_full:  for NDE

**PASSED** verification after 1 attempt(s). Domain: hivstatus. Archetype: xs. Generated deterministically by `idbench.det` (seed 1093546837, replicate 7); no language model was used.

| Field | Value |
|---|---|
| Estimand | **NDE**: Natural Direct Effect (NDE) |
| Target strategies |  |
| Question | What is the average effect of collecting one's HIV test results on condoms bought at follow-up that does not run through HIV-prevention knowledge score, that is, with HIV-prevention knowledge score kept at the value it would take without the treatment? |
| Truth | 2.6214 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'manip', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 34 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 6.368 | 0.113 | 11.08 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 5.071 | 0.091 | 9.00 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 1.407 | 0.061 | — |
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
| S34 DiD | absent |  | 4.737 | 0.083 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 4.737 | 0.083 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 4.079 | 0.092 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 3.764 | 0.079 | — |
| S51 Imai et al. sequential ignorability | violated | S51.2, S51.3, S51.5 | 3.386 | 0.075 | 3.38 |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | violated | S56.2, S56.4 | 3.302 | 0.058 | 3.89 |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `learned_status` was chosen by the people involved; it depends on `age`, `male` and `sbp`, and on the person's concern about sexual health. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 1.04} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The person's concern about sexual health, which was not recorded, raises both the chance of `learned_status` and `condoms`; {P1} and {P2} measure it only with error. | `T index += 1.04·U ;  Y += 0.93·U` | {"t_u": 1.04, "bu": 0.93} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S51 Imai et al. sequential ignorability

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S51.1 Positivity for treatment and mediator | Testable | no | | | | |
| S51.2 Treatment is unconfounded given X | Untestable | **yes** | The person's concern about sexual health, which was not recorded, raises both the chance of `learned_status` and `condoms`; {P1} and {P2} measure it only with error. | `T index += 1.04·U ;  Y += 0.93·U` | {"t_u": 1.04, "bu": 0.93} | description |
| S51.3 Mediator is unconfounded given treatment and X | Untestable | **yes** | The person's attitude to risk, which was not recorded, moves both `knowledge` and `condoms`. | `M += 0.8·W ;  Y += 0.65·W` | {"m_w": 0.8, "y_w": 0.65} | description |
| S51.4 Cross-world independence: Y(t, m) ⫫ M(t′) | X | Untestable | no | | | | |
| S51.5 No mediator-outcome confounder is affected by treatment | Untestable | **yes** | `counselling_min` is changed by `learned_status` and then affects both `knowledge` and `condoms`: a mediator-outcome confounder that treatment itself moves. | `L = 0.65·T + … ;  M += 0.44·L ;  Y += 0.56·L` | {"l_t": 0.65, "l_m": 0.44, "l_y": 0.56} | description |
| S51.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S51.7 No interference between units | Untestable | no | | | | |

### S56 DiD mediation

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S56.1 Treatment affects the mediator | Testable | no | | | | |
| S56.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `learned_status` was chosen by the people involved; it depends on `age`, `male` and `sbp`, and on the person's concern about sexual health. | `` | {"t_mode": "index"} | description |
| S56.3 Treatment moves the mediator in the same direction for everyone | Untestable | no | | | | |
| S56.4 Without treatment, outcome trends would be parallel across groups defined by how the mediator responds | Untestable | **yes** | The person's attitude to risk, which was not recorded, drives how `knowledge` responds and matters for `condoms` but not equally for `condoms_base`: outcome trends differ across mediator groups. | `Y += 0.65·W ;  Ypre += 0.0·W` | {"y_w": 0.65, "y_w_pre": 0.0} | description |
| S56.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S56.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All people come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `condoms` is recorded for the same people as `learned_status`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `learned_status` from outside the person's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `learned_status` from outside the person's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `learned_status` from outside the person's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `learned_status` from outside the person's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `learned_status` from outside the person's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per person and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are person-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are person-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are person-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S55 IV mediation | No instrument is recorded: no variable shifts `learned_status` from outside the person's own choice. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- effect of T on M (difference in means): 1.19
- baseline outcome gap, treated minus untreated: 0.859

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.19 + 0.94(0.6·X1 + X2 − 0.45) + 1.04·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.65·T + 0.5·X1 + N(0,1)
M = 0.66·T + 0.4·X1 + 0·U + 0.8·W + 0.44·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.93·U + 0.65·W + 0.5·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.56·L + 0.6·M + εy
effect_i = 1.15 + 0.52·X2 + 0.52·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.93 − 0.66)·U + 0·W + (0.5 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.37·C1
Y0part and Ypre += 0.41·C1
irrelevant covariates N1 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A door-to-door HIV testing campaign in rural districts that offered small cash vouchers for collecting results. The data contain 6,000 rows.

`age`, `male`, `school_years`, `sbp` and `insured_before` were recorded at baseline, before `learned_status`. `learned_status` was chosen by the people and the staff working with them; the choice took account of `age`, `male` and `sbp`. The choice also depended on the person's concern about sexual health, which was not recorded. `knowledge` also depended on the person's attitude to risk, which was not recorded and which also shapes `condoms`. `condoms_base` is the same outcome as `condoms`, measured once earlier; it was measured before `learned_status` began. `counselling_min` and `knowledge` were measured after `learned_status` began and before `condoms`. `satisfaction` was recorded at the follow-up, at the same time as `condoms`.

The person's attitude to risk, which was not recorded, drives how `knowledge` responds and matters for `condoms` but not equally for `condoms_base`: outcome trends differ across mediator groups. `counselling_min` is changed by `learned_status` and then affects both `knowledge` and `condoms`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `school_years` | years of schooling |
| `sbp` | systolic blood pressure, mmHg |
| `insured_before` | insured in the year before (1 = yes) |
| `learned_status` | collected HIV test results (1 = yes) |
| `counselling_min` | counselling minutes received |
| `knowledge` | HIV-prevention knowledge score |
| `condoms_base` | condoms bought at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `condoms` | condoms bought at follow-up |

## Question

What is the average effect of collecting one's HIV test results on condoms bought at follow-up that does not run through HIV-prevention knowledge score, that is, with HIV-prevention knowledge score kept at the value it would take without the treatment?

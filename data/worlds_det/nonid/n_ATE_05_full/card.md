# n_ATE_05_full:  for ATE

**PASSED** verification after 1 attempt(s). Domain: water_norms. Archetype: xs. Generated deterministically by `idbench.det` (seed 1050048302, replicate 5); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies |  |
| Question | What is the average effect of receiving the social-comparison letter on summer water use across all households? |
| Truth | 34.0394 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'manip', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 35 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 59.953 | 1.030 | 8.39 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 49.533 | 0.865 | 5.97 |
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
| S34 DiD | absent |  | 45.478 | 0.737 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | violated | S39.2, S39.4 | 45.478 | 0.737 | 5.17 |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `letter` was chosen by the people involved; it depends on `hh_size`, `owner`, `home_sqm`, `income_k` and `heating_degree`, and on the household's conservation ethic. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.97} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The household's conservation ethic, which was not recorded, raises both the chance of `letter` and `water`; {P1} and {P2} measure it only with error. | `T index += 0.97·U ;  Y += 1.01·U` | {"t_u": 0.97, "bu": 1.01} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S39 DiD with strong assumptions

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S39.1 Observed group composition is stable over time | Testable | no | | | | |
| S39.2 Parallel trends without treatment | Untestable | **yes** | The household's conservation ethic, which was not recorded, matters more for `water` than it did for `water_prev`, and households where the household's conservation ethic is higher take `letter` more often: treated households were on a steeper path anyway. | `Ypre uses (1.01 − 0.64)·U ;  Y uses 1.01·U` | {"utrend": 0.64, "t_u": 0.97} | description |
| S39.3 No anticipation | Untestable | no | | | | |
| S39.4 An assumption extends effects from the treated to the untreated | Untestable | **yes** | The effect differs between the kinds of households that take `letter` and those that do not, so the effect on the treated does not extend to the rest. | `effect_i = 1.05 + 0.69·X2 + 0.52·U` | {"tau_x2": 0.69, "tau_u": 0.52} | description |
| S39.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S39.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All households come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `water` is recorded for the same households as `letter`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `letter` to `water` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `letter` from outside the household's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `letter` from outside the household's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `letter` from outside the household's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `letter` from outside the household's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `letter` from outside the household's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per household and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S41 Synthetic control | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are household-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `letter` to `water` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `letter` to `water` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `letter` to `water` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `letter` from outside the household's own choice. |
| S56 DiD mediation | No variable on the path from `letter` to `water` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- baseline outcome gap, treated minus untreated: 0.799

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.21 + 0.73(0.6·X1 + X2 − 0.45) + 0.97·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.66·T + 0.5·X1 + N(0,1)
M = 0.89·T + 0.4·X1 + 0·U + 0.57·W + 0.51·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.01·U + 0.76·W + 0.56·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.56·L + 0.44·M + εy
effect_i = 1.05 + 0.69·X2 + 0.52·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.01 − 0.64)·U + 0·W + (0.56 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.46·C1 + -0.44·C2 + 0.46·C3
Y0part and Ypre += 0.41·C1 + 0.43·C2 + 0.52·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A metropolitan water utility that mailed conservation messages during a drought. The data contain 6,000 rows.

`hh_size`, `owner`, `lot_k`, `home_sqm`, `income_k`, `heating_degree`, `home_age`, `occupants` and `pool` were recorded at baseline, before `letter`. `letter` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `owner`, `home_sqm`, `income_k` and `heating_degree`. The choice also depended on the household's conservation ethic, which was not recorded. `water_prev` is the same outcome as `water`, measured once earlier; it was measured before `letter` began. `survey_concern` was recorded at the follow-up, at the same time as `water`.

The effect differs between the kinds of households that take `letter` and those that do not, so the effect on the treated does not extend to the rest. The household's conservation ethic, which was not recorded, matters more for `water` than it did for `water_prev`, and households where the household's conservation ethic is higher take `letter` more often: treated households were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `owner` | owns the home (1 = yes) |
| `lot_k` | lot size, 1000 sq ft |
| `home_sqm` | floor area, m² |
| `income_k` | household income, $1000s |
| `heating_degree` | heating degree days, hundreds |
| `home_age` | age of the home, years |
| `occupants` | occupants |
| `pool` | has a pool (1 = yes) |
| `letter` | received the social-comparison letter (1 = yes) |
| `water_prev` | summer water use the year before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `water` | summer water use, 1000 gallons |

## Question

What is the average effect of receiving the social-comparison letter on summer water use across all households?

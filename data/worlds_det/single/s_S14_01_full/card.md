# s_S14_01_full: S14 for ATT

**PASSED** verification after 1 attempt(s). Domain: cookstoves. Archetype: xs. Generated deterministically by `idbench.det` (seed 302648217, replicate 1); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S14** Front-door adjustment |
| Question | What is the average effect of regular use of the improved stove on respiratory symptom score among the households who actually received it? |
| Truth | 1.4560 |
| Decoy violations picked (rotation) | {'iv': 'conf', 'rd': 'nojump', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 5 / 32 |

## Target

- **S14 Front-door adjustment**: estimate 1.302 (SE 0.088), z = 1.75. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 8.368 | 0.297 | 7.77 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 1.980 | 0.224 | 0.78 (imprecise) |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | **target** |  | 1.302 | 0.088 | — |
| S15 Proximal inference | violated | S15.2 | 0.713 | 0.252 | 0.99 (imprecise) |
| S16 IV | absent |  | 12.898 | 0.764 | — |
| S18 IV with homogeneity | absent |  | 12.898 | 0.764 | — |
| S19 IV with full support | absent |  | 12.898 | 0.764 | — |
| S20 IV with no always-takers | violated | S20.3, S20.2 | 12.898 | 0.764 | 4.99 |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 13.351 | 0.776 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | violated | S34.3, S34.2 | -0.779 | 0.195 | 3.81 |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | -0.779 | 0.195 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 4.179 | 0.296 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 0.594 | 0.219 | — |
| S51 Imai et al. sequential ignorability | absent |  | 0.659 | 0.202 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | -2.196 | 0.155 | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `uses` was chosen by the people involved; it depends on `hh_size`, `female_cook`, `home_age`, `heating_degree`, `home_sqm` and `offered`, and on the household's health. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.82} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The household's health, which was not recorded, raises both the chance of `uses` and `symptoms`; `lung_1` and `lung_2` measure it only with error. | `T index += 0.82·U ;  Y += 1.1·U` | {"t_u": 0.82, "bu": 1.1} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S15 Proximal inference

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S15.1 Proxies are related to treatment and outcome | Testable | no | | | | |
| S15.2 Proxy independence conditions hold | Untestable | **yes** | `lung_1`, the proxy meant to stand in for treatment selection, changes `symptoms` directly. | `Y += 0.37·P1` | {"y_p1": 0.37} | description |
| S15.3 Completeness conditions hold | Untestable | no | | | | |
| S15.4 A confounding bridge function exists | Untestable | no | | | | |
| S15.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S15.6 No interference between units | Untestable | no | | | | |

### S20 IV with no always-takers

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S20.1 Instrument affects treatment | Testable | no | | | | |
| S20.2 No treated units when the instrument is off | Testable | **yes** | Units without `offered` can still get `uses` (always-takers exist). | `P(T=1 | Z=0) > 0` | {"t_mode": "index"} | data |
| S20.3 Instrument is as good as random | Untestable | **yes** | `offered` was not handed out at random: households where the household's health, which was not recorded, is higher were more likely to get it, and the household's health also raises `symptoms`. | `P(Z=1) = σ(0.95·U)` | {"z_u": 0.95, "bu": 1.1} | description |
| S20.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S20.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S20.6 No interference between units | Untestable | no | | | | |

### S34 DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S34.1 Observed group composition is stable over time | Testable | no | | | | |
| S34.2 Parallel trends without treatment | Untestable | **yes** | `lung_1` affects `symptoms` but not `symptoms_base`, and it tracks the household's health, which also drives `uses`: the outcome changed differently for treated and untreated households. | `Y += 0.37·P1 (not in Ypre)` | {"y_p1": 0.37, "t_u": 0.82} | description |
| S34.3 No anticipation | Untestable | **yes** | `symptoms_base` was measured after `uses` was known, and treated households had already responded. | `Ypre += 0.5·T` | {"ant": 0.5} | description |
| S34.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S34.5 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All households come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `symptoms` is recorded for the same households as `uses`; there is no experimental sample with only short-term outcomes. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S35 Staggered DiD | There are two outcome measurements per household and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are household-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S55 IV mediation | No separate instrument for a mediator is recorded. |
| S56 DiD mediation | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 994.3
- P(T=1 | Z off): 0.271
- P(T=1 | Z on): 0.647
- effect of T on M (difference in means): 0.892
- corr(P1, T): 0.308
- baseline outcome gap, treated minus untreated: 1.873

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0.95·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.24 + 0.82(0.6·X1 + X2 − 0.45) + 0.82·U + 1.44·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0·T + 0.5·X1 + N(0,1)
M = 0.7·T + 0.4·X1 + 0·U + 0·W + 0.44·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.1·U + 0.69·W + 0.52·Rf + 0·Zc + 0·E + 0.37·P1 + 0·Z2 + 0.47·L + 0.52·M + εy
effect_i = 0 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.1 − 0)·U + 0·W + (0.52 − 0)·Rf + 0.5·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.45·C1 + -0.47·C2 + 0.38·C3
Y0part and Ypre += 0.56·C1 + 0.58·C2 + 0.58·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Rural households offered improved cookstoves, with repeated health measurements. The data contain 6,000 rows.

`hh_size`, `female_cook`, `income`, `home_age`, `heating_degree`, `home_sqm`, `pool` and `occupants` were recorded at baseline, before `uses`. `lung_1` and `lung_2` are two separate, imperfect measurements of the household's health, which itself is not recorded. `offered` records whether the household was offered an improved stove. `uses` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `female_cook`, `home_age`, `heating_degree`, `home_sqm` and `offered`. The choice also depended on the household's health, which was not recorded. `symptoms_base` is the same outcome as `symptoms`, measured once earlier; households learned their `uses` status before it was measured. `cook_hours` and `co` were measured after `uses` began and before `symptoms`. `survey_concern` was recorded at the follow-up, at the same time as `symptoms`. Apart from its effect on `uses`, `offered` has no effect on `symptoms`. No household is less likely to take `uses` because of `offered`. `uses` has the same effect on `symptoms` for every household. `uses` affects `symptoms` only through `co`. Nothing unrecorded affects both `co` and `symptoms`.

`offered` was not handed out at random: households where the household's health, which was not recorded, is higher were more likely to get it, and the household's health also raises `symptoms`. `lung_1` affects `symptoms` but not `symptoms_base`, and it tracks the household's health, which also drives `uses`: the outcome changed differently for treated and untreated households. `lung_1`, the proxy meant to stand in for treatment selection, changes `symptoms` directly. `symptoms_base` was measured after `uses` was known, and treated households had already responded.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_cook` | primary cook is a woman (1 = yes) |
| `income` | monthly income index |
| `home_age` | age of the home, years |
| `heating_degree` | heating degree days, hundreds |
| `home_sqm` | floor area, m² |
| `pool` | has a pool (1 = yes) |
| `occupants` | occupants |
| `lung_1` | lung function, first test |
| `lung_2` | lung function, second test |
| `offered` | offered an improved stove (1 = yes) |
| `uses` | uses the stove regularly (1 = yes) |
| `cook_hours` | daily hours cooking |
| `co` | exhaled carbon monoxide, ppm |
| `symptoms_base` | respiratory symptoms at baseline |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `symptoms` | respiratory symptom score |

## Question

What is the average effect of regular use of the improved stove on respiratory symptom score among the households who actually received it?

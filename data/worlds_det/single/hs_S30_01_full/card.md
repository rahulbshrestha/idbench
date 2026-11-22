# hs_S30_01_full: S30 for LATE

**PASSED** verification after 1 attempt(s). Domain: after_midnight. Archetype: xs. Generated deterministically by `idbench.det` (seed 2201495509, replicate 1); no language model was used.

| Field | Value |
|---|---|
| Estimand | **LATE**: Local Average Treatment Effect (LATE) |
| Target strategies | **S30** Fuzzy RDD |
| Question | What is the average effect of an extra night in hospital on newborn health index at 30 days among the newborns at the threshold value 0.0 of the birth time relative to midnight who would receive the treatment (an extra night in hospital) if they were above the threshold, and would not receive it otherwise? |
| Truth | 21.7408 |
| Decoy violations picked (rotation) | {'iv': 'conf', 'rd': 'protected', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 35 |

## Target

- **S30 Fuzzy RDD**: estimate 29.085 (SE 11.406), z = 0.64. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 38.653 | 1.894 | 2.98 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 24.994 | 1.398 | 0.78 (imprecise) |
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
| S29 Sharp RDD | absent |  | 12.210 | 6.107 | — |
| S30 Fuzzy RDD | **target** |  | 29.085 | 11.406 | — |
| S31 Local randomization RDD | absent |  | 36.494 | 10.881 | — |
| S32 RDD with strong assumptions | absent |  | 12.210 | 6.107 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `extra_night` was chosen by the people involved; it depends on `mother_age`, `first_birth`, `n_meds`, `household_size`, `distance_km`, `insured_before` and whether `minutes_from_midnight` is at or above the cutoff 0.0, and on the mother's underlying health. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.495} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The mother's underlying health, which was not recorded, raises both the chance of `extra_night` and `health_30d`; {P1} and {P2} measure it only with error. | `T index += 0.495·U ;  Y += 1.1·U` | {"t_u": 0.495, "bu": 1.1} | description |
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
| S12 Transportability | All newborns come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `health_30d` is recorded for the same newborns as `extra_night`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `extra_night` to `health_30d` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `extra_night` from outside the newborn's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `extra_night` from outside the newborn's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `extra_night` from outside the newborn's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `extra_night` from outside the newborn's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `extra_night` from outside the newborn's own choice. |
| S29 Sharp RDD | Identifies a different estimand (CATE), not the one asked for. |
| S31 Local randomization RDD | Identifies a different estimand (CATE), not the one asked for. |
| S32 RDD with strong assumptions | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S34 DiD | `health_30d` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per newborn and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `health_30d` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are newborn-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are newborn-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are newborn-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `extra_night` to `health_30d` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `extra_night` to `health_30d` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `extra_night` to `health_30d` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `extra_night` from outside the newborn's own choice. |
| S56 DiD mediation | No variable on the path from `extra_night` to `health_30d` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- jump in P(T) at the cutoff (|R| < 0.25): 0.495
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 1.02

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.16 + 0.89(0.6·X1 + X2 − 0.45) + 0.495·U + 1.58·s·Zc + 2.63(E − 0.5) + logistic > 0}
L = 0.7·T + 0.5·X1 + N(0,1)
M = 0.8·T + 0.4·X1 + 0·U + 0.405·W + 0.57·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.1·U + 0.71·W + 0.44·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.47·L + 0.55·M + εy
effect_i = 0.88 + 0.64·X2 + 0.49·U + 0.47·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.1 − 0)·U + 0·W + (0.44 − 0)·Rf + 0.295·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.43·C1 + -0.47·C2 + 0.39·C3 + -0.43·C4
Y0part and Ypre += 0.52·C1 + 0.56·C2 + 0.45·C3 + 0.45·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.41·(X1² − 1);  Y0part and Ypre += 0.83·(X1² − 1) + 0.83·X3·(X2 − 0.45)
```

## Description the tested model sees

Hospital discharge records in which an extra insured night depends on whether a birth falls after midnight. The data contain 1,500 rows.

`mother_age`, `first_birth`, `gestation`, `n_meds`, `household_size`, `distance_km`, `insured_before`, `bmi`, `smoker` and `sbp` were recorded at baseline, before `extra_night`. `minutes_from_midnight` measures birth time relative to midnight (0.0), the point at which insurers count an additional night. `extra_night` was chosen by the newborns and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the mother's underlying health, which was not recorded. `satisfaction` comes from the follow-up survey. Nothing else changes for newborns at the cutoff of `minutes_from_midnight`.



## Variables

| Column | Meaning |
|---|---|
| `mother_age` | mother's age |
| `first_birth` | first birth (1 = yes) |
| `gestation` | gestation, weeks |
| `n_meds` | regular medications |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `insured_before` | insured in the year before (1 = yes) |
| `bmi` | body-mass index |
| `smoker` | current smoker (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `minutes_from_midnight` | birth time relative to midnight, minutes |
| `extra_night` | stayed an extra night (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_30d` | newborn health index at 30 days |

## Question

What is the average effect of an extra night in hospital on newborn health index at 30 days among the newborns at the threshold value 0.0 of the birth time relative to midnight who would receive the treatment (an extra night in hospital) if they were above the threshold, and would not receive it otherwise?

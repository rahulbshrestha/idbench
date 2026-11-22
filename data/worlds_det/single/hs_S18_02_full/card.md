# hs_S18_02_full: S18 for ATE

**PASSED** verification after 1 attempt(s). Domain: chlorine. Archetype: xs. Generated deterministically by `idbench.det` (seed 2772766176, replicate 2); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S18** IV with homogeneity |
| Question | What is the average effect of treating drinking water with chlorine on child illness days in the past month across all households? |
| Truth | 2.8836 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'other', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 33 |

## Target

- **S18 IV with homogeneity**: estimate 3.373 (SE 0.804), z = 0.61. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 5.317 | 0.183 | 4.43 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 3.560 | 0.165 | 1.37 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 3.373 | 0.804 | — |
| S18 IV with homogeneity | **target** |  | 3.373 | 0.804 | — |
| S19 IV with full support | violated | S19.2 | 3.373 | 0.804 | 0.20 (imprecise) |
| S20 IV with no always-takers | absent |  | 3.373 | 0.804 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 3.229 | 0.868 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 3.076 | 0.168 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | violated | S39.2 | 3.076 | 0.168 | 0.38 (imprecise) |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `treated_water` was chosen by the people involved; it depends on `hh_size`, `child_under5`, `sbp`, `n_meds` and `free_bottle`, and on the household's concern about water quality. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.525} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The household's concern about water quality, which was not recorded, raises both the chance of `treated_water` and `illness_days`; {P1} and {P2} measure it only with error. | `T index += 0.525·U ;  Y += 1.09·U` | {"t_u": 0.525, "bu": 1.09} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S19 IV with full support

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S19.1 Instrument affects treatment | Testable | no | | | | |
| S19.2 Treatment probability reaches 0 and 1 across instrument values | Testable | **yes** | At every value of `free_bottle` some households take `treated_water` and some do not; the treatment probability never reaches 0 or 1. | `0 < P(T=1 | Z=z) < 1 for all z` | {"z_kind": "binary", "t_z": 1.37} | data |
| S19.3 Instrument is as good as random | Untestable | no | | | | |
| S19.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S19.5 Monotonicity: no defiers | Untestable | no | | | | |
| S19.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S19.7 No interference between units | Untestable | no | | | | |

### S39 DiD with strong assumptions

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S39.1 Observed group composition is stable over time | Testable | no | | | | |
| S39.2 Parallel trends without treatment | Untestable | **yes** | The household's concern about water quality, which was not recorded, matters more for `illness_days` than it did for `illness_base`, and households where the household's concern about water quality is higher take `treated_water` more often: treated households were on a steeper path anyway. | `Ypre uses (1.09 − 0.33)·U ;  Y uses 1.09·U` | {"utrend": 0.33, "t_u": 0.525} | description |
| S39.3 No anticipation | Untestable | no | | | | |
| S39.4 An assumption extends effects from the treated to the untreated | Untestable | no | | | | |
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
| S13 Surrogate index | `illness_days` is recorded for the same households as `treated_water`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `treated_water` to `illness_days` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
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
| S49 Randomized treatment and mediator | No variable on the path from `treated_water` to `illness_days` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `treated_water` to `illness_days` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `treated_water` to `illness_days` is recorded. |
| S55 IV mediation | No variable on the path from `treated_water` to `illness_days` is recorded. |
| S56 DiD mediation | No variable on the path from `treated_water` to `illness_days` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 121.5
- P(T=1 | Z off): 0.319
- P(T=1 | Z on): 0.592
- baseline outcome gap, treated minus untreated: 1.229

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.18 + 0.94(0.6·X1 + X2 − 0.45) + 0.525·U + 1.37·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.57·T + 0.5·X1 + N(0,1)
M = 0.79·T + 0.4·X1 + 0·U + 0.315·W + 0.6·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.09·U + 0.61·W + 0.43·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.43·L + 0.51·M + εy
effect_i = 1.1 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.09 − 0.33)·U + 0·W + (0.43 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.4·C1 + -0.47·C2
Y0part and Ypre += 0.58·C1 + 0.43·C2
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.41·(X1² − 1);  Y0part and Ypre += 0.77·(X1² − 1) + 0.77·X3·(X2 − 0.45)
```

## Description the tested model sees

A door-to-door marketing study of a chlorine water disinfectant sold at randomly varied prices. The data contain 1,500 rows.

`hh_size`, `child_under5`, `water_dist`, `sbp`, `n_meds`, `bmi` and `smoker` were recorded at baseline, before `treated_water`. `free_bottle` records whether the household was offered the disinfectant for free. It was determined by chance. `treated_water` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the household's concern about water quality, which was not recorded. `illness_base` is the same outcome as `illness_days`, measured once earlier; it was measured before `treated_water` began. `satisfaction` comes from the follow-up survey. Apart from its effect on `treated_water`, `free_bottle` has no effect on `illness_days`. No household is less likely to take `treated_water` because of `free_bottle`. `treated_water` has the same effect on `illness_days` for every household.

The household's concern about water quality, which was not recorded, matters more for `illness_days` than it did for `illness_base`, and households where the household's concern about water quality is higher take `treated_water` more often: treated households were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `child_under5` | has a child under five (1 = yes) |
| `water_dist` | minutes to the water source |
| `sbp` | systolic blood pressure, mmHg |
| `n_meds` | regular medications |
| `bmi` | body-mass index |
| `smoker` | current smoker (1 = yes) |
| `free_bottle` | offered the disinfectant free (1 = yes) |
| `treated_water` | chlorine detected in stored water (1 = yes) |
| `illness_base` | child illness days at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `illness_days` | child illness days in the past month |

## Question

What is the average effect of treating drinking water with chlorine on child illness days in the past month across all households?

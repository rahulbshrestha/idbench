# s_S15_09_full: S15 for ATE

**PASSED** verification after 1 attempt(s). Domain: springs. Archetype: xs. Generated deterministically by `idbench.det` (seed 2758665422, replicate 9); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S15** Proximal inference |
| Question | What is the average effect of drawing water mainly from the protected spring on child diarrhoea days in the past month across all households? |
| Truth | 2.9909 |
| Decoy violations picked (rotation) | {'iv': 'excl', 'rd': 'manip', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 5 / 32 |

## Target

- **S15 Proximal inference**: estimate 2.819 (SE 0.104), z = 1.65. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 5.641 | 0.107 | 8.23 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 3.131 | 0.089 | 0.53 ⚠ close to truth |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | **target** |  | 2.819 | 0.104 | — |
| S16 IV | absent |  | 6.875 | 0.463 | — |
| S18 IV with homogeneity | violated | S18.3, S18.5 | 6.875 | 0.463 | 2.79 |
| S19 IV with full support | violated | S19.4, S19.2 | 6.875 | 0.463 | 2.79 |
| S20 IV with no always-takers | absent |  | 6.875 | 0.463 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 7.020 | 0.558 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 2.063 | 0.090 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | violated | S39.3, S39.2, S39.4 | 2.063 | 0.090 | 3.44 |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `uses_spring` was chosen by the people involved; it depends on `hh_size`, `female_head`, `sbp`, `distance_km`, `bmi` and `area_protected`, and on the household's hygiene practices. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.9} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The household's hygiene practices, which was not recorded, raises both the chance of `uses_spring` and `diarrhea_days`; `hygiene_v1` and `hygiene_v2` measure it only with error. | `T index += 0.9·U ;  Y += 1.03·U` | {"t_u": 0.9, "bu": 1.03} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S18 IV with homogeneity

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S18.1 Instrument affects treatment | Testable | no | | | | |
| S18.2 Instrument is as good as random | Untestable | no | | | | |
| S18.3 Exclusion: instrument affects the outcome only through treatment | Untestable | **yes** | `area_protected` changes `diarrhea_days` directly, whether or not the household takes `uses_spring`. | `Y += 0.69·Z` | {"y_z": 0.69} | description |
| S18.4 Monotonicity: no defiers | Untestable | no | | | | |
| S18.5 Effect homogeneity conditions hold | Untestable | **yes** | The effect differs across households (it varies with `female_head`), so the complier effect is not the population effect. | `effect_i = 0.83 + 0.56·X2 + 0.0·U + 0.0·R + 0.0·(Y0_i − mean)` | {"tau_x2": 0.56, "tau_u": 0.0, "tau_r": 0.0, "tau_rank": 0.0} | description |
| S18.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S18.7 No interference between units | Untestable | no | | | | |

### S19 IV with full support

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S19.1 Instrument affects treatment | Testable | no | | | | |
| S19.2 Treatment probability reaches 0 and 1 across instrument values | Testable | **yes** | At every value of `area_protected` some households take `uses_spring` and some do not; the treatment probability never reaches 0 or 1. | `0 < P(T=1 | Z=z) < 1 for all z` | {"z_kind": "binary", "t_z": 1.56} | data |
| S19.3 Instrument is as good as random | Untestable | no | | | | |
| S19.4 Exclusion: instrument affects the outcome only through treatment | Untestable | **yes** | `area_protected` changes `diarrhea_days` directly, whether or not the household takes `uses_spring`. | `Y += 0.69·Z` | {"y_z": 0.69} | description |
| S19.5 Monotonicity: no defiers | Untestable | no | | | | |
| S19.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S19.7 No interference between units | Untestable | no | | | | |

### S39 DiD with strong assumptions

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S39.1 Observed group composition is stable over time | Testable | no | | | | |
| S39.2 Parallel trends without treatment | Untestable | **yes** | `area_protected` affects `diarrhea_days` but not `diarrhea_base`, and it also drives `uses_spring`: the outcome changed differently for treated and untreated households. | `Y += 0.69·Z (not in Ypre)` | {"y_z": 0.69, "t_z": 1.56} | description |
| S39.3 No anticipation | Untestable | **yes** | `diarrhea_base` was measured after `uses_spring` was known, and treated households had already responded. | `Ypre += 0.66·T` | {"ant": 0.66} | description |
| S39.4 An assumption extends effects from the treated to the untreated | Untestable | **yes** | The effect differs between the kinds of households that take `uses_spring` and those that do not, so the effect on the treated does not extend to the rest. | `effect_i = 0.83 + 0.56·X2 + 0.0·U` | {"tau_x2": 0.56, "tau_u": 0.0} | description |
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
| S13 Surrogate index | `diarrhea_days` is recorded for the same households as `uses_spring`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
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
| S49 Randomized treatment and mediator | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S55 IV mediation | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S56 DiD mediation | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 504.8
- P(T=1 | Z off): 0.331
- P(T=1 | Z on): 0.61
- corr(P1, T): 0.254
- baseline outcome gap, treated minus untreated: 1.954

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.2 + 0.88(0.6·X1 + X2 − 0.45) + 0.9·U + 1.56·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.72·T + 0.5·X1 + N(0,1)
M = 0.73·T + 0.4·X1 + 0·U + 0.81·W + 0.54·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.03·U + 0.71·W + 0.46·Rf + 0.69·Zc + 0·E + 0·P1 + 0·Z2 + 0.49·L + 0.5·M + εy
effect_i = 0.83 + 0.56·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.03 − 0)·U + 0·W + (0.46 − 0)·Rf + 0.66·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.39·C1 + -0.42·C2 + 0.37·C3
Y0part and Ypre += 0.54·C1 + 0.47·C2 + 0.43·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A rural water programme that protected natural springs in some areas and tracked household water use and child health. The data contain 6,000 rows.

`hh_size`, `female_head`, `ecoli_base`, `sbp`, `distance_km`, `bmi`, `insured_before` and `n_meds` were recorded at baseline, before `uses_spring`. `hygiene_v1` and `hygiene_v2` are two separate, imperfect measurements of the household's hygiene practices, which itself is not recorded. `area_protected` records whether the spring nearest the household was among those protected. It was determined by chance. `uses_spring` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `female_head`, `sbp`, `distance_km`, `bmi` and `area_protected`. The choice also depended on the household's hygiene practices, which was not recorded. `diarrhea_base` is the same outcome as `diarrhea_days`, measured once earlier; households learned their `uses_spring` status before it was measured. `satisfaction` was recorded at the follow-up, at the same time as `diarrhea_days`. No household is less likely to take `uses_spring` because of `area_protected`. `hygiene_v1` and `hygiene_v2` have no effect on `diarrhea_days` themselves.

`area_protected` affects `diarrhea_days` but not `diarrhea_base`, and it also drives `uses_spring`: the outcome changed differently for treated and untreated households. The effect differs between the kinds of households that take `uses_spring` and those that do not, so the effect on the treated does not extend to the rest. The effect differs across households (it varies with `female_head`), so the complier effect is not the population effect. `diarrhea_base` was measured after `uses_spring` was known, and treated households had already responded. `area_protected` changes `diarrhea_days` directly, whether or not the household takes `uses_spring`.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed household (1 = yes) |
| `ecoli_base` | E. coli at the home water source, log |
| `sbp` | systolic blood pressure, mmHg |
| `distance_km` | km to the nearest clinic |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `n_meds` | regular medications |
| `hygiene_v1` | enumerator hygiene rating, visit 1 |
| `hygiene_v2` | enumerator hygiene rating, visit 2 |
| `area_protected` | the spring in the household's area was protected (1 = yes) |
| `uses_spring` | collects water mainly from the protected spring (1 = yes) |
| `diarrhea_base` | child diarrhoea days at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `diarrhea_days` | child diarrhoea days in the past month |

## Question

What is the average effect of drawing water mainly from the protected spring on child diarrhoea days in the past month across all households?

# s_S18_05_full: S18 for ATE

**PASSED** verification after 1 attempt(s). Domain: reservations. Archetype: xs. Generated deterministically by `idbench.det` (seed 1605464120, replicate 5); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S18** IV with homogeneity |
| Question | What is the average effect of having a woman as council head on drinking-water investment index across all village councils? |
| Truth | 18.3454 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'other', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 5 / 32 |

## Target

- **S18 IV with homogeneity**: estimate 18.662 (SE 2.637), z = 0.12. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 31.145 | 0.636 | 6.71 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 27.423 | 0.488 | 6.20 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | violated | S14.3, S14.5 | 10.000 | 0.317 | 8.78 |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 18.662 | 2.637 | — |
| S18 IV with homogeneity | **target** |  | 18.662 | 2.637 | — |
| S19 IV with full support | violated | S19.2 | 18.662 | 2.637 | 0.04 ⚠ close to truth |
| S20 IV with no always-takers | absent |  | 18.662 | 2.637 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 17.160 | 4.390 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 13.560 | 0.390 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | violated | S39.3 | 13.560 | 0.390 | 4.09 |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 16.475 | 0.485 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 18.728 | 0.420 | — |
| S51 Imai et al. sequential ignorability | absent |  | 16.130 | 0.433 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | 3.826 | 0.275 | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `woman_head` was chosen by the people involved; it depends on `pop_k`, `sc_majority`, `union_hh`, `church`, `registered_years` and `reserved`, and on the village's civic capacity. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.93} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The village's civic capacity, which was not recorded, raises both the chance of `woman_head` and `water`; {P1} and {P2} measure it only with error. | `T index += 0.93·U ;  Y += 1.04·U` | {"t_u": 0.93, "bu": 1.04} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S14 Front-door adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S14.1 Treatment affects the mediator | Testable | no | | | | |
| S14.2 Positivity for treatment and mediator | Testable | no | | | | |
| S14.3 Mediator fully carries the effect | Untestable | **yes** | `woman_head` changes `water` through routes other than `women_meetings`, including through `grievances`. | `Y += T·(1.03 + …) in addition to 0.41·M` | {"tau": 1.03, "l_t": 0.66, "l_y": 0.48} | description |
| S14.4 No unmeasured treatment-mediator confounding | Untestable | no | | | | |
| S14.5 No unmeasured mediator-outcome confounding, given treatment | Untestable | **yes** | The local women's organisations, which was not recorded, moves both `women_meetings` and `water`. | `M += 0.7·W ;  Y += 0.62·W` | {"m_w": 0.7, "y_w": 0.62} | description |
| S14.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S14.7 No interference between units | Untestable | no | | | | |

### S19 IV with full support

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S19.1 Instrument affects treatment | Testable | no | | | | |
| S19.2 Treatment probability reaches 0 and 1 across instrument values | Testable | **yes** | At every value of `reserved` some village councils take `woman_head` and some do not; the treatment probability never reaches 0 or 1. | `0 < P(T=1 | Z=z) < 1 for all z` | {"z_kind": "binary", "t_z": 1.39} | data |
| S19.3 Instrument is as good as random | Untestable | no | | | | |
| S19.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S19.5 Monotonicity: no defiers | Untestable | no | | | | |
| S19.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S19.7 No interference between units | Untestable | no | | | | |

### S39 DiD with strong assumptions

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S39.1 Observed group composition is stable over time | Testable | no | | | | |
| S39.2 Parallel trends without treatment | Untestable | no | | | | |
| S39.3 No anticipation | Untestable | **yes** | `water_prev` was measured after `woman_head` was known, and treated village councils had already responded. | `Ypre += 0.53·T` | {"ant": 0.53} | description |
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
| S12 Transportability | All village councils come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `water` is recorded for the same village councils as `woman_head`; there is no experimental sample with only short-term outcomes. |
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
| S35 Staggered DiD | There are two outcome measurements per village council and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S41 Synthetic control | The data are village council-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are village council-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are village council-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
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

- first_stage_F (Z on T): 438.7
- P(T=1 | Z off): 0.32
- P(T=1 | Z on): 0.58
- effect of T on M (difference in means): 1.376
- baseline outcome gap, treated minus untreated: 1.64

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.19 + 0.64(0.6·X1 + X2 − 0.45) + 0.93·U + 1.39·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.66·T + 0.5·X1 + N(0,1)
M = 0.82·T + 0.4·X1 + 0·U + 0.7·W + 0.56·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.04·U + 0.62·W + 0.41·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.48·L + 0.41·M + εy
effect_i = 1.03 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.04 − 0)·U + 0·W + (0.41 − 0)·Rf + 0.53·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.35·C1 + -0.47·C2 + 0.34·C3
Y0part and Ypre += 0.42·C1 + 0.54·C2 + 0.4·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Village councils in a state where the council head's seat was reserved for a woman in some councils. The data contain 6,000 rows.

`pop_k`, `sc_majority`, `literacy`, `union_hh`, `church`, `registered_years`, `homeowner` and `news_days` were recorded at baseline, before `woman_head`. `reserved` records whether the seat of the village council head was reserved for a woman in the rotation. It was determined by chance. `woman_head` was chosen by the village councils and the staff working with them; the choice took account of `pop_k`, `sc_majority`, `union_hh`, `church`, `registered_years` and `reserved`. The choice also depended on the village's civic capacity, which was not recorded. `women_meetings` also depended on the local women's organisations, which was not recorded and which also shapes `water`. `water_prev` is the same outcome as `water`, measured once earlier; village councils learned their `woman_head` status before it was measured. `grievances` and `women_meetings` were measured after `woman_head` began and before `water`. `interest_followup` was recorded at the follow-up, at the same time as `water`. Apart from its effect on `woman_head`, `reserved` has no effect on `water`. No village council is less likely to take `woman_head` because of `reserved`. `woman_head` has the same effect on `water` for every village council. Without `woman_head`, the change from `water_prev` to `water` would on average have been the same for village councils that took `woman_head` as for comparable village councils that did not.

`water_prev` was measured after `woman_head` was known, and treated village councils had already responded. `woman_head` changes `water` through routes other than `women_meetings`, including through `grievances`.

## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `sc_majority` | scheduled-caste majority (1 = yes) |
| `literacy` | literacy rate, % |
| `union_hh` | union household (1 = yes) |
| `church` | attends religious services weekly (1 = yes) |
| `registered_years` | years registered to vote |
| `homeowner` | owns a home (1 = yes) |
| `news_days` | days a week following the news |
| `reserved` | seat reserved for a woman (1 = yes) |
| `woman_head` | council headed by a woman (1 = yes) |
| `grievances` | grievances raised by women |
| `women_meetings` | women's attendance at meetings, % |
| `water_prev` | drinking-water investment before |
| `interest_followup` | political interest at follow-up, 1–4 |
| `water` | drinking-water investment index |

## Question

What is the average effect of having a woman as council head on drinking-water investment index across all village councils?

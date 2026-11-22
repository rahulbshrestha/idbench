# s_S7_00_full: S7 for ATE

**PASSED** verification after 1 attempt(s). Domain: cbt. Archetype: xs. Generated deterministically by `idbench.det` (seed 822392123, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S7** Backdoor adjustment |
| Question | What is the average effect of completing the therapy programme on antisocial-behaviour index at 12 months across all young men? |
| Truth | 17.3761 |
| Decoy violations picked (rotation) | {'iv': 'excl', 'rd': 'nojump', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 5 / 32 |

## Target

- **S7 Backdoor adjustment**: estimate 17.195 (SE 0.685), z = 0.27. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 27.332 | 0.724 | 4.58 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | **target** |  | 17.195 | 0.685 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | violated | S14.3, S14.5 | 8.614 | 0.421 | 6.94 |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 42.566 | 3.047 | — |
| S18 IV with homogeneity | violated | S18.3, S18.5 | 42.566 | 3.047 | 2.76 |
| S19 IV with full support | violated | S19.4, S19.2 | 42.566 | 3.047 | 2.76 |
| S20 IV with no always-takers | absent |  | 42.566 | 3.047 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 49.209 | 4.938 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 11.806 | 0.575 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | violated | S39.3, S39.2, S39.4 | 11.806 | 0.575 | 3.23 |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 12.588 | 0.708 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 9.172 | 0.642 | — |
| S51 Imai et al. sequential ignorability | absent |  | 8.261 | 0.651 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | 2.595 | 0.404 | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `completed` was chosen by the people involved; it depends on `age`, `married`, `gang_area`, `neighbourhood_crime`, `age_first_arrest` and `offered`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S14 Front-door adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S14.1 Treatment affects the mediator | Testable | no | | | | |
| S14.2 Positivity for treatment and mediator | Testable | no | | | | |
| S14.3 Mediator fully carries the effect | Untestable | **yes** | `completed` changes `antisocial` through routes other than `self_control`, including through `hours_work`. | `Y += T·(0.87 + …) in addition to 0.43·M` | {"tau": 0.87, "l_t": 0.5, "l_y": 0.46} | description |
| S14.4 No unmeasured treatment-mediator confounding | Untestable | no | | | | |
| S14.5 No unmeasured mediator-outcome confounding, given treatment | Untestable | **yes** | The man's peer network, which was not recorded, moves both `self_control` and `antisocial`. | `M += 0.7·W ;  Y += 0.84·W` | {"m_w": 0.7, "y_w": 0.84} | description |
| S14.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S14.7 No interference between units | Untestable | no | | | | |

### S18 IV with homogeneity

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S18.1 Instrument affects treatment | Testable | no | | | | |
| S18.2 Instrument is as good as random | Untestable | no | | | | |
| S18.3 Exclusion: instrument affects the outcome only through treatment | Untestable | **yes** | `offered` changes `antisocial` directly, whether or not the young man takes `completed`. | `Y += 0.63·Z` | {"y_z": 0.63} | description |
| S18.4 Monotonicity: no defiers | Untestable | no | | | | |
| S18.5 Effect homogeneity conditions hold | Untestable | **yes** | The effect differs across young men (it varies with `married` and the man's impulsivity), so the complier effect is not the population effect. | `effect_i = 0.87 + 0.51·X2 + 0.41·U + 0.0·R + 0.0·(Y0_i − mean)` | {"tau_x2": 0.51, "tau_u": 0.41, "tau_r": 0.0, "tau_rank": 0.0} | description |
| S18.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S18.7 No interference between units | Untestable | no | | | | |

### S19 IV with full support

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S19.1 Instrument affects treatment | Testable | no | | | | |
| S19.2 Treatment probability reaches 0 and 1 across instrument values | Testable | **yes** | At every value of `offered` some young men take `completed` and some do not; the treatment probability never reaches 0 or 1. | `0 < P(T=1 | Z=z) < 1 for all z` | {"z_kind": "binary", "t_z": 1.32} | data |
| S19.3 Instrument is as good as random | Untestable | no | | | | |
| S19.4 Exclusion: instrument affects the outcome only through treatment | Untestable | **yes** | `offered` changes `antisocial` directly, whether or not the young man takes `completed`. | `Y += 0.63·Z` | {"y_z": 0.63} | description |
| S19.5 Monotonicity: no defiers | Untestable | no | | | | |
| S19.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S19.7 No interference between units | Untestable | no | | | | |

### S39 DiD with strong assumptions

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S39.1 Observed group composition is stable over time | Testable | no | | | | |
| S39.2 Parallel trends without treatment | Untestable | **yes** | `offered` affects `antisocial` but not `antisocial_base`, and it also drives `completed`: the outcome changed differently for treated and untreated young men. | `Y += 0.63·Z (not in Ypre)` | {"y_z": 0.63, "t_z": 1.32} | description |
| S39.3 No anticipation | Untestable | **yes** | `antisocial_base` was measured after `completed` was known, and treated young men had already responded. | `Ypre += 0.63·T` | {"ant": 0.63} | description |
| S39.4 An assumption extends effects from the treated to the untreated | Untestable | **yes** | The effect differs between the kinds of young men that take `completed` and those that do not, so the effect on the treated does not extend to the rest. | `effect_i = 0.87 + 0.51·X2 + 0.41·U` | {"tau_x2": 0.51, "tau_u": 0.41} | description |
| S39.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S39.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All young men come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `antisocial` is recorded for the same young men as `completed`; there is no experimental sample with only short-term outcomes. |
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
| S35 Staggered DiD | There are two outcome measurements per young man and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S41 Synthetic control | The data are young man-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are young man-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are young man-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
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

- first_stage_F (Z on T): 512.6
- P(T=1 | Z off): 0.35
- P(T=1 | Z on): 0.631
- effect of T on M (difference in means): 1.242
- baseline outcome gap, treated minus untreated: 1.186

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.23 + 0.8(0.6·X1 + X2 − 0.45) + 0·U + 1.32·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.5·T + 0.5·X1 + N(0,1)
M = 0.69·T + 0.4·X1 + 0·U + 0.7·W + 0.52·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.17·U + 0.84·W + 0.43·Rf + 0.63·Zc + 0·E + 0·P1 + 0·Z2 + 0.46·L + 0.43·M + εy
effect_i = 0.87 + 0.51·X2 + 0.41·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.17 − 0)·U + 0·W + (0.43 − 0)·Rf + 0.63·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.45·C1 + -0.36·C2 + 0.36·C3
Y0part and Ypre += 0.44·C1 + 0.6·C2 + 0.59·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A programme for high-risk young men that offered group therapy and, separately, cash grants. The data contain 6,000 rows.

`age`, `married`, `drug_use`, `gang_area`, `neighbourhood_crime`, `age_first_arrest`, `prior_arrests` and `employed_before` were recorded at baseline, before `completed`. `offered` records whether the young man was offered the therapy. It was determined by chance. `completed` was chosen by the young men and the staff working with them; the choice took account of `age`, `married`, `gang_area`, `neighbourhood_crime`, `age_first_arrest` and `offered`. Nothing else entered the choice. `self_control` also depended on the man's peer network, which was not recorded and which also shapes `antisocial`. `antisocial_base` is the same outcome as `antisocial`, measured once earlier; young men learned their `completed` status before it was measured. `hours_work` and `self_control` were measured after `completed` began and before `antisocial`. `police_contacts` was recorded at the follow-up, at the same time as `antisocial`. No young man is less likely to take `completed` because of `offered`.

`offered` changes `antisocial` directly, whether or not the young man takes `completed`. The effect differs between the kinds of young men that take `completed` and those that do not, so the effect on the treated does not extend to the rest. `offered` affects `antisocial` but not `antisocial_base`, and it also drives `completed`: the outcome changed differently for treated and untreated young men. The effect differs across young men (it varies with `married` and the man's impulsivity), so the complier effect is not the population effect. `antisocial_base` was measured after `completed` was known, and treated young men had already responded. `completed` changes `antisocial` through routes other than `self_control`, including through `hours_work`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `married` | married (1 = yes) |
| `drug_use` | drug-use score |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `age_first_arrest` | age at first arrest |
| `prior_arrests` | prior arrests |
| `employed_before` | employed in the year before (1 = yes) |
| `offered` | offered the therapy (1 = yes) |
| `completed` | completed eight weeks of therapy (1 = yes) |
| `hours_work` | weekly hours of legal work |
| `self_control` | self-control index |
| `antisocial_base` | antisocial-behaviour index at baseline |
| `police_contacts` | police contacts after baseline |
| `antisocial` | antisocial-behaviour index at 12 months |

## Question

What is the average effect of completing the therapy programme on antisocial-behaviour index at 12 months across all young men?

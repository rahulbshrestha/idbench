# m_ATE_08_full: S7 + S18 for ATE

**PASSED** verification after 1 attempt(s). Domain: pes. Archetype: xs. Generated deterministically by `idbench.det` (seed 3467119728, replicate 8); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S7** Backdoor adjustment, **S18** IV with homogeneity |
| Question | What is the average effect of not burning crop residue on share of fields burned across all farmers? |
| Truth | 42.1584 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'nojump', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 33 |

## Target

- **S7 Backdoor adjustment**: estimate 40.679 (SE 1.092), z = 1.35. Every assumption holds.
- **S18 IV with homogeneity**: estimate 48.073 (SE 4.260), z = 1.39. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 52.082 | 1.427 | 2.32 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | **target** |  | 40.679 | 1.092 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 48.073 | 4.260 | — |
| S18 IV with homogeneity | **target** |  | 48.073 | 4.260 | — |
| S19 IV with full support | violated | S19.2 | 48.073 | 4.260 | 0.46 (imprecise) |
| S20 IV with no always-takers | absent |  | 48.073 | 4.260 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 47.474 | 6.774 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 27.204 | 0.992 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | violated | S39.3 | 27.204 | 0.992 | 5.02 |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `complied` was chosen by the people involved; it depends on `farm_acres`, `owner`, `pool`, `home_age` and `offered`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S19 IV with full support

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S19.1 Instrument affects treatment | Testable | no | | | | |
| S19.2 Treatment probability reaches 0 and 1 across instrument values | Testable | **yes** | At every value of `offered` some farmers take `complied` and some do not; the treatment probability never reaches 0 or 1. | `0 < P(T=1 | Z=z) < 1 for all z` | {"z_kind": "binary", "t_z": 1.44} | data |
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
| S39.3 No anticipation | Untestable | **yes** | `burn_prev` was measured after `complied` was known, and treated farmers had already responded. | `Ypre += 0.7·T` | {"ant": 0.7} | description |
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
| S12 Transportability | All farmers come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `burned` is recorded for the same farmers as `complied`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `complied` to `burned` is recorded. |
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
| S35 Staggered DiD | There are two outcome measurements per farmer and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S41 Synthetic control | The data are farmer-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are farmer-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are farmer-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `complied` to `burned` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `complied` to `burned` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `complied` to `burned` is recorded. |
| S55 IV mediation | No variable on the path from `complied` to `burned` is recorded. |
| S56 DiD mediation | No variable on the path from `complied` to `burned` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 570.8
- P(T=1 | Z off): 0.335
- P(T=1 | Z on): 0.63
- baseline outcome gap, treated minus untreated: 1.006

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.24 + 0.84(0.6·X1 + X2 − 0.45) + 0·U + 1.44·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.56·T + 0.5·X1 + N(0,1)
M = 0.84·T + 0.4·X1 + 0·U + 0.62·W + 0.55·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.96·U + 0.76·W + 0.48·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.55·L + 0.54·M + εy
effect_i = 1.18 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.96 − 0)·U + 0·W + (0.48 − 0)·Rf + 0.7·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.39·C1 + -0.46·C2
Y0part and Ypre += 0.44·C1 + 0.58·C2
irrelevant covariates N1 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Farmers offered payments for not burning crop residue. The data contain 6,000 rows.

`farm_acres`, `owner`, `school_years`, `pool`, `home_age` and `home_sqm` were recorded at baseline, before `complied`. `offered` records whether the farmer was offered the payment contract. It was determined by chance. `complied` was chosen by the farmers and the staff working with them; the choice took account of `farm_acres`, `owner`, `pool`, `home_age` and `offered`. Nothing else entered the choice. `burn_prev` is the same outcome as `burned`, measured once earlier; farmers learned their `complied` status before it was measured. `survey_concern` was recorded at the follow-up, at the same time as `burned`. Apart from its effect on `complied`, `offered` has no effect on `burned`. No farmer is less likely to take `complied` because of `offered`. `complied` has the same effect on `burned` for every farmer. Without `complied`, the change from `burn_prev` to `burned` would on average have been the same for farmers that took `complied` as for comparable farmers that did not.

`burn_prev` was measured after `complied` was known, and treated farmers had already responded.

## Variables

| Column | Meaning |
|---|---|
| `farm_acres` | farm size, acres |
| `owner` | owns the land (1 = yes) |
| `school_years` | years of schooling |
| `pool` | has a pool (1 = yes) |
| `home_age` | age of the home, years |
| `home_sqm` | floor area, m² |
| `offered` | offered the payment contract (1 = yes) |
| `complied` | did not burn residue (1 = yes) |
| `burn_prev` | burned share the season before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `burned` | share of fields burned, % |

## Question

What is the average effect of not burning crop residue on share of fields burned across all farmers?

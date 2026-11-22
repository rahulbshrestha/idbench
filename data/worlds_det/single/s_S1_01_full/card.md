# s_S1_01_full: S1 for ATT

**PASSED** verification after 1 attempt(s). Domain: ezpass. Archetype: xs. Generated deterministically by `idbench.det` (seed 1667816049, replicate 1); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S1** Randomization |
| Question | What is the average effect of living within 2 km of a toll plaza on birth weight among the births who actually received it? |
| Truth | 1284.2148 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | S7 |
| Violated / absent | 1 / 35 |

## Target

- **S1 Randomization**: estimate 1208.125 (SE 43.530), z = 1.75. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | **target** |  | 1208.125 | 43.530 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 1233.445 | 32.176 | — |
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
| S34 DiD | violated | S34.3 | 954.333 | 26.341 | 4.17 |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 954.333 | 26.341 | — |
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

## Strategies implied by the target

- **S7**: Randomization implies conditional exchangeability, so backdoor adjustment (with any baseline set) holds too.

## How each strategy was violated

### S34 DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S34.1 Observed group composition is stable over time | Testable | no | | | | |
| S34.2 Parallel trends without treatment | Untestable | no | | | | |
| S34.3 No anticipation | Untestable | **yes** | `bw_sibling` was measured after `near_toll` was known, and treated births had already responded. | `Ypre += 0.57·T` | {"ant": 0.57} | description |
| S34.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S34.5 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All births come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `birth_weight` is recorded for the same births as `near_toll`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `near_toll` to `birth_weight` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `near_toll` from outside the birth's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `near_toll` from outside the birth's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `near_toll` from outside the birth's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `near_toll` from outside the birth's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `near_toll` from outside the birth's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S35 Staggered DiD | There are two outcome measurements per birth and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are birth-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are birth-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are birth-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `near_toll` to `birth_weight` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `near_toll` to `birth_weight` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `near_toll` to `birth_weight` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `near_toll` from outside the birth's own choice. |
| S56 DiD mediation | No variable on the path from `near_toll` to `birth_weight` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- baseline outcome gap, treated minus untreated: 0.525

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T ~ Bernoulli(0.47)
L = 0.68·T + 0.5·X1 + N(0,1)
M = 0.95·T + 0.4·X1 + 0·U + 0.6·W + 0.59·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.86·U + 0.72·W + 0.57·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.56·L + 0.56·M + εy
effect_i = 1.18 + 0.56·X2 + 0.46·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.86 − 0)·U + 0·W + (0.57 − 0)·Rf + 0.57·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.42·C1 + -0.42·C2
Y0part and Ypre += 0.6·C1 + 0.45·C2
irrelevant covariates N1 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Birth records for mothers living near highway toll plazas before and after electronic tolling. The data contain 6,000 rows.

`mother_age`, `smoker`, `school_years`, `heating_degree`, `pool` and `home_age` were recorded at baseline, before `near_toll`. `near_toll` was assigned by a computer-generated lottery. `bw_sibling` is the same outcome as `birth_weight`, measured once earlier; births learned their `near_toll` status before it was measured. `survey_concern` was recorded at the follow-up, at the same time as `birth_weight`. Without `near_toll`, the change from `bw_sibling` to `birth_weight` would on average have been the same for births that took `near_toll` as for comparable births that did not.

`bw_sibling` was measured after `near_toll` was known, and treated births had already responded.

## Variables

| Column | Meaning |
|---|---|
| `mother_age` | mother's age |
| `smoker` | mother smoked (1 = yes) |
| `school_years` | mother's years of schooling |
| `heating_degree` | heating degree days, hundreds |
| `pool` | has a pool (1 = yes) |
| `home_age` | age of the home, years |
| `near_toll` | mother lived within 2 km of a toll plaza (1 = yes) |
| `bw_sibling` | older sibling's birth weight |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `birth_weight` | birth weight, g |

## Question

What is the average effect of living within 2 km of a toll plaza on birth weight among the births who actually received it?

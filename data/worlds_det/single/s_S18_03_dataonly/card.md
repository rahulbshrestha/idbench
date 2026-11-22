# s_S18_03_dataonly: S18 for ATE

**PASSED** verification after 1 attempt(s). Domain: carbon_uganda. Archetype: xs. Generated deterministically by `idbench.det` (seed 3067270413, replicate 3); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S18** IV with homogeneity |
| Question | What is the average effect of enrolling in the forest contract on tree cover across all landowners? |
| Truth | 19.5416 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'manip', 'did': 'ant'} |
| Also hold (logically implied) | S7, S39 |
| Violated / absent | 2 / 33 |

## Target

- **S18 IV with homogeneity**: estimate 18.506 (SE 2.217), z = 0.47. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 26.764 | 0.684 | 3.52 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 19.859 | 0.628 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 18.506 | 2.217 | — |
| S18 IV with homogeneity | **target** |  | 18.506 | 2.217 | — |
| S19 IV with full support | violated | S19.2 | 18.506 | 2.217 | 0.16 (imprecise) |
| S20 IV with no always-takers | absent |  | 18.506 | 2.217 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 17.317 | 2.503 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 20.295 | 0.526 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | also holds |  | 20.295 | 0.526 | — |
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

- **S7**: No violation shows in the data, and none was left hidden in the SCM (dataonly mode).
- **S39**: No violation shows in the data, and none was left hidden in the SCM (dataonly mode).

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `enrolled` was chosen by the people involved; it depends on `land_ha`, `female`, `owner`, `income_k`, `heating_degree` and `village_offer`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S19 IV with full support

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S19.1 Instrument affects treatment | Testable | no | | | | |
| S19.2 Treatment probability reaches 0 and 1 across instrument values | Testable | **yes** | At every value of `village_offer` some landowners take `enrolled` and some do not; the treatment probability never reaches 0 or 1. | `0 < P(T=1 | Z=z) < 1 for all z` | {"z_kind": "binary", "t_z": 1.6} | data |
| S19.3 Instrument is as good as random | Untestable | no | | | | |
| S19.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S19.5 Monotonicity: no defiers | Untestable | no | | | | |
| S19.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S19.7 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All landowners come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `tree_cover` is recorded for the same landowners as `enrolled`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `enrolled` to `tree_cover` is recorded. |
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
| S35 Staggered DiD | There are two outcome measurements per landowner and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S41 Synthetic control | The data are landowner-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are landowner-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are landowner-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `enrolled` to `tree_cover` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `enrolled` to `tree_cover` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `enrolled` to `tree_cover` is recorded. |
| S55 IV mediation | No variable on the path from `enrolled` to `tree_cover` is recorded. |
| S56 DiD mediation | No variable on the path from `enrolled` to `tree_cover` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 687.9
- P(T=1 | Z off): 0.323
- P(T=1 | Z on): 0.644
- baseline outcome gap, treated minus untreated: 0.434

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.19 + 0.85(0.6·X1 + X2 − 0.45) + 0·U + 1.6·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.7·T + 0.5·X1 + N(0,1)
M = 0.76·T + 0.4·X1 + 0·U + 0.77·W + 0.47·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.07·U + 0.75·W + 0.41·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.55·L + 0.44·M + εy
effect_i = 1.09 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.07 − 0)·U + 0·W + (0.41 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.33·C1 + -0.43·C2 + 0.37·C3
Y0part and Ypre += 0.43·C1 + 0.52·C2 + 0.56·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Private forest owners offered annual payments for not cutting trees. The data contain 6,000 rows.

`land_ha`, `female`, `wealth`, `owner`, `income_k`, `heating_degree`, `home_age` and `occupants` were recorded at baseline, before `enrolled`. `village_offer` records whether the landowner's village was offered the contract. It was determined by chance. `enrolled` was chosen by the landowners and the staff working with them; the choice took account of `land_ha`, `female`, `owner`, `income_k`, `heating_degree` and `village_offer`. Nothing else entered the choice. `cover_prev` is the same outcome as `tree_cover`, measured once earlier; it was measured before `enrolled` began. `survey_concern` was recorded at the follow-up, at the same time as `tree_cover`. Apart from its effect on `enrolled`, `village_offer` has no effect on `tree_cover`. No landowner is less likely to take `enrolled` because of `village_offer`. `enrolled` has the same effect on `tree_cover` for every landowner. Without `enrolled`, the change from `cover_prev` to `tree_cover` would on average have been the same for landowners that took `enrolled` as for comparable landowners that did not.



## Variables

| Column | Meaning |
|---|---|
| `land_ha` | land, hectares |
| `female` | female (1 = yes) |
| `wealth` | wealth index |
| `owner` | owns the home (1 = yes) |
| `income_k` | household income, $1000s |
| `heating_degree` | heating degree days, hundreds |
| `home_age` | age of the home, years |
| `occupants` | occupants |
| `village_offer` | village offered the contract (1 = yes) |
| `enrolled` | enrolled in the contract (1 = yes) |
| `cover_prev` | tree cover at baseline |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `tree_cover` | tree cover, % |

## Question

What is the average effect of enrolling in the forest contract on tree cover across all landowners?

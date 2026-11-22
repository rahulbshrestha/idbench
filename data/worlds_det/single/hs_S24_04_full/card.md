# hs_S24_04_full: S24 for QTE

**PASSED** verification after 1 attempt(s). Domain: carbon_uganda. Archetype: xs. Generated deterministically by `idbench.det` (seed 1095790013, replicate 4); no language model was used.

| Field | Value |
|---|---|
| Estimand | **QTE**: Quantile Treatment Effect (QTE) |
| Target strategies | **S24** IV quantile regression |
| Question | By how much does enrolling in the forest contract shift the 75th percentile of tree cover, comparing everyone receiving it with no one receiving it? |
| Truth | 27.0300 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'nojump', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 35 |

## Target

- **S24 IV quantile regression**: estimate 20.648 (SE 10.441), z = 0.61. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 46.244 | 2.676 | 2.39 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 30.982 | 2.561 | 0.51 (imprecise) |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 3.471 | 11.047 | — |
| S18 IV with homogeneity | absent |  | 3.471 | 11.047 | — |
| S19 IV with full support | absent |  | 3.471 | 11.047 | — |
| S20 IV with no always-takers | absent |  | 3.471 | 11.047 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | **target** |  | 20.648 | 10.441 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `enrolled` was chosen by the people involved; it depends on `land_ha`, `female`, `heating_degree`, `home_age`, `pool`, `occupants` and `village_offer`, and on the owner's preference for conservation. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.435} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The owner's preference for conservation, which was not recorded, raises both the chance of `enrolled` and `tree_cover`; {P1} and {P2} measure it only with error. | `T index += 0.435·U ;  Y += 1.12·U` | {"t_u": 0.435, "bu": 1.12} | description |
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
| S12 Transportability | All landowners come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `tree_cover` is recorded for the same landowners as `enrolled`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `enrolled` to `tree_cover` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `tree_cover` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per landowner and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `tree_cover` is measured once; there is no earlier measurement of the outcome. |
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

- first_stage_F (Z on T): 52.2
- P(T=1 | Z off): 0.384
- P(T=1 | Z on): 0.568

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = −1 for 13% of units, else +1
Z2 ~ Bernoulli(0.5)
T = 1{-0.2 + 0.95(0.6·X1 + X2 − 0.45) + 0.435·U + 1.42·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.61·T + 0.5·X1 + N(0,1)
M = 0.78·T + 0.4·X1 + 0·U + 0.415·W + 0.55·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.12·U + 0.61·W + 0.54·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.53·L + 0.43·M + εy
effect_i = 1 + 0·X2 + 0·U + 0·Rf + 0.48·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.12 − 0.31)·U + 0·W + (0.54 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.4·C1 + -0.42·C2 + 0.41·C3 + -0.36·C4
Y0part and Ypre += 0.44·C1 + 0.44·C2 + 0.4·C3 + 0.53·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.52·(X1² − 1);  Y0part and Ypre += 0.94·(X1² − 1) + 0.94·X3·(X2 − 0.45)
```

## Description the tested model sees

Private forest owners offered annual payments for not cutting trees. The data contain 1,500 rows.

`land_ha`, `female`, `wealth`, `heating_degree`, `home_age`, `pool`, `occupants`, `income_k`, `owner` and `home_sqm` were recorded at baseline, before `enrolled`. `village_offer` records whether the landowner's village was offered the contract. It was determined by chance. `enrolled` was chosen by the landowners and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the owner's preference for conservation, which was not recorded. `survey_concern` comes from the follow-up survey. Apart from its effect on `enrolled`, `village_offer` has no effect on `tree_cover`.



## Variables

| Column | Meaning |
|---|---|
| `land_ha` | land, hectares |
| `female` | female (1 = yes) |
| `wealth` | wealth index |
| `heating_degree` | heating degree days, hundreds |
| `home_age` | age of the home, years |
| `pool` | has a pool (1 = yes) |
| `occupants` | occupants |
| `income_k` | household income, $1000s |
| `owner` | owns the home (1 = yes) |
| `home_sqm` | floor area, m² |
| `village_offer` | village offered the contract (1 = yes) |
| `enrolled` | enrolled in the contract (1 = yes) |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `tree_cover` | tree cover, % |

## Question

By how much does enrolling in the forest contract shift the 75th percentile of tree cover, comparing everyone receiving it with no one receiving it?

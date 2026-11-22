# hs_S20_03_full: S20 for ATT

**PASSED** verification after 1 attempt(s). Domain: microcredit. Archetype: xs. Generated deterministically by `idbench.det` (seed 1347841865, replicate 3); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S20** IV with no always-takers |
| Question | What is the average effect of taking a microloan on business profits among the households who actually received it? |
| Truth | 1918.1451 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'manip', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 34 |

## Target

- **S20 IV with no always-takers**: estimate 2000.417 (SE 279.436), z = 0.29. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 2859.002 | 160.162 | 1.96 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 2192.841 | 104.535 | 0.88 (imprecise) |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 2000.417 | 279.436 | — |
| S18 IV with homogeneity | absent |  | 2000.417 | 279.436 | — |
| S19 IV with full support | absent |  | 2000.417 | 279.436 | — |
| S20 IV with no always-takers | **target** |  | 2000.417 | 279.436 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 1838.262 | 321.978 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | violated | S34.3 | 1791.653 | 90.030 | 0.47 (imprecise) |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 1791.653 | 90.030 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `borrowed` was open only to households with `branch_area`, who chose whether to take it up. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "onesided", "t_u": 0.385} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The household's entrepreneurship, which was not recorded, raises both the chance of `borrowed` and `profits`; {P1} and {P2} measure it only with error. | `T index += 0.385·U ;  Y += 0.92·U` | {"t_u": 0.385, "bu": 0.92} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S34 DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S34.1 Observed group composition is stable over time | Testable | no | | | | |
| S34.2 Parallel trends without treatment | Untestable | no | | | | |
| S34.3 No anticipation | Untestable | **yes** | `profit_prev` was measured after `borrowed` was known, and treated households had already responded. | `Ypre += 0.27·T` | {"ant": 0.27} | description |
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
| S13 Surrogate index | `profits` is recorded for the same households as `borrowed`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `borrowed` to `profits` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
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
| S49 Randomized treatment and mediator | No variable on the path from `borrowed` to `profits` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `borrowed` to `profits` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `borrowed` to `profits` is recorded. |
| S55 IV mediation | No variable on the path from `borrowed` to `profits` is recorded. |
| S56 DiD mediation | No variable on the path from `borrowed` to `profits` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 579.8
- P(T=1 | Z off): 0.0
- P(T=1 | Z on): 0.438
- baseline outcome gap, treated minus untreated: 1.347

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = Z · 1{-0.23 + 0.77(0.6·X1 + X2 − 0.45) + 0.385·U + 0(E − 0.5) + logistic > 0}
L = 0.49·T + 0.5·X1 + N(0,1)
M = 0.82·T + 0.4·X1 + 0·U + 0.33·W + 0.49·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.92·U + 0.77·W + 0.45·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.41·L + 0.6·M + εy
effect_i = 1.17 + 0.54·X2 + 0.54·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.92 − 0)·U + 0·W + (0.45 − 0)·Rf + 0.27·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.34·C1
Y0part and Ypre += 0.52·C1
irrelevant covariates N1 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.45·(X1² − 1);  Y0part and Ypre += 0.93·(X1² − 1) + 0.93·X3·(X2 − 0.45)
```

## Description the tested model sees

Household surveys in urban neighbourhoods where a microlender opened branches. The data contain 1,500 rows.

`hh_size`, `female_head`, `assets`, `dist_market` and `livestock` were recorded at baseline, before `borrowed`. `branch_area` records whether the household's neighbourhood was chosen for a new branch. `borrowed` was available only to households that received `branch_area`; those households chose whether to take it up, taking account of information recorded at baseline. The choice also depended on the household's entrepreneurship, which was not recorded. `profit_prev` is the same outcome as `profits`, measured once earlier; households learned their `borrowed` status before it was measured. `savings_followup` comes from the follow-up survey. Apart from its effect on `borrowed`, `branch_area` has no effect on `profits`. No household is less likely to take `borrowed` because of `branch_area`. Without `borrowed`, the change from `profit_prev` to `profits` would on average have been the same for households that took `borrowed` as for comparable households that did not.

`profit_prev` was measured after `borrowed` was known, and treated households had already responded.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `assets` | assets index |
| `dist_market` | km to the nearest market |
| `livestock` | livestock units |
| `branch_area` | neighbourhood got a branch (1 = yes) |
| `borrowed` | took a microloan (1 = yes) |
| `profit_prev` | business profits at the first round |
| `savings_followup` | savings at follow-up, $10s |
| `profits` | business profits, per month |

## Question

What is the average effect of taking a microloan on business profits among the households who actually received it?

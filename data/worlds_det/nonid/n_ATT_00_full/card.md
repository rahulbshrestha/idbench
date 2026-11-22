# n_ATT_00_full:  for ATT

**PASSED** verification after 1 attempt(s). Domain: demolition. Archetype: xs. Generated deterministically by `idbench.det` (seed 2790896475, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies |  |
| Question | What is the average effect of living near a demolished housing project on turnout propensity among the voters who actually received it? |
| Truth | 52.1495 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'nojump', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 35 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 81.320 | 1.287 | 7.55 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 64.564 | 1.038 | 3.99 |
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
| S34 DiD | violated | S34.2 | 60.770 | 0.895 | 3.21 |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 60.770 | 0.895 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `near_project` was chosen by the people involved; it depends on `age`, `homeowner`, `rural`, `religious` and `ideology`, and on the voter's political engagement. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.87} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The voter's political engagement, which was not recorded, raises both the chance of `near_project` and `turnout`; {P1} and {P2} measure it only with error. | `T index += 0.87·U ;  Y += 0.85·U` | {"t_u": 0.87, "bu": 0.85} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S34 DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S34.1 Observed group composition is stable over time | Testable | no | | | | |
| S34.2 Parallel trends without treatment | Untestable | **yes** | The voter's political engagement, which was not recorded, matters more for `turnout` than it did for `turnout_prev`, and voters where the voter's political engagement is higher take `near_project` more often: treated voters were on a steeper path anyway. | `Ypre uses (0.85 − 0.61)·U ;  Y uses 0.85·U` | {"utrend": 0.61, "t_u": 0.87} | description |
| S34.3 No anticipation | Untestable | no | | | | |
| S34.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S34.5 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All voters come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `turnout` is recorded for the same voters as `near_project`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `near_project` to `turnout` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `near_project` from outside the voter's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `near_project` from outside the voter's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `near_project` from outside the voter's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `near_project` from outside the voter's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `near_project` from outside the voter's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S35 Staggered DiD | There are two outcome measurements per voter and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are voter-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are voter-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are voter-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `near_project` to `turnout` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `near_project` to `turnout` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `near_project` to `turnout` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `near_project` from outside the voter's own choice. |
| S56 DiD mediation | No variable on the path from `near_project` to `turnout` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- baseline outcome gap, treated minus untreated: 0.825

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.2 + 0.85(0.6·X1 + X2 − 0.45) + 0.87·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.57·T + 0.5·X1 + N(0,1)
M = 0.92·T + 0.4·X1 + 0·U + 0.71·W + 0.55·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.85·U + 0.64·W + 0.41·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.49·L + 0.51·M + εy
effect_i = 1.19 + 0.67·X2 + 0.41·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.85 − 0.61)·U + 0·W + (0.41 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.47·C1 + -0.42·C2 + 0.34·C3
Y0part and Ypre += 0.59·C1 + 0.43·C2 + 0.51·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Voter files from a city that demolished large public-housing projects, displacing their residents. The data contain 6,000 rows.

`age`, `homeowner`, `income_k`, `rural`, `religious`, `ideology`, `news_trust`, `income_band` and `foreign_born_share` were recorded at baseline, before `near_project`. `near_project` was chosen by the voters and the staff working with them; the choice took account of `age`, `homeowner`, `rural`, `religious` and `ideology`. The choice also depended on the voter's political engagement, which was not recorded. `turnout_prev` is the same outcome as `turnout`, measured once earlier; it was measured before `near_project` began. `followup_mood` was recorded at the follow-up, at the same time as `turnout`.

The voter's political engagement, which was not recorded, matters more for `turnout` than it did for `turnout_prev`, and voters where the voter's political engagement is higher take `near_project` more often: treated voters were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `homeowner` | owns a home (1 = yes) |
| `income_k` | household income, $1000s |
| `rural` | lives in a rural area (1 = yes) |
| `religious` | religious (1 = yes) |
| `ideology` | self-placed ideology, 1–7 |
| `news_trust` | trust in news media, 1–5 |
| `income_band` | household income band, 1–10 |
| `foreign_born_share` | foreign-born share of the area, % |
| `near_project` | lived within 1 km of a demolished project (1 = yes) |
| `turnout_prev` | turnout propensity at the previous election |
| `followup_mood` | mood at follow-up, 1–5 |
| `turnout` | turnout propensity, % |

## Question

What is the average effect of living near a demolished housing project on turnout propensity among the voters who actually received it?

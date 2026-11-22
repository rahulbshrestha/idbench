# s_S36_06_full: S36 for ATT

**PASSED** verification after 1 attempt(s). Domain: fairtrade. Archetype: xs. Generated deterministically by `idbench.det` (seed 1554449873, replicate 6); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S36** Triple differences |
| Question | What is the average effect of the fair-trade label on weekly product-weeks sold among the product-weeks who actually received it? |
| Truth | 59.1346 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'protected'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 34 |

## Target

- **S36 Triple differences**: estimate 57.555 (SE 2.939), z = 0.54. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 81.717 | 2.675 | 2.81 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.1 | 84.035 | 2.142 | 3.87 |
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
| S34 DiD | violated | S34.2 | 81.754 | 1.694 | 4.45 |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | **target** |  | 57.555 | 2.939 | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 81.754 | 1.694 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `labelled` applied to eligible product-weeks (`eligible`) in adopting areas (`test_store`), not at random. | `T mode = ddd` | {"t_mode": "ddd", "t_u": 0.87} | data + description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | **yes** | Treatment is a deterministic function of recorded variables, so no covariate profile contains both treated and untreated product-weeks. | `T = A·B` | {"t_mode": "ddd"} | data |
| S7.2 No unmeasured confounding given X | Untestable | no | | | | |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S34 DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S34.1 Observed group composition is stable over time | Testable | no | | | | |
| S34.2 Parallel trends without treatment | Untestable | **yes** | Adopting areas (`test_store`) and eligible product-weeks (`eligible`) each had their own change over time, unrelated to `labelled`. | `Y += 0.71·A + 0.44·B (second period only)` | {"trend_a": 0.71, "trend_b": 0.44} | description |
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
| S12 Transportability | All product-weeks come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `sales` is recorded for the same product-weeks as `labelled`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `labelled` to `sales` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `labelled` from outside the product-week's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `labelled` from outside the product-week's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `labelled` from outside the product-week's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `labelled` from outside the product-week's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `labelled` from outside the product-week's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S35 Staggered DiD | There are two outcome measurements per product-week and one adoption date; adoption is not staggered. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are product-week-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are product-week-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are product-week-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `labelled` to `sales` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `labelled` to `sales` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `labelled` to `sales` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `labelled` from outside the product-week's own choice. |
| S56 DiD mediation | No variable on the path from `labelled` to `sales` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- baseline outcome gap, treated minus untreated: -0.001

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = A · B,  A ~ Bernoulli(0.5),  B ~ Bernoulli(0.5)
L = 0.57·T + 0.5·X1 + N(0,1)
M = 0.75·T + 0.4·X1 + 0·U + 0.62·W + 0.49·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.94·U + 0.72·W + 0.43·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.54·L + 0.57·M + εy + 0.71·A + 0.44·B + 0·A·B
effect_i = 0.85 + 0.51·X2 + 0.47·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.94 − 0)·U + 0·W + (0.43 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.35·C1 + -0.4·C2 + 0.36·C3 + -0.34·C4
Y0part and Ypre += 0.5·C1 + 0.42·C2 + 0.41·C3 + 0.57·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Sales records from a grocery chain that added fair-trade labels to some products in some stores. The data contain 6,000 rows.

`price`, `premium`, `shelf_m`, `past_purchases`, `email_opens`, `age_band`, `tenure_months`, `app_user`, `credit_score` and `urban` were recorded at baseline, before `labelled`. `labelled` was introduced only in some areas (`test_store` = 1) and, within those areas, only for eligible product-weeks (`eligible` = 1). `sales_prev` is the same outcome as `sales`, measured once earlier; it was measured before `labelled` began. `complaints` was recorded at the follow-up, at the same time as `sales`.

Adopting areas (`test_store`) and eligible product-weeks (`eligible`) each had their own change over time, unrelated to `labelled`.

## Variables

| Column | Meaning |
|---|---|
| `price` | price, $ |
| `premium` | premium brand (1 = yes) |
| `shelf_m` | shelf space, m |
| `past_purchases` | purchases in the prior year |
| `email_opens` | share of emails opened before baseline, % |
| `age_band` | age band, 1–6 |
| `tenure_months` | months as a customer |
| `app_user` | uses the mobile app (1 = yes) |
| `credit_score` | credit score |
| `urban` | lives in a city (1 = yes) |
| `labelled` | carried the fair-trade label (1 = yes) |
| `sales_prev` | weekly units sold before |
| `complaints` | complaints after baseline |
| `sales` | weekly units sold |
| `test_store` | store in the test group (1 = yes) |
| `eligible` | product eligible for the label (1 = yes) |

## Question

What is the average effect of the fair-trade label on weekly product-weeks sold among the product-weeks who actually received it?

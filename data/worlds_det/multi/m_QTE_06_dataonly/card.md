# m_QTE_06_dataonly: S1 + S7 for QTE

**PASSED** verification after 1 attempt(s). Domain: fairtrade. Archetype: xs. Generated deterministically by `idbench.det` (seed 717628396, replicate 6); no language model was used.

| Field | Value |
|---|---|
| Estimand | **QTE**: Quantile Treatment Effect (QTE) |
| Target strategies | **S1** Randomization, **S7** Backdoor adjustment |
| Question | By how much does the fair-trade label shift the 75th percentile of weekly product-weeks sold, comparing everyone receiving it with no one receiving it? |
| Truth | 73.6303 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 0 / 36 |

## Target

- **S1 Randomization**: estimate 80.479 (SE 2.890), z = 2.37. Every assumption holds.
- **S7 Backdoor adjustment**: estimate 79.288 (SE 2.556), z = 2.21. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | **target** |  | 80.479 | 2.890 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | **target** |  | 79.288 | 2.556 | — |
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
| S34 DiD | `sales` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per product-week and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `sales` is measured once; there is no earlier measurement of the outcome. |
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


## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T ~ Bernoulli(0.48)
L = 0.58·T + 0.5·X1 + N(0,1)
M = 0.69·T + 0.4·X1 + 0·U + 0.69·W + 0.51·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.93·U + 0.69·W + 0.53·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.58·L + 0.53·M + εy
effect_i = 1.17 + 0.58·X2 + 0.52·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.93 − 0)·U + 0·W + (0.53 − 0)·Rf + 0.62·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.42·C1 + -0.47·C2 + 0.44·C3 + -0.47·C4
Y0part and Ypre += 0.59·C1 + 0.54·C2 + 0.46·C3 + 0.48·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Sales records from a grocery chain that added fair-trade labels to some products in some stores. The data contain 6,000 rows.

`price`, `premium`, `shelf_m`, `age_band`, `urban`, `email_opens`, `credit_score`, `past_purchases`, `app_user` and `tenure_months` were recorded at baseline, before `labelled`. `labelled` was assigned by a computer-generated lottery. `complaints` was recorded at the follow-up, at the same time as `sales`.



## Variables

| Column | Meaning |
|---|---|
| `price` | price, $ |
| `premium` | premium brand (1 = yes) |
| `shelf_m` | shelf space, m |
| `age_band` | age band, 1–6 |
| `urban` | lives in a city (1 = yes) |
| `email_opens` | share of emails opened before baseline, % |
| `credit_score` | credit score |
| `past_purchases` | purchases in the prior year |
| `app_user` | uses the mobile app (1 = yes) |
| `tenure_months` | months as a customer |
| `labelled` | carried the fair-trade label (1 = yes) |
| `complaints` | complaints after baseline |
| `sales` | weekly units sold |

## Question

By how much does the fair-trade label shift the 75th percentile of weekly product-weeks sold, comparing everyone receiving it with no one receiving it?

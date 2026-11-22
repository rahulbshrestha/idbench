# s_S36_09_full: S36 for ATT

**PASSED** verification after 1 attempt(s). Domain: paid_leave. Archetype: xs. Generated deterministically by `idbench.det` (seed 3424131136, replicate 9); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S36** Triple differences |
| Question | What is the average effect of coverage by the extended leave on months at home after the birth among the mothers who actually received it? |
| Truth | 4.9009 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'protected'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 34 |

## Target

- **S36 Triple differences**: estimate 4.622 (SE 0.233), z = 1.20. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 7.124 | 0.215 | 3.44 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.1 | 6.836 | 0.159 | 4.05 |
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
| S34 DiD | violated | S34.2 | 6.858 | 0.116 | 5.62 |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | **target** |  | 4.622 | 0.233 | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 6.858 | 0.116 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `extended` applied to eligible mothers (`eligible`) in adopting areas (`extended_prov`), not at random. | `T mode = ddd` | {"t_mode": "ddd", "t_u": 0.86} | data + description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | **yes** | Treatment is a deterministic function of recorded variables, so no covariate profile contains both treated and untreated mothers. | `T = A·B` | {"t_mode": "ddd"} | data |
| S7.2 No unmeasured confounding given X | Untestable | no | | | | |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S34 DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S34.1 Observed group composition is stable over time | Testable | no | | | | |
| S34.2 Parallel trends without treatment | Untestable | **yes** | Adopting areas (`extended_prov`) and eligible mothers (`eligible`) each had their own change over time, unrelated to `extended`. | `Y += 0.68·A + 0.58·B (second period only)` | {"trend_a": 0.68, "trend_b": 0.58} | description |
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
| S12 Transportability | All mothers come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `months_home` is recorded for the same mothers as `extended`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `extended` to `months_home` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `extended` from outside the mother's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `extended` from outside the mother's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `extended` from outside the mother's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `extended` from outside the mother's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `extended` from outside the mother's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S35 Staggered DiD | There are two outcome measurements per mother and one adoption date; adoption is not staggered. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are mother-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are mother-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are mother-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `extended` to `months_home` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `extended` to `months_home` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `extended` to `months_home` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `extended` from outside the mother's own choice. |
| S56 DiD mediation | No variable on the path from `extended` to `months_home` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- baseline outcome gap, treated minus untreated: 0.107

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = A · B,  A ~ Bernoulli(0.5),  B ~ Bernoulli(0.5)
L = 0.64·T + 0.5·X1 + N(0,1)
M = 0.66·T + 0.4·X1 + 0·U + 0.72·W + 0.47·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.05·U + 0.64·W + 0.45·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.41·L + 0.49·M + εy + 0.68·A + 0.58·B + 0·A·B
effect_i = 1.01 + 0.49·X2 + 0.57·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.05 − 0)·U + 0·W + (0.45 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.34·C1 + -0.41·C2 + 0.34·C3 + -0.48·C4
Y0part and Ypre += 0.58·C1 + 0.47·C2 + 0.53·C3 + 0.6·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Labour-force survey records of mothers across provinces that extended job-protected leave at different times. The data contain 6,000 rows.

`age`, `married`, `school_years`, `hh_income`, `moves`, `benefit_months`, `children`, `single_parent`, `disabled` and `rent_burden` were recorded at baseline, before `extended`. `extended` was introduced only in some areas (`extended_prov` = 1) and, within those areas, only for eligible mothers (`eligible` = 1). `home_prev` is the same outcome as `months_home`, measured once earlier; it was measured before `extended` began. `wellbeing` was recorded at the follow-up, at the same time as `months_home`.

Adopting areas (`extended_prov`) and eligible mothers (`eligible`) each had their own change over time, unrelated to `extended`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `married` | married (1 = yes) |
| `school_years` | years of schooling |
| `hh_income` | household income, $1000s |
| `moves` | residential moves in the past 3 years |
| `benefit_months` | months on benefits before baseline |
| `children` | number of children |
| `single_parent` | single parent (1 = yes) |
| `disabled` | household member with a disability (1 = yes) |
| `rent_burden` | rent as share of income, % |
| `extended` | covered by the extended leave (1 = yes) |
| `home_prev` | months at home after an earlier birth |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `months_home` | months at home after the birth |
| `extended_prov` | province extended leave (1 = yes) |
| `eligible` | mother eligible through prior work (1 = yes) |

## Question

What is the average effect of coverage by the extended leave on months at home after the birth among the mothers who actually received it?

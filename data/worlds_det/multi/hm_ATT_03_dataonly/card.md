# hm_ATT_03_dataonly: S1 + S7 + S34 for ATT

**PASSED** verification after 1 attempt(s). Domain: gift_exchange. Archetype: xs. Generated deterministically by `idbench.det` (seed 3578727801, replicate 3); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S1** Randomization, **S7** Backdoor adjustment, **S34** DiD |
| Question | What is the average effect of receiving a gift with the wage on entries per hour among the workers who actually received it? |
| Truth | 17.9605 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'protected'} |
| Also hold (logically implied) | none |
| Violated / absent | 0 / 35 |

## Target

- **S1 Randomization**: estimate 18.840 (SE 1.168), z = 0.75. Every assumption holds.
- **S7 Backdoor adjustment**: estimate 18.337 (SE 0.938), z = 0.40. Every assumption holds.
- **S34 DiD**: estimate 18.378 (SE 0.678), z = 0.62. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | **target** |  | 18.840 | 1.168 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | **target** |  | 18.337 | 0.938 | — |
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
| S34 DiD | **target** |  | 18.378 | 0.678 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 18.378 | 0.678 | — |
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
| S12 Transportability | All workers come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `output` is recorded for the same workers as `gift`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `gift` to `output` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `gift` from outside the worker's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `gift` from outside the worker's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `gift` from outside the worker's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `gift` from outside the worker's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `gift` from outside the worker's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S35 Staggered DiD | There are two outcome measurements per worker and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are worker-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are worker-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are worker-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `gift` to `output` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `gift` to `output` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `gift` to `output` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `gift` from outside the worker's own choice. |
| S56 DiD mediation | No variable on the path from `gift` to `output` is recorded. |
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
T ~ Bernoulli(0.5)
L = 0.52·T + 0.5·X1 + N(0,1)
M = 0.79·T + 0.4·X1 + 0·U + 0.3·W + 0.58·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.87·U + 0.77·W + 0.43·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.52·L + 0.54·M + εy
effect_i = 1.08 + 0.68·X2 + 0.58·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.87 − 0)·U + 0·W + (0.43 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.34·C1 + -0.32·C2 + 0.34·C3
Y0part and Ypre += 0.4·C1 + 0.57·C2 + 0.52·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.5·(X1² − 1);  Y0part and Ypre += 0.67·(X1² − 1) + 0.67·X3·(X2 − 0.45)
```

## Description the tested model sees

Temporary workers hired for a one-day data-entry job, some of whom received an unexpected gift. The data contain 1,500 rows.

`age`, `female`, `experience`, `region_unemp`, `months_unemp`, `prior_wage`, `married` and `union` were recorded at baseline, before `gift`. `gift` was assigned by a computer-generated lottery. `output_hour1` is the same outcome as `output`, measured once earlier; it was measured before `gift` began. `job_satisfaction` comes from the follow-up survey. Without `gift`, the change from `output_hour1` to `output` would on average have been the same for workers that took `gift` as for comparable workers that did not.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `experience` | months of similar work |
| `region_unemp` | regional unemployment rate, % |
| `months_unemp` | months unemployed before baseline |
| `prior_wage` | hourly wage at the last job, $ |
| `married` | married (1 = yes) |
| `union` | union member before baseline (1 = yes) |
| `gift` | received a gift with the wage (1 = yes) |
| `output_hour1` | entries in the first hour |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `output` | entries per hour |

## Question

What is the average effect of receiving a gift with the wage on entries per hour among the workers who actually received it?

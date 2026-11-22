# hs_S1_04_full: S1 for ATE

**PASSED** verification after 1 attempt(s). Domain: gift_exchange. Archetype: xs. Generated deterministically by `idbench.det` (seed 3896677863, replicate 4); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S1** Randomization |
| Question | What is the average effect of receiving a gift with the wage on entries per hour across all workers? |
| Truth | 15.8821 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | S7 |
| Violated / absent | 1 / 35 |

## Target

- **S1 Randomization**: estimate 16.323 (SE 1.223), z = 0.36. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | **target** |  | 16.323 | 1.223 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 16.495 | 1.046 | — |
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
| S34 DiD | absent |  | 13.031 | 0.690 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | violated | S39.3, S39.4 | 13.031 | 0.690 | 1.38 |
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

### S39 DiD with strong assumptions

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S39.1 Observed group composition is stable over time | Testable | no | | | | |
| S39.2 Parallel trends without treatment | Untestable | no | | | | |
| S39.3 No anticipation | Untestable | **yes** | `output_hour1` was measured after `gift` was known, and treated workers had already responded. | `Ypre += 0.265·T` | {"ant": 0.265} | description |
| S39.4 An assumption extends effects from the treated to the untreated | Untestable | **yes** | The effect differs between the kinds of workers that take `gift` and those that do not, so the effect on the treated does not extend to the rest. | `effect_i = 0.85 + 0.6·X2 + 0.57·U` | {"tau_x2": 0.6, "tau_u": 0.57} | description |
| S39.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S39.6 No interference between units | Untestable | no | | | | |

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
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per worker and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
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

- baseline outcome gap, treated minus untreated: 0.427

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T ~ Bernoulli(0.48)
L = 0.61·T + 0.5·X1 + N(0,1)
M = 0.85·T + 0.4·X1 + 0·U + 0.36·W + 0.42·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.09·U + 0.73·W + 0.45·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.44·L + 0.54·M + εy
effect_i = 0.85 + 0.6·X2 + 0.57·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.09 − 0)·U + 0·W + (0.45 − 0)·Rf + 0.265·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.39·C1 + -0.36·C2
Y0part and Ypre += 0.52·C1 + 0.57·C2
irrelevant covariates N1 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.57·(X1² − 1);  Y0part and Ypre += 0.66·(X1² − 1) + 0.66·X3·(X2 − 0.45)
```

## Description the tested model sees

Temporary workers hired for a one-day data-entry job, some of whom received an unexpected gift. The data contain 1,500 rows.

`age`, `female`, `experience`, `region_unemp`, `months_unemp` and `prior_wage` were recorded at baseline, before `gift`. `gift` was assigned by a computer-generated lottery. `output_hour1` is the same outcome as `output`, measured once earlier; workers learned their `gift` status before it was measured. `job_satisfaction` comes from the follow-up survey. Without `gift`, the change from `output_hour1` to `output` would on average have been the same for workers that took `gift` as for comparable workers that did not.

`output_hour1` was measured after `gift` was known, and treated workers had already responded. The effect differs between the kinds of workers that take `gift` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `experience` | months of similar work |
| `region_unemp` | regional unemployment rate, % |
| `months_unemp` | months unemployed before baseline |
| `prior_wage` | hourly wage at the last job, $ |
| `gift` | received a gift with the wage (1 = yes) |
| `output_hour1` | entries in the first hour |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `output` | entries per hour |

## Question

What is the average effect of receiving a gift with the wage on entries per hour across all workers?

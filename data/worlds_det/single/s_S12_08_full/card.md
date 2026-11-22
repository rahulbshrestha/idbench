# s_S12_08_full: S12 for ATE

**PASSED** verification after 1 attempt(s). Domain: nsw. Archetype: xs. Generated deterministically by `idbench.det` (seed 1321069793, replicate 8); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S12** Transportability |
| Question | What is the average effect of joining the supported-work programme on earnings two years later across all workers in the second population (the workers who were not in the trial)? |
| Truth | 56.7749 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | S1, S7 |
| Violated / absent | 1 / 34 |

## Target

- **S12 Transportability**: estimate 61.406 (SE 4.670), z = 0.99. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | also holds |  | 70.862 | 3.872 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 70.281 | 3.077 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | **target** |  | 61.406 | 4.670 | — |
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
| S34 DiD | absent |  | 53.241 | 2.396 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | violated | S39.3, S39.4 | 53.241 | 2.396 | 0.49 (imprecise) |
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

- **S1**: Holds in the source sample only; it identifies the source effect, not the target one.
- **S7**: Holds in the source sample only.

## How each strategy was violated

### S39 DiD with strong assumptions

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S39.1 Observed group composition is stable over time | Testable | no | | | | |
| S39.2 Parallel trends without treatment | Untestable | no | | | | |
| S39.3 No anticipation | Untestable | **yes** | `earn_before` was measured after `trained` was known, and treated workers had already responded. | `Ypre += 0.52·T` | {"ant": 0.52} | description |
| S39.4 An assumption extends effects from the treated to the untreated | Untestable | **yes** | The effect differs between the kinds of workers that take `trained` and those that do not, so the effect on the treated does not extend to the rest. | `effect_i = 0.84 + 0.68·X2 + 0.51·U` | {"tau_x2": 0.68, "tau_u": 0.51} | description |
| S39.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S39.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S13 Surrogate index | `earnings` is recorded for the same workers as `trained`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `trained` to `earnings` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `trained` from outside the worker's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `trained` from outside the worker's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `trained` from outside the worker's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `trained` from outside the worker's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `trained` from outside the worker's own choice. |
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
| S49 Randomized treatment and mediator | No variable on the path from `trained` to `earnings` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `trained` to `earnings` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `trained` to `earnings` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `trained` from outside the worker's own choice. |
| S56 DiD mediation | No variable on the path from `trained` to `earnings` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- baseline outcome gap, treated minus untreated: 0.585

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
S ~ Bernoulli(σ(1.24·2(X2 − 0.45)))  (1 = source trial);  T ~ Bernoulli(0.5)
L = 0.58·T + 0.5·X1 + N(0,1)
M = 0.7·T + 0.4·X1 + 0·U + 0.76·W + 0.51·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.09·U + 0.75·W + 0.42·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.57·L + 0.6·M + εy
effect_i = 0.84 + 0.68·X2 + 0.51·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.09 − 0)·U + 0·W + (0.42 − 0)·Rf + 0.52·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.36·C1 + -0.43·C2 + 0.38·C3
Y0part and Ypre += 0.5·C1 + 0.48·C2 + 0.49·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A supported-work job programme for disadvantaged workers, with a comparison sample from a national survey. The data contain 6,000 rows.

`age`, `black`, `school_years`, `union`, `married`, `months_unemp`, `region_unemp` and `prior_wage` were recorded at baseline, before `trained`. The data combine two groups (`in_experiment`): a trial (`in_experiment` = 1), in which `trained` was assigned by lottery and `earnings` was recorded, and a second population (`in_experiment` = 0) for which only baseline measurements are available. The question concerns the second population. `earn_before` is the same outcome as `earnings`, measured once earlier; workers learned their `trained` status before it was measured. `job_satisfaction` was recorded at the follow-up, at the same time as `earnings`. Without `trained`, the change from `earn_before` to `earnings` would on average have been the same for workers that took `trained` as for comparable workers that did not.

`earn_before` was measured after `trained` was known, and treated workers had already responded. The effect differs between the kinds of workers that take `trained` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `school_years` | years of schooling |
| `union` | union member before baseline (1 = yes) |
| `married` | married (1 = yes) |
| `months_unemp` | months unemployed before baseline |
| `region_unemp` | regional unemployment rate, % |
| `prior_wage` | hourly wage at the last job, $ |
| `trained` | joined the supported-work programme (1 = yes) |
| `earn_before` | earnings in the year before |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `earnings` | earnings two years later, $100s |
| `in_experiment` | in the experiment (1) or the national survey (0) |

## Question

What is the average effect of joining the supported-work programme on earnings two years later across all workers in the second population (the workers who were not in the trial)?

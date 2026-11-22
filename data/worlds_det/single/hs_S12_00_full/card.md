# hs_S12_00_full: S12 for ATE

**PASSED** verification after 1 attempt(s). Domain: ultrapoor. Archetype: xs. Generated deterministically by `idbench.det` (seed 620137640, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S12** Transportability |
| Question | What is the average effect of enrolment in the graduation programme on consumption per capita across all households in the second population (the households who were not in the trial)? |
| Truth | 54.2760 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | S1, S7 |
| Violated / absent | 1 / 34 |

## Target

- **S12 Transportability**: estimate 66.352 (SE 10.327), z = 1.17. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | also holds |  | 67.685 | 7.134 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 68.358 | 4.915 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | **target** |  | 66.352 | 10.327 | — |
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
| S34 DiD | absent |  | 58.516 | 3.789 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | violated | S39.3, S39.4 | 58.516 | 3.789 | 0.37 (imprecise) |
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
| S39.3 No anticipation | Untestable | **yes** | `consumption_base` was measured after `enrolled` was known, and treated households had already responded. | `Ypre += 0.285·T` | {"ant": 0.285} | description |
| S39.4 An assumption extends effects from the treated to the untreated | Untestable | **yes** | The effect differs between the kinds of households that take `enrolled` and those that do not, so the effect on the treated does not extend to the rest. | `effect_i = 0.88 + 0.63·X2 + 0.6·U` | {"tau_x2": 0.63, "tau_u": 0.6} | description |
| S39.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S39.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S13 Surrogate index | `consumption` is recorded for the same households as `enrolled`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `enrolled` to `consumption` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `enrolled` from outside the household's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `enrolled` from outside the household's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `enrolled` from outside the household's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `enrolled` from outside the household's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `enrolled` from outside the household's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per household and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S41 Synthetic control | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are household-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `enrolled` to `consumption` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `enrolled` to `consumption` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `enrolled` to `consumption` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `enrolled` from outside the household's own choice. |
| S56 DiD mediation | No variable on the path from `enrolled` to `consumption` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- baseline outcome gap, treated minus untreated: 0.35

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
S ~ Bernoulli(σ(1.39·2(X2 − 0.45)))  (1 = source trial);  T ~ Bernoulli(0.5)
L = 0.6·T + 0.5·X1 + N(0,1)
M = 0.89·T + 0.4·X1 + 0·U + 0.305·W + 0.52·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.11·U + 0.59·W + 0.55·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.5·L + 0.44·M + εy
effect_i = 0.88 + 0.63·X2 + 0.6·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.11 − 0)·U + 0·W + (0.55 − 0)·Rf + 0.285·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.44·C1 + -0.33·C2 + 0.36·C3
Y0part and Ypre += 0.49·C1 + 0.58·C2 + 0.49·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.46·(X1² − 1);  Y0part and Ypre += 0.76·(X1² − 1) + 0.76·X3·(X2 − 0.45)
```

## Description the tested model sees

An ultra-poor graduation programme evaluated in pilot districts, with a regional survey of non-pilot districts. The data contain 1,500 rows.

`hh_size`, `female_head`, `livestock`, `mobile_phone`, `land_acres`, `roof_metal`, `dist_market`, `head_school` and `hh_members` were recorded at baseline, before `enrolled`. The data combine two groups (`in_trial`): a trial (`in_trial` = 1), in which `enrolled` was assigned by lottery and `consumption` was recorded, and a second population (`in_trial` = 0) for which only baseline measurements are available. The question concerns the second population. `consumption_base` is the same outcome as `consumption`, measured once earlier; households learned their `enrolled` status before it was measured. `savings_followup` comes from the follow-up survey. Without `enrolled`, the change from `consumption_base` to `consumption` would on average have been the same for households that took `enrolled` as for comparable households that did not.

The effect differs between the kinds of households that take `enrolled` and those that do not, so the effect on the treated does not extend to the rest. `consumption_base` was measured after `enrolled` was known, and treated households had already responded.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `livestock` | livestock units at baseline |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `land_acres` | land owned, acres |
| `roof_metal` | metal roof (1 = yes) |
| `dist_market` | km to the nearest market |
| `head_school` | years of schooling of the household head |
| `hh_members` | household members |
| `enrolled` | enrolled in the programme (1 = yes) |
| `consumption_base` | consumption at baseline |
| `savings_followup` | savings at follow-up, $10s |
| `consumption` | consumption per capita, $ |
| `in_trial` | in the pilot districts (1) or the regional survey (0) |

## Question

What is the average effect of enrolment in the graduation programme on consumption per capita across all households in the second population (the households who were not in the trial)?

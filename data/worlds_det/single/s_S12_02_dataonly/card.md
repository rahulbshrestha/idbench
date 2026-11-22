# s_S12_02_dataonly: S12 for ATE

**PASSED** verification after 1 attempt(s). Domain: cct. Archetype: xs. Generated deterministically by `idbench.det` (seed 2926052863, replicate 2); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S12** Transportability |
| Question | What is the average effect of enrolment in the cash transfer on clinic visits per child per year across all households in the second population (the households who were not in the trial)? |
| Truth | 2.7184 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | S1, S7, S39 |
| Violated / absent | 1 / 33 |

## Target

- **S12 Transportability**: estimate 2.365 (SE 0.218), z = 1.62. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | also holds |  | 2.594 | 0.142 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 2.585 | 0.112 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | **target** |  | 2.365 | 0.218 | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | — | — | — |
| S18 IV with homogeneity | absent |  | — | — | — |
| S19 IV with full support | absent |  | — | — | — |
| S20 IV with no always-takers | absent |  | — | — | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | — | — | — |
| S29 Sharp RDD | absent |  | -0.642 | 0.461 | — |
| S30 Fuzzy RDD | absent |  | 13.497 | 2655.897 | — |
| S31 Local randomization RDD | absent |  | 7.146 | 82.045 | — |
| S32 RDD with strong assumptions | violated | S32.1 | -0.642 | 0.461 | 2.43 |
| S34 DiD | absent |  | 2.637 | 0.084 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | also holds |  | 2.637 | 0.084 | — |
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
- **S39**: No violation shows in the data, and none was left hidden in the SCM (dataonly mode).

## How each strategy was violated

### S32 RDD with strong assumptions

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S32.1 Treatment or its probability jumps at the cutoff | Testable | **yes** | The chance of `enrolled` does not change at the cutoff of `poverty_score`. | `no cutoff term in the treatment equation` | {"t_mode": "random", "t_e": 1.1} | data |
| S32.2 Potential outcomes are continuous at the cutoff | Untestable | no | | | | |
| S32.3 No precise manipulation of the score | Untestable | no | | | | |
| S32.4 Constant effects, conditional independence, or a correct extrapolation model | Untestable | no | | | | |
| S32.5 No other treatment changes at the same cutoff | Untestable | no | | | | |
| S32.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S32.7 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S13 Surrogate index | `visits` is recorded for the same households as `enrolled`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `enrolled` to `visits` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `enrolled` from outside the household's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `enrolled` from outside the household's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `enrolled` from outside the household's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `enrolled` from outside the household's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `enrolled` from outside the household's own choice. |
| S29 Sharp RDD | Identifies a different estimand (CATE), not the one asked for. |
| S30 Fuzzy RDD | Identifies a different estimand (LATE), not the one asked for. |
| S31 Local randomization RDD | Identifies a different estimand (CATE), not the one asked for. |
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
| S49 Randomized treatment and mediator | No variable on the path from `enrolled` to `visits` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `enrolled` to `visits` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `enrolled` to `visits` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `enrolled` from outside the household's own choice. |
| S56 DiD mediation | No variable on the path from `enrolled` to `visits` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- jump in P(T) at the cutoff (|R| < 0.25): -0.046
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 0.95
- baseline outcome gap, treated minus untreated: -0.071

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
S ~ Bernoulli(σ(1.32·2(X2 − 0.45)))  (1 = source trial);  T ~ Bernoulli(0.5)
L = 0.54·T + 0.5·X1 + N(0,1)
M = 0.84·T + 0.4·X1 + 0·U + 0.69·W + 0.42·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.98·U + 0.74·W + 0.49·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.53·L + 0.54·M + εy
effect_i = 0.95 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.98 − 0)·U + 0·W + (0.49 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.44·C1 + -0.39·C2 + 0.37·C3 + -0.45·C4
Y0part and Ypre += 0.45·C1 + 0.45·C2 + 0.59·C3 + 0.46·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A community-managed conditional cash transfer pilot with eligibility set by a poverty score. The data contain 6,000 rows.

`hh_size`, `female_head`, `consumption_base`, `livestock`, `mobile_phone`, `dist_market`, `hh_members`, `land_acres`, `head_school` and `roof_metal` were recorded at baseline, before `enrolled`. `poverty_score` is the household's poverty score; the programme's qualifying threshold sits at 50.0. The data combine two groups (`in_pilot`): a trial (`in_pilot` = 1), in which `enrolled` was assigned by lottery and `visits` was recorded, and a second population (`in_pilot` = 0) for which only baseline measurements are available. The question concerns the second population. `visits_prev` is the same outcome as `visits`, measured once earlier; it was measured before `enrolled` began. `savings_followup` was recorded at the follow-up, at the same time as `visits`. `enrolled` has the same effect on `visits` for every household. Nothing else changes for households at the cutoff of `poverty_score`. Without `enrolled`, the change from `visits_prev` to `visits` would on average have been the same for households that took `enrolled` as for comparable households that did not.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `consumption_base` | consumption index at baseline |
| `livestock` | livestock units |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `dist_market` | km to the nearest market |
| `hh_members` | household members |
| `land_acres` | land owned, acres |
| `head_school` | years of schooling of the household head |
| `roof_metal` | metal roof (1 = yes) |
| `poverty_score` | poverty score |
| `enrolled` | enrolled in the transfer (1 = yes) |
| `visits_prev` | clinic visits per child the year before |
| `savings_followup` | savings at follow-up, $10s |
| `visits` | clinic visits per child per year |
| `in_pilot` | in the pilot communities (1) or the national survey (0) |

## Question

What is the average effect of enrolment in the cash transfer on clinic visits per child per year across all households in the second population (the households who were not in the trial)?

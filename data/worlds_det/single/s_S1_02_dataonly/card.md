# s_S1_02_dataonly: S1 for CATE

**PASSED** verification after 1 attempt(s). Domain: disasters_vote. Archetype: xs. Generated deterministically by `idbench.det` (seed 4200696779, replicate 2); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CATE**: Conditional Average Treatment Effect (CATE) |
| Target strategies | **S1** Randomization |
| Question | What is the average effect of a federal disaster declaration on incumbent party's share among counties in swing states? |
| Truth | 21.5044 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | S7 |
| Violated / absent | 2 / 34 |

## Target

- **S1 Randomization**: estimate 21.546 (SE 0.935), z = 0.04. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | **target** |  | 21.546 | 0.935 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 21.905 | 0.670 | — |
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
| S29 Sharp RDD | violated | S29.1 | -0.971 | 1.939 | 3.86 |
| S30 Fuzzy RDD | absent |  | -9.385 | 534.917 | — |
| S31 Local randomization RDD | violated | S31.1 | -72.839 | 5602.608 | 0.01 (imprecise) |
| S32 RDD with strong assumptions | absent |  | -0.971 | 1.939 | — |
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

## Strategies implied by the target

- **S7**: Randomization implies conditional exchangeability, so backdoor adjustment (with any baseline set) holds too.

## How each strategy was violated

### S29 Sharp RDD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S29.1 Treatment jumps from 0 to 1 at the cutoff | Testable | **yes** | Crossing the cutoff of `damage_idx` does not move treatment from 0 to 1: `declared` does not depend on it. | `T mode = random` | {"t_mode": "random", "t_e": 1.26} | data |
| S29.2 Potential outcomes are continuous at the cutoff | Untestable | no | | | | |
| S29.3 No precise manipulation of the score | Untestable | no | | | | |
| S29.4 No other treatment changes at the same cutoff | Untestable | no | | | | |
| S29.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S29.6 No interference between units | Untestable | no | | | | |

### S31 Local randomization RDD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S31.1 Treatment or its probability jumps at the cutoff | Testable | **yes** | The chance of `declared` does not change at the cutoff of `damage_idx`. | `no cutoff term in the treatment equation` | {"t_mode": "random", "t_e": 1.26} | data |
| S31.2 Within a small window around the cutoff, treatment is as good as randomly assigned | Untestable | no | | | | |
| S31.3 Within the window, outcomes don't depend on the score, or the dependence is modeled correctly | Untestable | no | | | | |
| S31.4 No precise manipulation of the score | Untestable | no | | | | |
| S31.5 No other treatment changes at the same cutoff | Untestable | no | | | | |
| S31.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S31.7 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All counties come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `inc_share` is recorded for the same counties as `declared`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `declared` to `inc_share` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `declared` from outside the county's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `declared` from outside the county's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `declared` from outside the county's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `declared` from outside the county's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `declared` from outside the county's own choice. |
| S30 Fuzzy RDD | Identifies a different estimand (LATE), not the one asked for. |
| S32 RDD with strong assumptions | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S34 DiD | `inc_share` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per county and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `inc_share` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are county-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are county-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are county-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `declared` to `inc_share` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `declared` to `inc_share` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `declared` to `inc_share` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `declared` from outside the county's own choice. |
| S56 DiD mediation | No variable on the path from `declared` to `inc_share` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- jump in P(T) at the cutoff (|R| < 0.25): -0.013
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 0.96

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T ~ Bernoulli(0.53)
L = 0.68·T + 0.5·X1 + N(0,1)
M = 0.79·T + 0.4·X1 + 0·U + 0.79·W + 0.55·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.87·U + 0.69·W + 0.53·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.5·L + 0.42·M + εy
effect_i = 1.16 + 0.7·X2 + 0.47·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.87 − 0)·U + 0·W + (0.53 − 0)·Rf + 0.61·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.35·C1 + -0.42·C2 + 0.44·C3 + -0.32·C4
Y0part and Ypre += 0.44·C1 + 0.48·C2 + 0.5·C3 + 0.44·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

County election returns after severe weather events and federal disaster declarations. The data contain 6,000 rows.

`pop_k`, `swing`, `damage`, `religious`, `rural`, `news_trust`, `foreign_born_share`, `ideology`, `income_band` and `contact_score` were recorded at baseline, before `declared`. `damage_idx` is assessed damage per capita relative to the declaration threshold, which sits at 0.00. `declared` was assigned by a computer-generated lottery. `followup_mood` was recorded at the follow-up, at the same time as `inc_share`. Nothing else changes for counties at the cutoff of `damage_idx`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `swing` | in a swing state (1 = yes) |
| `damage` | storm damage, $m |
| `religious` | religious (1 = yes) |
| `rural` | lives in a rural area (1 = yes) |
| `news_trust` | trust in news media, 1–5 |
| `foreign_born_share` | foreign-born share of the area, % |
| `ideology` | self-placed ideology, 1–7 |
| `income_band` | household income band, 1–10 |
| `contact_score` | contact with outgroups, 1–5 |
| `damage_idx` | assessed damage per capita, relative to the threshold |
| `declared` | received a disaster declaration (1 = yes) |
| `followup_mood` | mood at follow-up, 1–5 |
| `inc_share` | incumbent party's share, % |

## Question

What is the average effect of a federal disaster declaration on incumbent party's share among counties in swing states?

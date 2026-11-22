# m_CDE_08_dataonly: S49 + S50 for CDE

**PASSED** verification after 1 attempt(s). Domain: liberia_order. Archetype: xs. Generated deterministically by `idbench.det` (seed 3816831737, replicate 8); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CDE**: Controlled Direct Effect (CDE) |
| Target strategies | **S49** Randomized treatment and mediator, **S50** No unmeasured treatment or mediator confounding |
| Question | If share of disputes resolved were held at 75.0 for everyone, what would be the average effect of completing the dispute-resolution training on violent incidents per 1000? |
| Truth | 4.1579 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | S1, S7 |
| Violated / absent | 0 / 34 |

## Target

- **S49 Randomized treatment and mediator**: estimate 4.063 (SE 0.183), z = 0.52. Every assumption holds.
- **S50 No unmeasured treatment or mediator confounding**: estimate 4.048 (SE 0.144), z = 0.77. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | also holds |  | 3.243 | 0.134 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 3.204 | 0.116 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | -0.005 | 0.044 | — |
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
| S49 Randomized treatment and mediator | **target** |  | 4.063 | 0.183 | — |
| S50 No unmeasured treatment or mediator confounding | **target** |  | 4.048 | 0.144 | — |
| S51 Imai et al. sequential ignorability | absent |  | 2.546 | 0.100 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S1**: Treatment is randomized; this identifies the total effect only.
- **S7**: Treatment is unconfounded given the covariates; this identifies the total effect only.

## How each strategy was violated

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All communities come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `violence` is recorded for the same communities as `trained`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `violence` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per community and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `violence` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are community-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are community-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are community-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S55 IV mediation | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S56 DiD mediation | `violence` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- effect of T on M (difference in means): -0.002

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T ~ Bernoulli(0.5)
L = 0.58·T + 0.5·X1 + N(0,1)
M ~ N(0,1)  (assigned at random)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.86·U + 0.67·W + 0.46·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.55·L + 0.55·M + εy
effect_i = 0.99 + 0.69·X2 + 0.6·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0.46·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.86 − 0)·U + 0·W + (0.46 − 0)·Rf + 0.64·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.38·C1 + -0.4·C2 + 0.37·C3
Y0part and Ypre += 0.47·C1 + 0.46·C2 + 0.47·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Rural communities in which local leaders were offered training in alternative dispute resolution. The data contain 6,000 rows.

`pop_k`, `plantation`, `road_km`, `homeowner`, `union_hh`, `party_id`, `news_days` and `church` were recorded at baseline, before `trained`. `trained` was assigned by a computer-generated lottery. `resolved` was set by the study team at random for each community, independently of `trained`. `meetings` and `resolved` were measured after `trained` began and before `violence`. `interest_followup` was recorded at the follow-up, at the same time as `violence`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, hundreds |
| `plantation` | near a plantation (1 = yes) |
| `road_km` | km to a road |
| `homeowner` | owns a home (1 = yes) |
| `union_hh` | union household (1 = yes) |
| `party_id` | party identification, 1–7 |
| `news_days` | days a week following the news |
| `church` | attends religious services weekly (1 = yes) |
| `trained` | leaders completed the training (1 = yes) |
| `meetings` | community meetings held |
| `resolved` | share of disputes resolved, % |
| `interest_followup` | political interest at follow-up, 1–4 |
| `violence` | violent incidents per 1000 |

## Question

If share of disputes resolved were held at 75.0 for everyone, what would be the average effect of completing the dispute-resolution training on violent incidents per 1000?

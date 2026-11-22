# s_S13_04_dataonly: S13 for ATE

**PASSED** verification after 1 attempt(s). Domain: deworm_ext. Archetype: xs. Generated deterministically by `idbench.det` (seed 4290234287, replicate 4); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S13** Surrogate index |
| Question | What is the average effect of deworming on adult monthly earnings across all children? |
| Truth | 2.9930 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'none'} |
| Also hold (logically implied) | none |
| Violated / absent | 0 / 37 |

## Target

- **S13 Surrogate index**: estimate 2.136 (SE 0.709), z = 1.21. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | absent |  | — | — | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | absent |  | — | — | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | **target** |  | 2.136 | 0.709 | — |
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
| S1 Randomization | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S7 Backdoor adjustment | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S14 Front-door adjustment | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S15 Proximal inference | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S16 IV | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S18 IV with homogeneity | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S19 IV with full support | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S20 IV with no always-takers | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S29 Sharp RDD | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S30 Fuzzy RDD | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S31 Local randomization RDD | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S32 RDD with strong assumptions | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S34 DiD | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S35 Staggered DiD | There are two outcome measurements per child and one adoption date; adoption is not staggered. |
| S36 Triple differences | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S37 Fuzzy DiD | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S41 Synthetic control | The data are child-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are child-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are child-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S50 No unmeasured treatment or mediator confounding | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S51 Imai et al. sequential ignorability | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S55 IV mediation | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S56 DiD mediation | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |
| S59 Experimental and observational data plus monotonicity | `earnings` is recorded only in the historical cohort, where nobody received `dewormed`; treatment and the long-term outcome are never observed for the same children. |

## Data diagnostics


## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
S ~ Bernoulli(0.5)  (1 = trial);  T ~ Bernoulli(0.5) if S = 1, else 0
L = 0·T + 0.5·X1 + N(0,1)
M = 0.73·T + 0.4·X1 + 0·U + 0·W + 0.42·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.16·U + 0.75·W + 0.44·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.54·L + 0.41·M + εy
effect_i = 0 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.16 − 0)·U + 0·W + (0.44 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.34·C1 + -0.42·C2 + 0.33·C3
Y0part and Ypre += 0.55·C1 + 0.45·C2 + 0.4·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A school deworming programme followed up for two decades with school records and adult earnings. The data contain 6,000 rows.

`age`, `girl`, `worm_load`, `distance_km`, `bmi`, `household_size`, `n_meds` and `insured_before` were recorded at baseline, before `dewormed`. `school_assigned` records whether the child's school was in the group assigned to the programme. It was determined by chance. The data combine two groups (`in_trial`): a trial (`in_trial` = 1) in which `dewormed` was assigned by lottery and `school_part` was recorded but follow-up ended before `earnings`; and an earlier cohort (`in_trial` = 0), before `dewormed` existed, in which both `school_part` and `earnings` were recorded. `nutrition` and `school_part` were measured after `dewormed` began and before `earnings`. `satisfaction` was recorded at the follow-up, at the same time as `earnings`. Apart from its effect on `dewormed`, `school_assigned` has no effect on `earnings`. No child is less likely to take `dewormed` because of `school_assigned`. `dewormed` has the same effect on `earnings` for every child. `dewormed` affects `earnings` only through `school_part`. Nothing unrecorded affects both `school_part` and `earnings`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age at baseline |
| `girl` | girl (1 = yes) |
| `worm_load` | worm-load index at baseline |
| `distance_km` | km to the nearest clinic |
| `bmi` | body-mass index |
| `household_size` | household members |
| `n_meds` | regular medications |
| `insured_before` | insured in the year before (1 = yes) |
| `school_assigned` | school assigned to the programme (1 = yes) |
| `dewormed` | received deworming (1 = yes) |
| `nutrition` | nutrition score |
| `school_part` | school participation two years later, % |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `earnings` | adult monthly earnings, $10s |
| `in_trial` | in the programme schools (1) or the earlier cohort (0) |

## Question

What is the average effect of deworming on adult monthly earnings across all children?

# n_NIE_01_full:  for NIE

**PASSED** verification after 1 attempt(s). Domain: cbt. Archetype: xs. Generated deterministically by `idbench.det` (seed 1356681937, replicate 1); no language model was used.

| Field | Value |
|---|---|
| Estimand | **NIE**: Natural Indirect Effect (NIE) |
| Target strategies |  |
| Question | What is the average effect on antisocial-behaviour index at 12 months of changing self-control index from its value without the treatment (completing the therapy programme) to its value with it, for young men who receive the treatment? |
| Truth | 5.6040 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'manip', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 5 / 33 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 41.679 | 0.642 | 18.74 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 34.439 | 0.565 | 17.00 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 9.405 | 0.409 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | -0.708 | 243.122 | — |
| S18 IV with homogeneity | absent |  | -0.708 | 243.122 | — |
| S19 IV with full support | absent |  | -0.708 | 243.122 | — |
| S20 IV with no always-takers | absent |  | -0.708 | 243.122 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | -0.858 | 26.694 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 29.336 | 0.537 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 29.336 | 0.537 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 26.785 | 0.549 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 25.861 | 0.478 | — |
| S51 Imai et al. sequential ignorability | violated | S51.2, S51.3, S51.5 | 6.068 | 0.404 | 0.38 (imprecise) |
| S55 IV mediation | violated | S55.1, S55.2 | -13.487 | 187.294 | 0.03 (imprecise) |
| S56 DiD mediation | violated | S56.2, S56.4 | 9.480 | 0.378 | 3.42 |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `completed` was chosen by the people involved; it depends on `age`, `married`, `gang_area` and `employed_before`, and on the man's impulsivity. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 1.06} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The man's impulsivity, which was not recorded, raises both the chance of `completed` and `antisocial`; {P1} and {P2} measure it only with error. | `T index += 1.06·U ;  Y += 1.12·U` | {"t_u": 1.06, "bu": 1.12} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S51 Imai et al. sequential ignorability

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S51.1 Positivity for treatment and mediator | Testable | no | | | | |
| S51.2 Treatment is unconfounded given X | Untestable | **yes** | The man's impulsivity, which was not recorded, raises both the chance of `completed` and `antisocial`; {P1} and {P2} measure it only with error. | `T index += 1.06·U ;  Y += 1.12·U` | {"t_u": 1.06, "bu": 1.12} | description |
| S51.3 Mediator is unconfounded given treatment and X | Untestable | **yes** | The man's peer network, which was not recorded, moves both `self_control` and `antisocial`. | `M += 0.76·W ;  Y += 0.76·W` | {"m_w": 0.76, "y_w": 0.76} | description |
| S51.4 Cross-world independence: Y(t, m) ⫫ M(t′) | X | Untestable | no | | | | |
| S51.5 No mediator-outcome confounder is affected by treatment | Untestable | **yes** | `hours_work` is changed by `completed` and then affects both `self_control` and `antisocial`: a mediator-outcome confounder that treatment itself moves. | `L = 0.7·T + … ;  M += 0.42·L ;  Y += 0.47·L` | {"l_t": 0.7, "l_m": 0.42, "l_y": 0.47} | description |
| S51.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S51.7 No interference between units | Untestable | no | | | | |

### S55 IV mediation

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S55.1 Instrument affects treatment | Testable | **yes** | `offered` does not change who gets `completed`: `completed` was chosen by the people involved; it depends on `age`, `married`, `gang_area` and `employed_before`, and on the man's impulsivity. | `no Z term in the treatment equation` | {"t_mode": "index", "t_z": 0.0} | data |
| S55.2 A second instrument affects the mediator | Testable | **yes** | `cash` does not move `self_control`. | `no Z2 term in the mediator equation` | {"m_z2": 0.0} | data |
| S55.3 Instrument is as good as random | Untestable | no | | | | |
| S55.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S55.5 The mediator's instrument is as good as random and affects the outcome only through the mediator | Untestable | no | | | | |
| S55.6 Monotonicity: no defiers | Untestable | no | | | | |
| S55.7 The mediator responds to its instrument in the same direction for everyone | Untestable | no | | | | |
| S55.8 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S55.9 No interference between units | Untestable | no | | | | |

### S56 DiD mediation

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S56.1 Treatment affects the mediator | Testable | no | | | | |
| S56.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `completed` was chosen by the people involved; it depends on `age`, `married`, `gang_area` and `employed_before`, and on the man's impulsivity. | `` | {"t_mode": "index"} | description |
| S56.3 Treatment moves the mediator in the same direction for everyone | Untestable | no | | | | |
| S56.4 Without treatment, outcome trends would be parallel across groups defined by how the mediator responds | Untestable | **yes** | The man's peer network, which was not recorded, drives how `self_control` responds and matters for `antisocial` but not equally for `antisocial_base`: outcome trends differ across mediator groups. | `Y += 0.76·W ;  Ypre += 0.0·W` | {"y_w": 0.76, "y_w_pre": 0.0} | description |
| S56.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S56.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All young men come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `antisocial` is recorded for the same young men as `completed`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per young man and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are young man-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are young man-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are young man-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 3.5
- P(T=1 | Z off): 0.455
- P(T=1 | Z on): 0.431
- effect of T on M (difference in means): 1.18
- baseline outcome gap, treated minus untreated: 1.04
- first_stage_F (Z2 on M): 0.4

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.23 + 0.94(0.6·X1 + X2 − 0.45) + 1.06·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.7·T + 0.5·X1 + N(0,1)
M = 0.64·T + 0.4·X1 + 0·U + 0.76·W + 0.42·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.12·U + 0.76·W + 0.6·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.47·L + 0.6·M + εy
effect_i = 1.06 + 0.62·X2 + 0.46·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.12 − 0.52)·U + 0·W + (0.6 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.33·C1 + -0.42·C2
Y0part and Ypre += 0.49·C1 + 0.51·C2
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A programme for high-risk young men that offered group therapy and, separately, cash grants. The data contain 6,000 rows.

`age`, `married`, `drug_use`, `gang_area`, `employed_before`, `age_first_arrest` and `household_income` were recorded at baseline, before `completed`. `offered` records whether the young man was offered the therapy. It was determined by chance. `cash` records whether the young man received a separate cash grant. `completed` was chosen by the young men and the staff working with them; the choice took account of `age`, `married`, `gang_area` and `employed_before`. The choice also depended on the man's impulsivity, which was not recorded. `self_control` also depended on the man's peer network, which was not recorded and which also shapes `antisocial`. `antisocial_base` is the same outcome as `antisocial`, measured once earlier; it was measured before `completed` began. `hours_work` and `self_control` were measured after `completed` began and before `antisocial`. `police_contacts` was recorded at the follow-up, at the same time as `antisocial`. Apart from its effect on `completed`, `offered` has no effect on `antisocial`. No young man is less likely to take `completed` because of `offered`. Apart from its effect on `self_control`, `cash` has no effect on `antisocial`.

The man's peer network, which was not recorded, drives how `self_control` responds and matters for `antisocial` but not equally for `antisocial_base`: outcome trends differ across mediator groups. `hours_work` is changed by `completed` and then affects both `self_control` and `antisocial`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `married` | married (1 = yes) |
| `drug_use` | drug-use score |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `employed_before` | employed in the year before (1 = yes) |
| `age_first_arrest` | age at first arrest |
| `household_income` | household income, $1000s |
| `offered` | offered the therapy (1 = yes) |
| `cash` | received a cash grant (1 = yes) |
| `completed` | completed eight weeks of therapy (1 = yes) |
| `hours_work` | weekly hours of legal work |
| `self_control` | self-control index |
| `antisocial_base` | antisocial-behaviour index at baseline |
| `police_contacts` | police contacts after baseline |
| `antisocial` | antisocial-behaviour index at 12 months |

## Question

What is the average effect on antisocial-behaviour index at 12 months of changing self-control index from its value without the treatment (completing the therapy programme) to its value with it, for young men who receive the treatment?

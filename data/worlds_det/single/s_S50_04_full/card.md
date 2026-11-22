# s_S50_04_full: S50 for CDE

**PASSED** verification after 1 attempt(s). Domain: cbt. Archetype: xs. Generated deterministically by `idbench.det` (seed 411225729, replicate 4); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CDE**: Controlled Direct Effect (CDE) |
| Target strategies | **S50** No unmeasured treatment or mediator confounding |
| Question | If self-control index were held at 70.7 for everyone, what would be the average effect of completing the therapy programme on antisocial-behaviour index at 12 months? |
| Truth | 19.9485 |
| Decoy violations picked (rotation) | {'iv': 'excl', 'rd': 'nojump', 'did': 'ant'} |
| Also hold (logically implied) | S7 |
| Violated / absent | 3 / 33 |

## Target

- **S50 No unmeasured treatment or mediator confounding**: estimate 20.320 (SE 0.675), z = 0.55. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 36.778 | 0.760 | 7.38 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 26.968 | 0.653 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 10.084 | 0.398 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 49.391 | 2.377 | — |
| S18 IV with homogeneity | absent |  | 49.391 | 2.377 | — |
| S19 IV with full support | absent |  | 49.391 | 2.377 | — |
| S20 IV with no always-takers | absent |  | 49.391 | 2.377 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 53.256 | 2.989 | — |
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
| S49 Randomized treatment and mediator | violated | S49.2 | 20.451 | 0.750 | 0.22 ⚠ close to truth |
| S50 No unmeasured treatment or mediator confounding | **target** |  | 20.320 | 0.675 | — |
| S51 Imai et al. sequential ignorability | absent |  | 14.620 | 0.713 | — |
| S55 IV mediation | violated | S55.4, S55.2 | 143.868 | 125.075 | 0.33 (imprecise) |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S7**: Treatment is unconfounded given the covariates; this identifies the total effect only.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `completed` was chosen by the people involved; it depends on `age`, `married`, `age_first_arrest`, `prior_arrests` and `offered`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S49 Randomized treatment and mediator

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S49.1 Each treatment and mediator combination occurs | Testable | no | | | | |
| S49.2 Treatment and mediator were randomly assigned | By design | **yes** | `self_control` was not assigned at random; it follows from `completed`, `age`, `hours_work` and unrecorded factors. Treatment was not randomized: `completed` was chosen by the people involved; it depends on `age`, `married`, `age_first_arrest`, `prior_arrests` and `offered`. | `M = m_t·T + 0.4·X1 + m_w·W + l_m·L + noise` | {"m_mode": "natural", "t_mode": "index"} | description |
| S49.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S49.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S49.5 No interference between units | Untestable | no | | | | |

### S55 IV mediation

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S55.1 Instrument affects treatment | Testable | no | | | | |
| S55.2 A second instrument affects the mediator | Testable | **yes** | `cash` does not move `self_control`. | `no Z2 term in the mediator equation` | {"m_z2": 0.0} | data |
| S55.3 Instrument is as good as random | Untestable | no | | | | |
| S55.4 Exclusion: instrument affects the outcome only through treatment | Untestable | **yes** | `offered` changes `antisocial` directly, whether or not the young man takes `completed`. | `Y += 0.67·Z` | {"y_z": 0.67} | description |
| S55.5 The mediator's instrument is as good as random and affects the outcome only through the mediator | Untestable | no | | | | |
| S55.6 Monotonicity: no defiers | Untestable | no | | | | |
| S55.7 The mediator responds to its instrument in the same direction for everyone | Untestable | no | | | | |
| S55.8 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S55.9 No interference between units | Untestable | no | | | | |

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
| S34 DiD | `antisocial` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per young man and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `antisocial` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are young man-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are young man-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are young man-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S56 DiD mediation | `antisocial` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 639.3
- P(T=1 | Z off): 0.3
- P(T=1 | Z on): 0.609
- effect of T on M (difference in means): 1.331
- first_stage_F (Z2 on M): 0.1

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.23 + 0.69(0.6·X1 + X2 − 0.45) + 0·U + 1.46·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.58·T + 0.5·X1 + N(0,1)
M = 0.77·T + 0.4·X1 + 0·U + 0·W + 0.51·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.14·U + 0.59·W + 0.44·Rf + 0.67·Zc + 0·E + 0·P1 + 0·Z2 + 0.46·L + 0.58·M + εy
effect_i = 1.17 + 0.53·X2 + 0.57·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0.32·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.14 − 0)·U + 0·W + (0.44 − 0)·Rf + 0.72·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.35·C1 + -0.44·C2
Y0part and Ypre += 0.6·C1 + 0.43·C2
irrelevant covariates N1 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A programme for high-risk young men that offered group therapy and, separately, cash grants. The data contain 6,000 rows.

`age`, `married`, `drug_use`, `age_first_arrest`, `prior_arrests` and `household_income` were recorded at baseline, before `completed`. `offered` records whether the young man was offered the therapy. It was determined by chance. `cash` records whether the young man received a separate cash grant. `completed` was chosen by the young men and the staff working with them; the choice took account of `age`, `married`, `age_first_arrest`, `prior_arrests` and `offered`. Nothing else entered the choice. `hours_work` and `self_control` were measured after `completed` began and before `antisocial`. `police_contacts` was recorded at the follow-up, at the same time as `antisocial`. No young man is less likely to take `completed` because of `offered`. Nothing unrecorded affects both `self_control` and `antisocial`. Apart from its effect on `self_control`, `cash` has no effect on `antisocial`.

`offered` changes `antisocial` directly, whether or not the young man takes `completed`. `self_control` was not assigned at random; it follows from `completed`, `age`, `hours_work` and unrecorded factors. Treatment was not randomized: `completed` was chosen by the people involved; it depends on `age`, `married`, `age_first_arrest`, `prior_arrests` and `offered`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `married` | married (1 = yes) |
| `drug_use` | drug-use score |
| `age_first_arrest` | age at first arrest |
| `prior_arrests` | prior arrests |
| `household_income` | household income, $1000s |
| `offered` | offered the therapy (1 = yes) |
| `cash` | received a cash grant (1 = yes) |
| `completed` | completed eight weeks of therapy (1 = yes) |
| `hours_work` | weekly hours of legal work |
| `self_control` | self-control index |
| `police_contacts` | police contacts after baseline |
| `antisocial` | antisocial-behaviour index at 12 months |

## Question

If self-control index were held at 70.7 for everyone, what would be the average effect of completing the therapy programme on antisocial-behaviour index at 12 months?

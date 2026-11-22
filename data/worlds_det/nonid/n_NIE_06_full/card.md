# n_NIE_06_full:  for NIE

**PASSED** verification after 1 attempt(s). Domain: tax_code. Archetype: xs. Generated deterministically by `idbench.det` (seed 3468281714, replicate 6); no language model was used.

| Field | Value |
|---|---|
| Estimand | **NIE**: Natural Indirect Effect (NIE) |
| Target strategies |  |
| Question | What is the average effect on annual earnings of changing knowledge score from its value without the treatment (understanding the credit schedule) to its value with it, for recipients who receive the treatment? |
| Truth | 3.4689 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'nojump', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 5 / 33 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 25.360 | 0.473 | 15.43 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 20.359 | 0.417 | 13.49 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 6.289 | 0.245 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 34.151 | 543.640 | — |
| S18 IV with homogeneity | absent |  | 34.151 | 543.640 | — |
| S19 IV with full support | absent |  | 34.151 | 543.640 | — |
| S20 IV with no always-takers | absent |  | 34.151 | 543.640 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 22.632 | 15.292 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 18.151 | 0.337 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 18.151 | 0.337 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 15.366 | 0.433 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 14.813 | 0.408 | — |
| S51 Imai et al. sequential ignorability | violated | S51.2, S51.3, S51.5 | 3.483 | 0.228 | 0.02 ⚠ close to truth |
| S55 IV mediation | violated | S55.1, S55.2 | 213.091 | 390.706 | 0.18 (imprecise) |
| S56 DiD mediation | violated | S56.2, S56.4 | 6.215 | 0.232 | 3.95 |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `understood` was chosen by the people involved; it depends on `age`, `female`, `age_band`, `email_opens` and `past_purchases`, and on the recipient's work attachment. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.86} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The recipient's work attachment, which was not recorded, raises both the chance of `understood` and `earnings`; {P1} and {P2} measure it only with error. | `T index += 0.86·U ;  Y += 1.1·U` | {"t_u": 0.86, "bu": 1.1} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S51 Imai et al. sequential ignorability

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S51.1 Positivity for treatment and mediator | Testable | no | | | | |
| S51.2 Treatment is unconfounded given X | Untestable | **yes** | The recipient's work attachment, which was not recorded, raises both the chance of `understood` and `earnings`; {P1} and {P2} measure it only with error. | `T index += 0.86·U ;  Y += 1.1·U` | {"t_u": 0.86, "bu": 1.1} | description |
| S51.3 Mediator is unconfounded given treatment and X | Untestable | **yes** | The recipient's financial literacy, which was not recorded, moves both `knowledge` and `earnings`. | `M += 0.57·W ;  Y += 0.71·W` | {"m_w": 0.57, "y_w": 0.71} | description |
| S51.4 Cross-world independence: Y(t, m) ⫫ M(t′) | X | Untestable | no | | | | |
| S51.5 No mediator-outcome confounder is affected by treatment | Untestable | **yes** | `planner_use` is changed by `understood` and then affects both `knowledge` and `earnings`: a mediator-outcome confounder that treatment itself moves. | `L = 0.71·T + … ;  M += 0.44·L ;  Y += 0.58·L` | {"l_t": 0.71, "l_m": 0.44, "l_y": 0.58} | description |
| S51.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S51.7 No interference between units | Untestable | no | | | | |

### S55 IV mediation

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S55.1 Instrument affects treatment | Testable | **yes** | `info_session` does not change who gets `understood`: `understood` was chosen by the people involved; it depends on `age`, `female`, `age_band`, `email_opens` and `past_purchases`, and on the recipient's work attachment. | `no Z term in the treatment equation` | {"t_mode": "index", "t_z": 0.0} | data |
| S55.2 A second instrument affects the mediator | Testable | **yes** | `followup` does not move `knowledge`. | `no Z2 term in the mediator equation` | {"m_z2": 0.0} | data |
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
| S56.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `understood` was chosen by the people involved; it depends on `age`, `female`, `age_band`, `email_opens` and `past_purchases`, and on the recipient's work attachment. | `` | {"t_mode": "index"} | description |
| S56.3 Treatment moves the mediator in the same direction for everyone | Untestable | no | | | | |
| S56.4 Without treatment, outcome trends would be parallel across groups defined by how the mediator responds | Untestable | **yes** | The recipient's financial literacy, which was not recorded, drives how `knowledge` responds and matters for `earnings` but not equally for `earn_prev`: outcome trends differ across mediator groups. | `Y += 0.71·W ;  Ypre += 0.0·W` | {"y_w": 0.71, "y_w_pre": 0.0} | description |
| S56.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S56.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All recipients come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `earnings` is recorded for the same recipients as `understood`; there is no experimental sample with only short-term outcomes. |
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
| S35 Staggered DiD | There are two outcome measurements per recipient and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are recipient-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are recipient-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are recipient-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 0.4
- P(T=1 | Z off): 0.46
- P(T=1 | Z on): 0.468
- effect of T on M (difference in means): 1.284
- baseline outcome gap, treated minus untreated: 0.997
- first_stage_F (Z2 on M): 0.0

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.19 + 0.81(0.6·X1 + X2 − 0.45) + 0.86·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.71·T + 0.5·X1 + N(0,1)
M = 0.72·T + 0.4·X1 + 0·U + 0.57·W + 0.44·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.1·U + 0.71·W + 0.58·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.58·L + 0.56·M + εy
effect_i = 1.08 + 0.7·X2 + 0.54·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.1 − 0.48)·U + 0·W + (0.58 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.33·C1 + -0.34·C2 + 0.37·C3
Y0part and Ypre += 0.59·C1 + 0.41·C2 + 0.42·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Tax-credit recipients at tax-preparation offices, some of whom were taught how the credit schedule works. The data contain 6,000 rows.

`age`, `female`, `kids`, `age_band`, `email_opens`, `past_purchases`, `app_user`, `tenure_months` and `credit_score` were recorded at baseline, before `understood`. `info_session` records whether the recipient got the information session. It was determined by chance. `followup` records whether the recipient received a separate reminder aimed at `knowledge`, assigned by a separate lottery. `understood` was chosen by the recipients and the staff working with them; the choice took account of `age`, `female`, `age_band`, `email_opens` and `past_purchases`. The choice also depended on the recipient's work attachment, which was not recorded. `knowledge` also depended on the recipient's financial literacy, which was not recorded and which also shapes `earnings`. `earn_prev` is the same outcome as `earnings`, measured once earlier; it was measured before `understood` began. `planner_use` and `knowledge` were measured after `understood` began and before `earnings`. `complaints` was recorded at the follow-up, at the same time as `earnings`. Apart from its effect on `understood`, `info_session` has no effect on `earnings`. No recipient is less likely to take `understood` because of `info_session`. Apart from its effect on `knowledge`, `followup` has no effect on `earnings`.

`planner_use` is changed by `understood` and then affects both `knowledge` and `earnings`: a mediator-outcome confounder that treatment itself moves. The recipient's financial literacy, which was not recorded, drives how `knowledge` responds and matters for `earnings` but not equally for `earn_prev`: outcome trends differ across mediator groups.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `kids` | number of children |
| `age_band` | age band, 1–6 |
| `email_opens` | share of emails opened before baseline, % |
| `past_purchases` | purchases in the prior year |
| `app_user` | uses the mobile app (1 = yes) |
| `tenure_months` | months as a customer |
| `credit_score` | credit score |
| `info_session` | got the information session (1 = yes) |
| `followup` | got a follow-up letter (1 = yes) |
| `understood` | passed the schedule quiz (1 = yes) |
| `planner_use` | used the earnings planner, times |
| `knowledge` | knowledge score |
| `earn_prev` | earnings the year before |
| `complaints` | complaints after baseline |
| `earnings` | annual earnings, $1000s |

## Question

What is the average effect on annual earnings of changing knowledge score from its value without the treatment (understanding the credit schedule) to its value with it, for recipients who receive the treatment?

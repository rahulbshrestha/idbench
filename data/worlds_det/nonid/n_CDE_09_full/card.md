# n_CDE_09_full:  for CDE

**PASSED** verification after 1 attempt(s). Domain: reminders. Archetype: xs. Generated deterministically by `idbench.det` (seed 436735372, replicate 9); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CDE**: Controlled Direct Effect (CDE) |
| Target strategies |  |
| Question | If deposits made were held at 13.0 for everyone, what would be the average effect of monthly reminders on account balance? |
| Truth | 184.7634 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'manip', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 34 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 455.572 | 8.333 | 10.83 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 357.252 | 7.578 | 7.59 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 99.587 | 4.670 | — |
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
| S49 Randomized treatment and mediator | violated | S49.2 | 283.820 | 7.214 | 4.58 |
| S50 No unmeasured treatment or mediator confounding | violated | S50.2, S50.3 | 271.223 | 6.255 | 4.61 |
| S51 Imai et al. sequential ignorability | absent |  | 251.433 | 6.285 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `reminded` was chosen by the people involved; it depends on `age`, `female`, `email_opens`, `app_user`, `tenure_months` and `age_band`, and on the saver's discipline. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 1.03} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The saver's discipline, which was not recorded, raises both the chance of `reminded` and `balance`; {P1} and {P2} measure it only with error. | `T index += 1.03·U ;  Y += 0.98·U` | {"t_u": 1.03, "bu": 0.98} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S49 Randomized treatment and mediator

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S49.1 Each treatment and mediator combination occurs | Testable | no | | | | |
| S49.2 Treatment and mediator were randomly assigned | By design | **yes** | `deposits` was not assigned at random; it follows from `reminded`, `age`, `logins` and unrecorded factors. Treatment was not randomized: `reminded` was chosen by the people involved; it depends on `age`, `female`, `email_opens`, `app_user`, `tenure_months` and `age_band`, and on the saver's discipline. | `M = m_t·T + 0.4·X1 + m_w·W + l_m·L + noise` | {"m_mode": "natural", "t_mode": "index"} | description |
| S49.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S49.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S49.5 No interference between units | Untestable | no | | | | |

### S50 No unmeasured treatment or mediator confounding

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S50.1 Positivity for treatment and mediator | Testable | no | | | | |
| S50.2 Treatment is unconfounded given X | Untestable | **yes** | The saver's discipline, which was not recorded, raises both the chance of `reminded` and `balance`; {P1} and {P2} measure it only with error. | `T index += 1.03·U ;  Y += 0.98·U` | {"t_u": 1.03, "bu": 0.98} | description |
| S50.3 Mediator is unconfounded given treatment and X | Untestable | **yes** | The saver's attention to finances, which was not recorded, moves both `deposits` and `balance`. | `M += 0.72·W ;  Y += 0.59·W` | {"m_w": 0.72, "y_w": 0.59} | description |
| S50.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S50.5 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All savers come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `balance` is recorded for the same savers as `reminded`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `reminded` from outside the saver's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `reminded` from outside the saver's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `reminded` from outside the saver's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `reminded` from outside the saver's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `reminded` from outside the saver's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `balance` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per saver and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `balance` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are saver-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are saver-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are saver-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S55 IV mediation | No instrument is recorded: no variable shifts `reminded` from outside the saver's own choice. |
| S56 DiD mediation | `balance` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- effect of T on M (difference in means): 1.23

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.21 + 0.95(0.6·X1 + X2 − 0.45) + 1.03·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.49·T + 0.5·X1 + N(0,1)
M = 0.7·T + 0.4·X1 + 0·U + 0.72·W + 0.58·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.98·U + 0.59·W + 0.42·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.58·L + 0.46·M + εy
effect_i = 0.95 + 0.68·X2 + 0.51·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.98 − 0.6)·U + 0·W + (0.42 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.35·C1 + -0.36·C2 + 0.4·C3 + -0.48·C4
Y0part and Ypre += 0.53·C1 + 0.54·C2 + 0.47·C3 + 0.43·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Bank customers who opened commitment savings accounts and received text-message reminders. The data contain 6,000 rows.

`age`, `female`, `income`, `email_opens`, `app_user`, `tenure_months`, `age_band`, `urban`, `credit_score` and `past_purchases` were recorded at baseline, before `reminded`. `reminded` was chosen by the savers and the staff working with them; the choice took account of `age`, `female`, `email_opens`, `app_user`, `tenure_months` and `age_band`. The choice also depended on the saver's discipline, which was not recorded. `deposits` also depended on the saver's attention to finances, which was not recorded and which also shapes `balance`. `logins` and `deposits` were measured after `reminded` began and before `balance`. `complaints` was recorded at the follow-up, at the same time as `balance`.

`deposits` was not assigned at random; it follows from `reminded`, `age`, `logins` and unrecorded factors. Treatment was not randomized: `reminded` was chosen by the people involved; it depends on `age`, `female`, `email_opens`, `app_user`, `tenure_months` and `age_band`, and on the saver's discipline.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income` | monthly income, $100s |
| `email_opens` | share of emails opened before baseline, % |
| `app_user` | uses the mobile app (1 = yes) |
| `tenure_months` | months as a customer |
| `age_band` | age band, 1–6 |
| `urban` | lives in a city (1 = yes) |
| `credit_score` | credit score |
| `past_purchases` | purchases in the prior year |
| `reminded` | received monthly reminders (1 = yes) |
| `logins` | account logins |
| `deposits` | deposits made |
| `complaints` | complaints after baseline |
| `balance` | account balance, $ |

## Question

If deposits made were held at 13.0 for everyone, what would be the average effect of monthly reminders on account balance?

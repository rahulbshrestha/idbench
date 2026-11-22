# hn_NDE_04_full:  for NDE

**PASSED** verification after 1 attempt(s). Domain: immigration_info. Archetype: xs. Generated deterministically by `idbench.det` (seed 3166145172, replicate 4); no language model was used.

| Field | Value |
|---|---|
| Estimand | **NDE**: Natural Direct Effect (NDE) |
| Target strategies |  |
| Question | What is the average effect of being shown the information about naturalisation on support for easing naturalisation that does not run through knowledge of the process, that is, with knowledge of the process kept at the value it would take without the treatment? |
| Truth | 27.1750 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'nojump', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 35 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 70.620 | 3.139 | 4.61 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 57.244 | 2.565 | 3.91 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 22.606 | 1.752 | — |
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
| S49 Randomized treatment and mediator | absent |  | 39.684 | 3.078 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 39.413 | 2.565 | — |
| S51 Imai et al. sequential ignorability | violated | S51.2, S51.3, S51.5 | 33.438 | 2.741 | 0.76 (imprecise) |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `informed` was chosen by the people involved; it depends on `age`, `female`, `religious`, `news_trust`, `contact_score` and `ideology`, and on the respondent's ideology. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.505} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The respondent's ideology, which was not recorded, raises both the chance of `informed` and `support`; {P1} and {P2} measure it only with error. | `T index += 0.505·U ;  Y += 1.2·U` | {"t_u": 0.505, "bu": 1.2} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S51 Imai et al. sequential ignorability

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S51.1 Positivity for treatment and mediator | Testable | no | | | | |
| S51.2 Treatment is unconfounded given X | Untestable | **yes** | The respondent's ideology, which was not recorded, raises both the chance of `informed` and `support`; {P1} and {P2} measure it only with error. | `T index += 0.505·U ;  Y += 1.2·U` | {"t_u": 0.505, "bu": 1.2} | description |
| S51.3 Mediator is unconfounded given treatment and X | Untestable | **yes** | The respondent's prior views on naturalisation, which was not recorded, moves both `knowledge` and `support`. | `M += 0.36·W ;  Y += 0.81·W` | {"m_w": 0.36, "y_w": 0.81} | description |
| S51.4 Cross-world independence: Y(t, m) ⫫ M(t′) | X | Untestable | no | | | | |
| S51.5 No mediator-outcome confounder is affected by treatment | Untestable | **yes** | `read_time` is changed by `informed` and then affects both `knowledge` and `support`: a mediator-outcome confounder that treatment itself moves. | `L = 0.52·T + … ;  M += 0.5·L ;  Y += 0.51·L` | {"l_t": 0.52, "l_m": 0.5, "l_y": 0.51} | description |
| S51.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S51.7 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All respondents come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `support` is recorded for the same respondents as `informed`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `informed` from outside the respondent's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `informed` from outside the respondent's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `informed` from outside the respondent's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `informed` from outside the respondent's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `informed` from outside the respondent's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `support` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per respondent and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `support` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are respondent-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are respondent-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are respondent-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S55 IV mediation | No instrument is recorded: no variable shifts `informed` from outside the respondent's own choice. |
| S56 DiD mediation | `support` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- effect of T on M (difference in means): 1.333

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.19 + 0.67(0.6·X1 + X2 − 0.45) + 0.505·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.52·T + 0.5·X1 + N(0,1)
M = 0.87·T + 0.4·X1 + 0·U + 0.36·W + 0.5·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.2·U + 0.81·W + 0.54·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.51·L + 0.56·M + εy
effect_i = 0.86 + 0.52·X2 + 0.59·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.2 − 0.265)·U + 0·W + (0.54 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.42·C1 + -0.4·C2 + 0.37·C3 + -0.42·C4
Y0part and Ypre += 0.6·C1 + 0.42·C2 + 0.58·C3 + 0.6·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.57·(X1² − 1);  Y0part and Ypre += 0.66·(X1² − 1) + 0.66·X3·(X2 − 0.45)
```

## Description the tested model sees

An online survey experiment informing voters about how hard the naturalisation process is. The data contain 1,500 rows.

`age`, `female`, `school_years`, `religious`, `news_trust`, `contact_score`, `ideology`, `rural`, `income_band` and `foreign_born_share` were recorded at baseline, before `informed`. `informed` was chosen by the respondents and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the respondent's ideology, which was not recorded. `knowledge` also depended on the respondent's prior views on naturalisation, which was not recorded and which also shapes `support`. `read_time` and `knowledge` were measured after `informed` began and before `support`. `followup_mood` comes from the follow-up survey.

`read_time` is changed by `informed` and then affects both `knowledge` and `support`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `religious` | religious (1 = yes) |
| `news_trust` | trust in news media, 1–5 |
| `contact_score` | contact with outgroups, 1–5 |
| `ideology` | self-placed ideology, 1–7 |
| `rural` | lives in a rural area (1 = yes) |
| `income_band` | household income band, 1–10 |
| `foreign_born_share` | foreign-born share of the area, % |
| `informed` | shown the information about the process (1 = yes) |
| `read_time` | seconds spent on the page |
| `knowledge` | knowledge of the process, 0–10 |
| `followup_mood` | mood at follow-up, 1–5 |
| `support` | support for easing naturalisation, 0–100 |

## Question

What is the average effect of being shown the information about naturalisation on support for easing naturalisation that does not run through knowledge of the process, that is, with knowledge of the process kept at the value it would take without the treatment?

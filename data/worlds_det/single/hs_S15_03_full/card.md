# hs_S15_03_full: S15 for ATE

**PASSED** verification after 1 attempt(s). Domain: wfh. Archetype: xs. Generated deterministically by `idbench.det` (seed 539551147, replicate 3); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S15** Proximal inference |
| Question | What is the average effect of working from home on calls handled per week across all employees? |
| Truth | 655.7150 |
| Decoy violations picked (rotation) | {'iv': 'excl', 'rd': 'manip', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 5 / 32 |

## Target

- **S15 Proximal inference**: estimate 659.763 (SE 34.486), z = 0.12. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 1209.220 | 44.228 | 4.17 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 676.391 | 36.758 | 0.19 ⚠ close to truth |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | **target** |  | 659.763 | 34.486 | — |
| S16 IV | absent |  | 971.812 | 172.574 | — |
| S18 IV with homogeneity | violated | S18.3, S18.5 | 971.812 | 172.574 | 0.61 (imprecise) |
| S19 IV with full support | violated | S19.4, S19.2 | 971.812 | 172.574 | 0.61 (imprecise) |
| S20 IV with no always-takers | absent |  | 971.812 | 172.574 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 794.576 | 258.129 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 644.605 | 36.058 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | violated | S39.3, S39.2, S39.4 | 644.605 | 36.058 | 0.10 ⚠ close to truth |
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

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `wfh` was chosen by the people involved; it depends on `tenure`, `married`, `months_unemp`, `prior_wage`, `experience` and `won_wfh`, and on the employee's diligence. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.39} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The employee's diligence, which was not recorded, raises both the chance of `wfh` and `calls`; `rating_q1` and `rating_q2` measure it only with error. | `T index += 0.39·U ;  Y += 0.93·U` | {"t_u": 0.39, "bu": 0.93} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S18 IV with homogeneity

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S18.1 Instrument affects treatment | Testable | no | | | | |
| S18.2 Instrument is as good as random | Untestable | no | | | | |
| S18.3 Exclusion: instrument affects the outcome only through treatment | Untestable | **yes** | `won_wfh` changes `calls` directly, whether or not the employee takes `wfh`. | `Y += 0.26·Z` | {"y_z": 0.26} | description |
| S18.4 Monotonicity: no defiers | Untestable | no | | | | |
| S18.5 Effect homogeneity conditions hold | Untestable | **yes** | The effect differs across employees (it varies with `married`), so the complier effect is not the population effect. | `effect_i = 1.02 + 0.69·X2 + 0.0·U + 0.0·R + 0.0·(Y0_i − mean)` | {"tau_x2": 0.69, "tau_u": 0.0, "tau_r": 0.0, "tau_rank": 0.0} | description |
| S18.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S18.7 No interference between units | Untestable | no | | | | |

### S19 IV with full support

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S19.1 Instrument affects treatment | Testable | no | | | | |
| S19.2 Treatment probability reaches 0 and 1 across instrument values | Testable | **yes** | At every value of `won_wfh` some employees take `wfh` and some do not; the treatment probability never reaches 0 or 1. | `0 < P(T=1 | Z=z) < 1 for all z` | {"z_kind": "binary", "t_z": 1.49} | data |
| S19.3 Instrument is as good as random | Untestable | no | | | | |
| S19.4 Exclusion: instrument affects the outcome only through treatment | Untestable | **yes** | `won_wfh` changes `calls` directly, whether or not the employee takes `wfh`. | `Y += 0.26·Z` | {"y_z": 0.26} | description |
| S19.5 Monotonicity: no defiers | Untestable | no | | | | |
| S19.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S19.7 No interference between units | Untestable | no | | | | |

### S39 DiD with strong assumptions

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S39.1 Observed group composition is stable over time | Testable | no | | | | |
| S39.2 Parallel trends without treatment | Untestable | **yes** | `won_wfh` affects `calls` but not `calls_before`, and it also drives `wfh`: the outcome changed differently for treated and untreated employees. | `Y += 0.26·Z (not in Ypre)` | {"y_z": 0.26, "t_z": 1.49} | description |
| S39.3 No anticipation | Untestable | **yes** | `calls_before` was measured after `wfh` was known, and treated employees had already responded. | `Ypre += 0.28·T` | {"ant": 0.28} | description |
| S39.4 An assumption extends effects from the treated to the untreated | Untestable | **yes** | The effect differs between the kinds of employees that take `wfh` and those that do not, so the effect on the treated does not extend to the rest. | `effect_i = 1.02 + 0.69·X2 + 0.0·U` | {"tau_x2": 0.69, "tau_u": 0.0} | description |
| S39.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S39.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All employees come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `calls` is recorded for the same employees as `wfh`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `wfh` to `calls` is recorded. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per employee and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S41 Synthetic control | The data are employee-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are employee-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are employee-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `wfh` to `calls` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `wfh` to `calls` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `wfh` to `calls` is recorded. |
| S55 IV mediation | No variable on the path from `wfh` to `calls` is recorded. |
| S56 DiD mediation | No variable on the path from `wfh` to `calls` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 117.3
- P(T=1 | Z off): 0.313
- P(T=1 | Z on): 0.581
- corr(P1, T): 0.122
- baseline outcome gap, treated minus untreated: 1.772

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.2 + 0.84(0.6·X1 + X2 − 0.45) + 0.39·U + 1.49·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.51·T + 0.5·X1 + N(0,1)
M = 0.92·T + 0.4·X1 + 0·U + 0.415·W + 0.55·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.93·U + 0.84·W + 0.49·Rf + 0.26·Zc + 0·E + 0·P1 + 0·Z2 + 0.43·L + 0.53·M + εy
effect_i = 1.02 + 0.69·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.93 − 0)·U + 0·W + (0.49 − 0)·Rf + 0.28·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.41·C1 + -0.42·C2 + 0.42·C3
Y0part and Ypre += 0.52·C1 + 0.55·C2 + 0.42·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.43·(X1² − 1);  Y0part and Ypre += 0.95·(X1² − 1) + 0.95·X3·(X2 − 0.45)
```

## Description the tested model sees

Call-centre employees at a travel agency, some of whom were allowed to work from home. The data contain 1,500 rows.

`tenure`, `married`, `commute`, `months_unemp`, `prior_wage`, `experience`, `children`, `region_unemp` and `union` were recorded at baseline, before `wfh`. `rating_q1` and `rating_q2` are two separate, imperfect measurements of the employee's diligence, which itself is not recorded. `won_wfh` records whether the employee won the work-from-home lottery among volunteers. It was determined by chance. `wfh` was chosen by the employees and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the employee's diligence, which was not recorded. `calls_before` is the same outcome as `calls`, measured once earlier; employees learned their `wfh` status before it was measured. `job_satisfaction` comes from the follow-up survey. No employee is less likely to take `wfh` because of `won_wfh`. `rating_q1` and `rating_q2` have no effect on `calls` themselves.

`won_wfh` changes `calls` directly, whether or not the employee takes `wfh`. The effect differs between the kinds of employees that take `wfh` and those that do not, so the effect on the treated does not extend to the rest. The effect differs across employees (it varies with `married`), so the complier effect is not the population effect. `calls_before` was measured after `wfh` was known, and treated employees had already responded. `won_wfh` affects `calls` but not `calls_before`, and it also drives `wfh`: the outcome changed differently for treated and untreated employees.

## Variables

| Column | Meaning |
|---|---|
| `tenure` | months at the firm |
| `married` | married (1 = yes) |
| `commute` | commute, minutes |
| `months_unemp` | months unemployed before baseline |
| `prior_wage` | hourly wage at the last job, $ |
| `experience` | years of work experience |
| `children` | number of children |
| `region_unemp` | regional unemployment rate, % |
| `union` | union member before baseline (1 = yes) |
| `rating_q1` | performance rating, quarter 1 |
| `rating_q2` | performance rating, quarter 2 |
| `won_wfh` | won the work-from-home lottery among volunteers (1 = yes) |
| `wfh` | worked from home (1 = yes) |
| `calls_before` | calls handled per week before |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `calls` | calls handled per week |

## Question

What is the average effect of working from home on calls handled per week across all employees?

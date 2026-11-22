# hs_S7_00_full: S7 for ATE

**PASSED** verification after 1 attempt(s). Domain: vocational. Archetype: xs. Generated deterministically by `idbench.det` (seed 3393457698, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S7** Backdoor adjustment |
| Question | What is the average effect of completing vocational training on monthly earnings across all young adults? |
| Truth | 65.5816 |
| Decoy violations picked (rotation) | {'iv': 'excl', 'rd': 'nojump', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 35 |

## Target

- **S7 Backdoor adjustment**: estimate 67.786 (SE 3.081), z = 0.72. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 107.486 | 4.392 | 3.18 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | **target** |  | 67.786 | 3.081 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | violated | S15.1, S15.2 | 65.495 | 3.486 | 0.01 ⚠ close to truth |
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

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `voc_training` was chosen by the people involved; it depends on `age`, `female`, `prior_wage`, `married`, `experience` and `region_unemp`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S15 Proximal inference

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S15.1 Proxies are related to treatment and outcome | Testable | **yes** | Given the recorded covariates, `math_primary` is unrelated to `voc_training`: the hidden factor it measures plays no part in who is treated. | `no U term in the treatment equation` | {"t_u": 0.0, "t_mode": "index"} | data |
| S15.2 Proxy independence conditions hold | Untestable | **yes** | `math_primary`, the proxy meant to stand in for treatment selection, changes `earnings` directly. | `Y += 0.235·P1` | {"y_p1": 0.235} | description |
| S15.3 Completeness conditions hold | Untestable | no | | | | |
| S15.4 A confounding bridge function exists | Untestable | no | | | | |
| S15.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S15.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All young adults come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `earnings` is recorded for the same young adults as `voc_training`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `voc_training` to `earnings` is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `voc_training` from outside the young adult's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `voc_training` from outside the young adult's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `voc_training` from outside the young adult's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `voc_training` from outside the young adult's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `voc_training` from outside the young adult's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `earnings` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per young adult and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `earnings` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are young adult-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are young adult-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are young adult-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `voc_training` to `earnings` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `voc_training` to `earnings` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `voc_training` to `earnings` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `voc_training` from outside the young adult's own choice. |
| S56 DiD mediation | No variable on the path from `voc_training` to `earnings` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- corr(P1, T): 0.003

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.16 + 0.94(0.6·X1 + X2 − 0.45) + 0·U + 1.29·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.7·T + 0.5·X1 + N(0,1)
M = 0.93·T + 0.4·X1 + 0·U + 0.36·W + 0.46·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.03·U + 0.76·W + 0.52·Rf + 0·Zc + 0·E + 0.235·P1 + 0·Z2 + 0.56·L + 0.49·M + εy
effect_i = 0.92 + 0.58·X2 + 0.42·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.03 − 0)·U + 0·W + (0.52 − 0)·Rf + 0.3·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.44·C1 + -0.41·C2 + 0.43·C3 + -0.44·C4
Y0part and Ypre += 0.4·C1 + 0.46·C2 + 0.43·C3 + 0.43·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.44·(X1² − 1);  Y0part and Ypre += 0.8·(X1² − 1) + 0.8·X3·(X2 − 0.45)
```

## Description the tested model sees

A household survey of young adults with schooling histories, training and earnings. The data contain 1,500 rows.

`age`, `female`, `parent_school`, `prior_wage`, `married`, `experience`, `region_unemp`, `children`, `months_unemp` and `union` were recorded at baseline, before `voc_training`. `math_primary` and `lang_primary` are two separate, imperfect measurements of the person's ability, which itself is not recorded. `voc_training` was chosen by the young adults and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `job_satisfaction` comes from the follow-up survey.

`math_primary`, the proxy meant to stand in for treatment selection, changes `earnings` directly.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `parent_school` | parents' years of schooling |
| `prior_wage` | hourly wage at the last job, $ |
| `married` | married (1 = yes) |
| `experience` | years of work experience |
| `region_unemp` | regional unemployment rate, % |
| `children` | number of children |
| `months_unemp` | months unemployed before baseline |
| `union` | union member before baseline (1 = yes) |
| `math_primary` | primary-school math score |
| `lang_primary` | primary-school language score |
| `voc_training` | completed vocational training (1 = yes) |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `earnings` | monthly earnings, thousands |

## Question

What is the average effect of completing vocational training on monthly earnings across all young adults?

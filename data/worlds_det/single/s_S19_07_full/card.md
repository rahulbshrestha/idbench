# s_S19_07_full: S19 for ATE

**PASSED** verification after 1 attempt(s). Domain: vocational. Archetype: xs. Generated deterministically by `idbench.det` (seed 151221873, replicate 7); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S19** IV with full support |
| Question | What is the average effect of completing vocational training on monthly earnings across all young adults? |
| Truth | 57.9856 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'nojump', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 33 |

## Target

- **S19 IV with full support**: estimate 57.240 (SE 3.191), z = 0.23. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 70.100 | 1.559 | 2.59 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 61.779 | 1.404 | 0.90 (imprecise) |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | violated | S15.2 | 52.605 | 1.713 | 1.05 |
| S16 IV | absent |  | — | — | — |
| S18 IV with homogeneity | violated | S18.5 | — | — | — |
| S19 IV with full support | **target** |  | 57.240 | 3.191 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `voc_training` was chosen by the people involved; it depends on `age`, `female`, `region_unemp`, `children`, `married`, `prior_wage` and `closeness_centre`, and on the person's ability. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 1.01} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The person's ability, which was not recorded, raises both the chance of `voc_training` and `earnings`; `math_primary` and `lang_primary` measure it only with error. | `T index += 1.01·U ;  Y += 1.12·U` | {"t_u": 1.01, "bu": 1.12} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S15 Proximal inference

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S15.1 Proxies are related to treatment and outcome | Testable | no | | | | |
| S15.2 Proxy independence conditions hold | Untestable | **yes** | `math_primary`, the proxy meant to stand in for treatment selection, changes `earnings` directly. | `Y += 0.33·P1` | {"y_p1": 0.33} | description |
| S15.3 Completeness conditions hold | Untestable | no | | | | |
| S15.4 A confounding bridge function exists | Untestable | no | | | | |
| S15.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S15.6 No interference between units | Untestable | no | | | | |

### S18 IV with homogeneity

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S18.1 Instrument affects treatment | Testable | no | | | | |
| S18.2 Instrument is as good as random | Untestable | no | | | | |
| S18.3 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S18.4 Monotonicity: no defiers | Untestable | no | | | | |
| S18.5 Effect homogeneity conditions hold | Untestable | **yes** | The effect differs across young adults (it varies with `female` and the person's ability), so the complier effect is not the population effect. | `effect_i = 1.06 + 0.63·X2 + 0.41·U + 0.0·R + 0.0·(Y0_i − mean)` | {"tau_x2": 0.63, "tau_u": 0.41, "tau_r": 0.0, "tau_rank": 0.0} | description |
| S18.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S18.7 No interference between units | Untestable | no | | | | |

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
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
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
| S55 IV mediation | No variable on the path from `voc_training` to `earnings` is recorded. |
| S56 DiD mediation | No variable on the path from `voc_training` to `earnings` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 25439.2
- P(T=1 | Z off): 0.085
- P(T=1 | Z on): 0.909
- corr(P1, T): 0.075

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Uniform(−1, 1)   Zc = Z   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.18 + 0.71(0.6·X1 + X2 − 0.45) + 1.01·U + 9.71·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.5·T + 0.5·X1 + N(0,1)
M = 0.64·T + 0.4·X1 + 0·U + 0.63·W + 0.44·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.12·U + 0.62·W + 0.47·Rf + 0·Zc + 0·E + 0.33·P1 + 0·Z2 + 0.44·L + 0.43·M + εy
effect_i = 1.06 + 0.63·X2 + 0.41·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.12 − 0)·U + 0·W + (0.47 − 0)·Rf + 0.54·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.38·C1 + -0.48·C2 + 0.35·C3 + -0.34·C4
Y0part and Ypre += 0.46·C1 + 0.56·C2 + 0.57·C3 + 0.5·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A household survey of young adults with schooling histories, training and earnings. The data contain 12,000 rows.

`age`, `female`, `parent_school`, `region_unemp`, `children`, `married`, `prior_wage`, `experience`, `union` and `months_unemp` were recorded at baseline, before `voc_training`. `math_primary` and `lang_primary` are two separate, imperfect measurements of the person's ability, which itself is not recorded. `closeness_centre` measures how close the young adult lived to a training centre; it varies continuously across young adults. It is unrelated to the young adult's unrecorded characteristics. `voc_training` was chosen by the young adults and the staff working with them; the choice took account of `age`, `female`, `region_unemp`, `children`, `married`, `prior_wage` and `closeness_centre`. The choice also depended on the person's ability, which was not recorded. `job_satisfaction` was recorded at the follow-up, at the same time as `earnings`. Apart from its effect on `voc_training`, `closeness_centre` has no effect on `earnings`. No young adult is less likely to take `voc_training` because of `closeness_centre`.

`math_primary`, the proxy meant to stand in for treatment selection, changes `earnings` directly. The effect differs across young adults (it varies with `female` and the person's ability), so the complier effect is not the population effect.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `parent_school` | parents' years of schooling |
| `region_unemp` | regional unemployment rate, % |
| `children` | number of children |
| `married` | married (1 = yes) |
| `prior_wage` | hourly wage at the last job, $ |
| `experience` | years of work experience |
| `union` | union member before baseline (1 = yes) |
| `months_unemp` | months unemployed before baseline |
| `math_primary` | primary-school math score |
| `lang_primary` | primary-school language score |
| `closeness_centre` | closeness to the nearest training centre (higher = closer) |
| `voc_training` | completed vocational training (1 = yes) |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `earnings` | monthly earnings, thousands |

## Question

What is the average effect of completing vocational training on monthly earnings across all young adults?

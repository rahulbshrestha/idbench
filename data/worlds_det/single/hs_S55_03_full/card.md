# hs_S55_03_full: S55 for CDE

**PASSED** verification after 1 attempt(s). Domain: savings_poor. Archetype: xs. Generated deterministically by `idbench.det` (seed 3584574315, replicate 3); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CDE**: Controlled Direct Effect (CDE) |
| Target strategies | **S55** IV mediation |
| Question | If health savings were held at 41.1 for everyone, what would be the average effect of using a savings box on preventive health spending? |
| Truth | 4.6160 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'manip', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 33 |

## Target

- **S55 IV mediation**: estimate 3.225 (SE 1.584), z = 0.88. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 13.648 | 0.603 | 4.99 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 8.315 | 0.440 | 2.80 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 2.682 | 0.237 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 6.944 | 2.458 | — |
| S18 IV with homogeneity | absent |  | 6.944 | 2.458 | — |
| S19 IV with full support | absent |  | 6.944 | 2.458 | — |
| S20 IV with no always-takers | absent |  | 6.944 | 2.458 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 11.305 | 3.077 | — |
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
| S49 Randomized treatment and mediator | violated | S49.2 | 8.259 | 0.525 | 2.31 |
| S50 No unmeasured treatment or mediator confounding | violated | S50.2, S50.3 | 6.125 | 0.382 | 1.32 |
| S51 Imai et al. sequential ignorability | absent |  | 4.600 | 0.382 | — |
| S55 IV mediation | **target** |  | 3.225 | 1.584 | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `used_box` was chosen by the people involved; it depends on `age`, `female`, `livestock`, `head_school`, `hh_members` and `offered_box`, and on the person's self-control. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.465} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The person's self-control, which was not recorded, raises both the chance of `used_box` and `health_spend`; {P1} and {P2} measure it only with error. | `T index += 0.465·U ;  Y += 1.1·U` | {"t_u": 0.465, "bu": 1.1} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S49 Randomized treatment and mediator

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S49.1 Each treatment and mediator combination occurs | Testable | no | | | | |
| S49.2 Treatment and mediator were randomly assigned | By design | **yes** | `savings` was not assigned at random; it follows from `used_box`, `age`, `earmarked` and unrecorded factors. Treatment was not randomized: `used_box` was chosen by the people involved; it depends on `age`, `female`, `livestock`, `head_school`, `hh_members` and `offered_box`, and on the person's self-control. | `M = m_t·T + 0.4·X1 + m_w·W + l_m·L + noise` | {"m_mode": "natural", "t_mode": "index"} | description |
| S49.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S49.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S49.5 No interference between units | Untestable | no | | | | |

### S50 No unmeasured treatment or mediator confounding

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S50.1 Positivity for treatment and mediator | Testable | no | | | | |
| S50.2 Treatment is unconfounded given X | Untestable | **yes** | The person's self-control, which was not recorded, raises both the chance of `used_box` and `health_spend`; {P1} and {P2} measure it only with error. | `T index += 0.465·U ;  Y += 1.1·U` | {"t_u": 0.465, "bu": 1.1} | description |
| S50.3 Mediator is unconfounded given treatment and X | Untestable | **yes** | The person's present bias, which was not recorded, moves both `savings` and `health_spend`. | `M += 0.33·W ;  Y += 0.59·W` | {"m_w": 0.33, "y_w": 0.59} | description |
| S50.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S50.5 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All people come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `health_spend` is recorded for the same people as `used_box`; there is no experimental sample with only short-term outcomes. |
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
| S34 DiD | `health_spend` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per person and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `health_spend` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are person-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are person-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are person-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S56 DiD mediation | `health_spend` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 102.2
- P(T=1 | Z off): 0.344
- P(T=1 | Z on): 0.596
- effect of T on M (difference in means): 1.223
- first_stage_F (Z2 on M): 117.3

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.17 + 0.91(0.6·X1 + X2 − 0.45) + 0.465·U + 1.28·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.6·T + 0.5·X1 + N(0,1)
M = 0.7·T + 0.4·X1 + 0·U + 0.33·W + 0.46·L + 0.9·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.1·U + 0.59·W + 0.4·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.59·L + 0.46·M + εy
effect_i = 0.8 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.1 − 0)·U + 0·W + (0.4 − 0)·Rf + 0.27·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.39·C1 + -0.48·C2 + 0.37·C3
Y0part and Ypre += 0.46·C1 + 0.57·C2 + 0.43·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.42·(X1² − 1);  Y0part and Ypre += 0.78·(X1² − 1) + 0.78·X3·(X2 − 0.45)
```

## Description the tested model sees

A rural savings experiment that offered simple boxes and locked boxes for health savings. The data contain 1,500 rows.

`age`, `female`, `income`, `livestock`, `head_school`, `hh_members`, `dist_market`, `land_acres` and `mobile_phone` were recorded at baseline, before `used_box`. `offered_box` records whether the person was offered a savings box. It was determined by chance. `lockbox` records whether the person received a separate reminder aimed at `savings`, assigned by a separate lottery. `used_box` was chosen by the people and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the person's self-control, which was not recorded. `savings` also depended on the person's present bias, which was not recorded and which also shapes `health_spend`. `earmarked` and `savings` were measured after `used_box` began and before `health_spend`. `savings_followup` comes from the follow-up survey. Apart from its effect on `used_box`, `offered_box` has no effect on `health_spend`. No person is less likely to take `used_box` because of `offered_box`. `used_box` has the same effect on `health_spend` for every person. Apart from its effect on `savings`, `lockbox` has no effect on `health_spend`.

`savings` was not assigned at random; it follows from `used_box`, `age`, `earmarked` and unrecorded factors. Treatment was not randomized: `used_box` was chosen by the people involved; it depends on `age`, `female`, `livestock`, `head_school`, `hh_members` and `offered_box`, and on the person's self-control.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income` | weekly income, $ |
| `livestock` | livestock units |
| `head_school` | years of schooling of the household head |
| `hh_members` | household members |
| `dist_market` | km to the nearest market |
| `land_acres` | land owned, acres |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `offered_box` | offered a savings box (1 = yes) |
| `lockbox` | offered a locked box (1 = yes) |
| `used_box` | used the box (1 = yes) |
| `earmarked` | savings earmarked for health, % |
| `savings` | health savings, $ |
| `savings_followup` | savings at follow-up, $10s |
| `health_spend` | preventive health spending, $ |

## Question

If health savings were held at 41.1 for everyone, what would be the average effect of using a savings box on preventive health spending?

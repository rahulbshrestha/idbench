# s_S39_08_full: S39 for ATE

**PASSED** verification after 1 attempt(s). Domain: incarceration_vote. Archetype: xs. Generated deterministically by `idbench.det` (seed 3816568960, replicate 8); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S39** DiD with strong assumptions |
| Question | What is the average effect of being sentenced to prison on turnout score across all defendants? |
| Truth | 21.0066 |
| Decoy violations picked (rotation) | {'iv': 'conf', 'rd': 'other', 'did': 'protected'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 33 |

## Target

- **S39 DiD with strong assumptions**: estimate 21.210 (SE 0.690), z = 0.29. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 38.594 | 0.801 | 7.32 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 28.415 | 0.716 | 3.45 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 43.206 | 1.726 | — |
| S18 IV with homogeneity | violated | S18.2 | 43.206 | 1.726 | 4.29 |
| S19 IV with full support | violated | S19.3, S19.2 | 43.206 | 1.726 | 4.29 |
| S20 IV with no always-takers | absent |  | 43.206 | 1.726 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 41.490 | 2.649 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 21.210 | 0.690 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | **target** |  | 21.210 | 0.690 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `incarcerated` was chosen by the people involved; it depends on `age`, `black`, `school_years`, `gang_area` and `harsh_judge`, and on the defendant's civic engagement. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 1.04} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The defendant's civic engagement, which was not recorded, raises both the chance of `incarcerated` and `voted`; {P1} and {P2} measure it only with error. | `T index += 1.04·U ;  Y += 0.87·U` | {"t_u": 1.04, "bu": 0.87} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S18 IV with homogeneity

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S18.1 Instrument affects treatment | Testable | no | | | | |
| S18.2 Instrument is as good as random | Untestable | **yes** | `harsh_judge` was not handed out at random: defendants where the defendant's civic engagement, which was not recorded, is higher were more likely to get it, and the defendant's civic engagement also raises `voted`. | `P(Z=1) = σ(1.09·U)` | {"z_u": 1.09, "bu": 0.87} | description |
| S18.3 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S18.4 Monotonicity: no defiers | Untestable | no | | | | |
| S18.5 Effect homogeneity conditions hold | Untestable | no | | | | |
| S18.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S18.7 No interference between units | Untestable | no | | | | |

### S19 IV with full support

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S19.1 Instrument affects treatment | Testable | no | | | | |
| S19.2 Treatment probability reaches 0 and 1 across instrument values | Testable | **yes** | At every value of `harsh_judge` some defendants take `incarcerated` and some do not; the treatment probability never reaches 0 or 1. | `0 < P(T=1 | Z=z) < 1 for all z` | {"z_kind": "binary", "t_z": 1.41} | data |
| S19.3 Instrument is as good as random | Untestable | **yes** | `harsh_judge` was not handed out at random: defendants where the defendant's civic engagement, which was not recorded, is higher were more likely to get it, and the defendant's civic engagement also raises `voted`. | `P(Z=1) = σ(1.09·U)` | {"z_u": 1.09, "bu": 0.87} | description |
| S19.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S19.5 Monotonicity: no defiers | Untestable | no | | | | |
| S19.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S19.7 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All defendants come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `voted` is recorded for the same defendants as `incarcerated`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `incarcerated` to `voted` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per defendant and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S41 Synthetic control | The data are defendant-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are defendant-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are defendant-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `incarcerated` to `voted` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `incarcerated` to `voted` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `incarcerated` to `voted` is recorded. |
| S55 IV mediation | No variable on the path from `incarcerated` to `voted` is recorded. |
| S56 DiD mediation | No variable on the path from `incarcerated` to `voted` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 1397.3
- P(T=1 | Z off): 0.231
- P(T=1 | Z on): 0.664
- baseline outcome gap, treated minus untreated: 1.26

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(1.09·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.17 + 0.71(0.6·X1 + X2 − 0.45) + 1.04·U + 1.41·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.49·T + 0.5·X1 + N(0,1)
M = 0.91·T + 0.4·X1 + 0·U + 0.75·W + 0.51·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.87·U + 0.67·W + 0.59·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.42·L + 0.53·M + εy
effect_i = 0.93 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.87 − 0)·U + 0·W + (0.59 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.34·C1 + -0.39·C2
Y0part and Ypre += 0.48·C1 + 0.44·C2
irrelevant covariates N1 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Felony court records linked to voter files, with cases assigned to judges of differing harshness. The data contain 6,000 rows.

`age`, `black`, `prior`, `school_years`, `gang_area` and `age_first_arrest` were recorded at baseline, before `incarcerated`. `harsh_judge` records whether the defendant's case was assigned to one of the harsher judges. `incarcerated` was chosen by the defendants and the staff working with them; the choice took account of `age`, `black`, `school_years`, `gang_area` and `harsh_judge`. The choice also depended on the defendant's civic engagement, which was not recorded. `registered_prev` is the same outcome as `voted`, measured once earlier; it was measured before `incarcerated` began. `police_contacts` was recorded at the follow-up, at the same time as `voted`. Apart from its effect on `incarcerated`, `harsh_judge` has no effect on `voted`. No defendant is less likely to take `incarcerated` because of `harsh_judge`. `incarcerated` has the same effect on `voted` for every defendant. Without `incarcerated`, the change from `registered_prev` to `voted` would on average have been the same for defendants that took `incarcerated` as for comparable defendants that did not.

`harsh_judge` was not handed out at random: defendants where the defendant's civic engagement, which was not recorded, is higher were more likely to get it, and the defendant's civic engagement also raises `voted`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `prior` | prior convictions |
| `school_years` | years of schooling |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `age_first_arrest` | age at first arrest |
| `harsh_judge` | assigned to a harsh judge (1 = yes) |
| `incarcerated` | sentenced to prison (1 = yes) |
| `registered_prev` | registration score before the case |
| `police_contacts` | police contacts after baseline |
| `voted` | turnout score |

## Question

What is the average effect of being sentenced to prison on turnout score across all defendants?

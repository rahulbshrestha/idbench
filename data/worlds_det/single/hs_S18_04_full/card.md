# hs_S18_04_full: S18 for ATE

**PASSED** verification after 1 attempt(s). Domain: bodycam. Archetype: xs. Generated deterministically by `idbench.det` (seed 1277602005, replicate 4); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S18** IV with homogeneity |
| Question | What is the average effect of wearing a body camera on complaints per year across all officers? |
| Truth | 2.6690 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'nojump', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 33 |

## Target

- **S18 IV with homogeneity**: estimate 1.661 (SE 0.994), z = 1.01. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 4.807 | 0.239 | 2.98 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 3.069 | 0.190 | 0.70 (imprecise) |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 1.661 | 0.994 | — |
| S18 IV with homogeneity | **target** |  | 1.661 | 0.994 | — |
| S19 IV with full support | violated | S19.2 | 1.661 | 0.994 | 0.34 (imprecise) |
| S20 IV with no always-takers | absent |  | 1.661 | 0.994 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 1.208 | 1.665 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 2.667 | 0.188 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | violated | S39.2 | 2.667 | 0.188 | 0.00 ⚠ close to truth |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `camera` was chosen by the people involved; it depends on `tenure`, `female`, `neighbourhood_crime`, `prior_arrests`, `gang_area` and `assigned`, and on the officer's temperament. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.42} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The officer's temperament, which was not recorded, raises both the chance of `camera` and `complaints`; {P1} and {P2} measure it only with error. | `T index += 0.42·U ;  Y += 0.94·U` | {"t_u": 0.42, "bu": 0.94} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S19 IV with full support

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S19.1 Instrument affects treatment | Testable | no | | | | |
| S19.2 Treatment probability reaches 0 and 1 across instrument values | Testable | **yes** | At every value of `assigned` some officers take `camera` and some do not; the treatment probability never reaches 0 or 1. | `0 < P(T=1 | Z=z) < 1 for all z` | {"z_kind": "binary", "t_z": 1.39} | data |
| S19.3 Instrument is as good as random | Untestable | no | | | | |
| S19.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S19.5 Monotonicity: no defiers | Untestable | no | | | | |
| S19.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S19.7 No interference between units | Untestable | no | | | | |

### S39 DiD with strong assumptions

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S39.1 Observed group composition is stable over time | Testable | no | | | | |
| S39.2 Parallel trends without treatment | Untestable | **yes** | The officer's temperament, which was not recorded, matters more for `complaints` than it did for `complaints_prev`, and officers where the officer's temperament is higher take `camera` more often: treated officers were on a steeper path anyway. | `Ypre uses (0.94 − 0.33)·U ;  Y uses 0.94·U` | {"utrend": 0.33, "t_u": 0.42} | description |
| S39.3 No anticipation | Untestable | no | | | | |
| S39.4 An assumption extends effects from the treated to the untreated | Untestable | no | | | | |
| S39.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S39.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All officers come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `complaints` is recorded for the same officers as `camera`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `camera` to `complaints` is recorded. |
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
| S35 Staggered DiD | There are two outcome measurements per officer and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S41 Synthetic control | The data are officer-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are officer-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are officer-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `camera` to `complaints` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `camera` to `complaints` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `camera` to `complaints` is recorded. |
| S55 IV mediation | No variable on the path from `camera` to `complaints` is recorded. |
| S56 DiD mediation | No variable on the path from `camera` to `complaints` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 101.7
- P(T=1 | Z off): 0.353
- P(T=1 | Z on): 0.605
- baseline outcome gap, treated minus untreated: 1.175

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.21 + 0.92(0.6·X1 + X2 − 0.45) + 0.42·U + 1.39·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.57·T + 0.5·X1 + N(0,1)
M = 0.87·T + 0.4·X1 + 0·U + 0.295·W + 0.55·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.94·U + 0.82·W + 0.54·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.57·L + 0.46·M + εy
effect_i = 0.91 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.94 − 0.33)·U + 0·W + (0.54 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.4·C1 + -0.45·C2 + 0.37·C3
Y0part and Ypre += 0.53·C1 + 0.57·C2 + 0.57·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.55·(X1² − 1);  Y0part and Ypre += 0.82·(X1² − 1) + 0.82·X3·(X2 − 0.45)
```

## Description the tested model sees

A police department that phased in body-worn cameras by shift. The data contain 1,500 rows.

`tenure`, `female`, `prior_complaints`, `neighbourhood_crime`, `prior_arrests`, `gang_area`, `employed_before`, `school_years` and `household_income` were recorded at baseline, before `camera`. `assigned` records whether the officer was assigned to camera shifts. It was determined by chance. `camera` was chosen by the officers and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the officer's temperament, which was not recorded. `complaints_prev` is the same outcome as `complaints`, measured once earlier; it was measured before `camera` began. `police_contacts` comes from the follow-up survey. Apart from its effect on `camera`, `assigned` has no effect on `complaints`. No officer is less likely to take `camera` because of `assigned`. `camera` has the same effect on `complaints` for every officer.

The officer's temperament, which was not recorded, matters more for `complaints` than it did for `complaints_prev`, and officers where the officer's temperament is higher take `camera` more often: treated officers were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `tenure` | years of service |
| `female` | female (1 = yes) |
| `prior_complaints` | complaints in prior years |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `prior_arrests` | prior arrests |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `employed_before` | employed in the year before (1 = yes) |
| `school_years` | years of schooling |
| `household_income` | household income, $1000s |
| `assigned` | assigned to camera shifts (1 = yes) |
| `camera` | wore a body camera (1 = yes) |
| `complaints_prev` | complaints the year before |
| `police_contacts` | police contacts after baseline |
| `complaints` | complaints per year |

## Question

What is the average effect of wearing a body camera on complaints per year across all officers?

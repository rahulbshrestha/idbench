# hn_NIE_01_full:  for NIE

**PASSED** verification after 1 attempt(s). Domain: jobsII. Archetype: xs. Generated deterministically by `idbench.det` (seed 877509290, replicate 1); no language model was used.

| Field | Value |
|---|---|
| Estimand | **NIE**: Natural Indirect Effect (NIE) |
| Target strategies |  |
| Question | What is the average effect on depression score at 6 months of changing job-search self-efficacy from its value without the treatment (attending the job-search workshop) to its value with it, for job seekers who receive the treatment? |
| Truth | 0.3336 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'manip', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 5 / 33 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 2.290 | 0.095 | 6.90 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 1.593 | 0.077 | 5.48 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 0.618 | 0.046 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | -2.620 | 23.539 | — |
| S18 IV with homogeneity | absent |  | -2.620 | 23.539 | — |
| S19 IV with full support | absent |  | -2.620 | 23.539 | — |
| S20 IV with no always-takers | absent |  | -2.620 | 23.539 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | -0.052 | 1.156 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 1.546 | 0.074 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 1.546 | 0.074 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 1.369 | 0.083 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 1.017 | 0.069 | — |
| S51 Imai et al. sequential ignorability | violated | S51.2, S51.3, S51.5 | 0.397 | 0.045 | 0.47 (imprecise) |
| S55 IV mediation | violated | S55.1, S55.2 | -1.189 | 36.527 | 0.01 (imprecise) |
| S56 DiD mediation | violated | S56.2, S56.4 | 0.606 | 0.044 | 2.06 |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `attended` was chosen by the people involved; it depends on `age`, `female`, `children` and `experience`, and on the seeker's resilience. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.49} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The seeker's resilience, which was not recorded, raises both the chance of `attended` and `depress`; {P1} and {P2} measure it only with error. | `T index += 0.49·U ;  Y += 0.94·U` | {"t_u": 0.49, "bu": 0.94} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S51 Imai et al. sequential ignorability

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S51.1 Positivity for treatment and mediator | Testable | no | | | | |
| S51.2 Treatment is unconfounded given X | Untestable | **yes** | The seeker's resilience, which was not recorded, raises both the chance of `attended` and `depress`; {P1} and {P2} measure it only with error. | `T index += 0.49·U ;  Y += 0.94·U` | {"t_u": 0.49, "bu": 0.94} | description |
| S51.3 Mediator is unconfounded given treatment and X | Untestable | **yes** | The seeker's social support, which was not recorded, moves both `self_efficacy` and `depress`. | `M += 0.385·W ;  Y += 0.67·W` | {"m_w": 0.385, "y_w": 0.67} | description |
| S51.4 Cross-world independence: Y(t, m) ⫫ M(t′) | X | Untestable | no | | | | |
| S51.5 No mediator-outcome confounder is affected by treatment | Untestable | **yes** | `employer_contacts` is changed by `attended` and then affects both `self_efficacy` and `depress`: a mediator-outcome confounder that treatment itself moves. | `L = 0.6·T + … ;  M += 0.42·L ;  Y += 0.47·L` | {"l_t": 0.6, "l_m": 0.42, "l_y": 0.47} | description |
| S51.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S51.7 No interference between units | Untestable | no | | | | |

### S55 IV mediation

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S55.1 Instrument affects treatment | Testable | **yes** | `invited` does not change who gets `attended`: `attended` was chosen by the people involved; it depends on `age`, `female`, `children` and `experience`, and on the seeker's resilience. | `no Z term in the treatment equation` | {"t_mode": "index", "t_z": 0.0} | data |
| S55.2 A second instrument affects the mediator | Testable | **yes** | `coach_call` does not move `self_efficacy`. | `no Z2 term in the mediator equation` | {"m_z2": 0.0} | data |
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
| S56.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `attended` was chosen by the people involved; it depends on `age`, `female`, `children` and `experience`, and on the seeker's resilience. | `` | {"t_mode": "index"} | description |
| S56.3 Treatment moves the mediator in the same direction for everyone | Untestable | no | | | | |
| S56.4 Without treatment, outcome trends would be parallel across groups defined by how the mediator responds | Untestable | **yes** | The seeker's social support, which was not recorded, drives how `self_efficacy` responds and matters for `depress` but not equally for `depress_base`: outcome trends differ across mediator groups. | `Y += 0.67·W ;  Ypre += 0.0·W` | {"y_w": 0.67, "y_w_pre": 0.0} | description |
| S56.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S56.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All job seekers come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `depress` is recorded for the same job seekers as `attended`; there is no experimental sample with only short-term outcomes. |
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
| S35 Staggered DiD | There are two outcome measurements per job seeker and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are job seeker-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are job seeker-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are job seeker-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 2.7
- P(T=1 | Z off): 0.418
- P(T=1 | Z on): 0.46
- effect of T on M (difference in means): 1.348
- baseline outcome gap, treated minus untreated: 1.161
- first_stage_F (Z2 on M): 2.0

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.21 + 0.77(0.6·X1 + X2 − 0.45) + 0.49·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.6·T + 0.5·X1 + N(0,1)
M = 0.86·T + 0.4·X1 + 0·U + 0.385·W + 0.42·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.94·U + 0.67·W + 0.53·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.47·L + 0.5·M + εy
effect_i = 1.01 + 0.53·X2 + 0.59·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.94 − 0.305)·U + 0·W + (0.53 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.41·C1 + -0.45·C2
Y0part and Ypre += 0.52·C1 + 0.41·C2
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.57·(X1² − 1);  Y0part and Ypre += 0.8·(X1² − 1) + 0.8·X3·(X2 − 0.45)
```

## Description the tested model sees

A job-search workshop for recently unemployed adults, with follow-up surveys on mental health. The data contain 1,500 rows.

`age`, `female`, `hardship`, `children`, `experience`, `months_unemp` and `union` were recorded at baseline, before `attended`. `invited` records whether the job seeker was invited to the workshop. It was determined by chance. `coach_call` records whether the job seeker received a separate reminder aimed at `self_efficacy`, assigned by a separate lottery. `attended` was chosen by the job seekers and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the seeker's resilience, which was not recorded. `self_efficacy` also depended on the seeker's social support, which was not recorded and which also shapes `depress`. `depress_base` is the same outcome as `depress`, measured once earlier; it was measured before `attended` began. `employer_contacts` and `self_efficacy` were measured after `attended` began and before `depress`. `job_satisfaction` comes from the follow-up survey. Apart from its effect on `attended`, `invited` has no effect on `depress`. No job seeker is less likely to take `attended` because of `invited`. Apart from its effect on `self_efficacy`, `coach_call` has no effect on `depress`.

The seeker's social support, which was not recorded, drives how `self_efficacy` responds and matters for `depress` but not equally for `depress_base`: outcome trends differ across mediator groups. `employer_contacts` is changed by `attended` and then affects both `self_efficacy` and `depress`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `hardship` | economic hardship score |
| `children` | number of children |
| `experience` | years of work experience |
| `months_unemp` | months unemployed before baseline |
| `union` | union member before baseline (1 = yes) |
| `invited` | invited to the workshop (1 = yes) |
| `coach_call` | received a follow-up coaching call (1 = yes) |
| `attended` | attended the workshop (1 = yes) |
| `employer_contacts` | employer contacts in the next month |
| `self_efficacy` | job-search self-efficacy |
| `depress_base` | depression score at baseline |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `depress` | depression score at 6 months |

## Question

What is the average effect on depression score at 6 months of changing job-search self-efficacy from its value without the treatment (attending the job-search workshop) to its value with it, for job seekers who receive the treatment?

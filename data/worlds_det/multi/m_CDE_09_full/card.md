# m_CDE_09_full: S50 + S55 for CDE

**PASSED** verification after 1 attempt(s). Domain: jobsII. Archetype: xs. Generated deterministically by `idbench.det` (seed 2491877999, replicate 9); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CDE**: Controlled Direct Effect (CDE) |
| Target strategies | **S50** No unmeasured treatment or mediator confounding, **S55** IV mediation |
| Question | If job-search self-efficacy were held at 4.10 for everyone, what would be the average effect of attending the job-search workshop on depression score at 6 months? |
| Truth | 0.7085 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'other', 'did': 'ant'} |
| Also hold (logically implied) | S7 |
| Violated / absent | 2 / 33 |

## Target

- **S50 No unmeasured treatment or mediator confounding**: estimate 0.772 (SE 0.035), z = 1.80. Every assumption holds.
- **S55 IV mediation**: estimate 0.667 (SE 0.127), z = 0.33. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 1.679 | 0.040 | 8.01 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 1.100 | 0.034 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 0.478 | 0.020 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 0.974 | 0.182 | — |
| S18 IV with homogeneity | absent |  | 0.974 | 0.182 | — |
| S19 IV with full support | absent |  | 0.974 | 0.182 | — |
| S20 IV with no always-takers | absent |  | 0.974 | 0.182 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 0.956 | 0.227 | — |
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
| S49 Randomized treatment and mediator | violated | S49.2 | 0.789 | 0.040 | 0.68 (imprecise) |
| S50 No unmeasured treatment or mediator confounding | **target** |  | 0.772 | 0.035 | — |
| S51 Imai et al. sequential ignorability | absent |  | 0.601 | 0.037 | — |
| S55 IV mediation | **target** |  | 0.667 | 0.127 | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S7**: Treatment is unconfounded given the covariates; this identifies the total effect only.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `attended` was chosen by the people involved; it depends on `age`, `female`, `children`, `married`, `months_unemp` and `invited`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S49 Randomized treatment and mediator

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S49.1 Each treatment and mediator combination occurs | Testable | no | | | | |
| S49.2 Treatment and mediator were randomly assigned | By design | **yes** | `self_efficacy` was not assigned at random; it follows from `attended`, `age`, `employer_contacts` and unrecorded factors. Treatment was not randomized: `attended` was chosen by the people involved; it depends on `age`, `female`, `children`, `married`, `months_unemp` and `invited`. | `M = m_t·T + 0.4·X1 + m_w·W + l_m·L + noise` | {"m_mode": "natural", "t_mode": "index"} | description |
| S49.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S49.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S49.5 No interference between units | Untestable | no | | | | |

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
| S34 DiD | `depress` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per job seeker and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `depress` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are job seeker-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are job seeker-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are job seeker-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S56 DiD mediation | `depress` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 396.6
- P(T=1 | Z off): 0.308
- P(T=1 | Z on): 0.555
- effect of T on M (difference in means): 1.437
- first_stage_F (Z2 on M): 447.9

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.18 + 0.75(0.6·X1 + X2 − 0.45) + 0·U + 1.29·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.52·T + 0.5·X1 + N(0,1)
M = 0.93·T + 0.4·X1 + 0·U + 0·W + 0.53·L + 0.82·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.09·U + 0.72·W + 0.59·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.54·L + 0.47·M + εy
effect_i = 0.9 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.09 − 0)·U + 0·W + (0.59 − 0)·Rf + 0.53·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.44·C1 + -0.33·C2 + 0.46·C3
Y0part and Ypre += 0.49·C1 + 0.45·C2 + 0.52·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A job-search workshop for recently unemployed adults, with follow-up surveys on mental health. The data contain 6,000 rows.

`age`, `female`, `hardship`, `children`, `married`, `months_unemp`, `experience`, `prior_wage` and `union` were recorded at baseline, before `attended`. `invited` records whether the job seeker was invited to the workshop. It was determined by chance. `coach_call` records whether the job seeker received a separate reminder aimed at `self_efficacy`, assigned by a separate lottery. `attended` was chosen by the job seekers and the staff working with them; the choice took account of `age`, `female`, `children`, `married`, `months_unemp` and `invited`. Nothing else entered the choice. `employer_contacts` and `self_efficacy` were measured after `attended` began and before `depress`. `job_satisfaction` was recorded at the follow-up, at the same time as `depress`. Apart from its effect on `attended`, `invited` has no effect on `depress`. No job seeker is less likely to take `attended` because of `invited`. `attended` has the same effect on `depress` for every job seeker. Nothing unrecorded affects both `self_efficacy` and `depress`. Apart from its effect on `self_efficacy`, `coach_call` has no effect on `depress`.

`self_efficacy` was not assigned at random; it follows from `attended`, `age`, `employer_contacts` and unrecorded factors. Treatment was not randomized: `attended` was chosen by the people involved; it depends on `age`, `female`, `children`, `married`, `months_unemp` and `invited`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `hardship` | economic hardship score |
| `children` | number of children |
| `married` | married (1 = yes) |
| `months_unemp` | months unemployed before baseline |
| `experience` | years of work experience |
| `prior_wage` | hourly wage at the last job, $ |
| `union` | union member before baseline (1 = yes) |
| `invited` | invited to the workshop (1 = yes) |
| `coach_call` | received a follow-up coaching call (1 = yes) |
| `attended` | attended the workshop (1 = yes) |
| `employer_contacts` | employer contacts in the next month |
| `self_efficacy` | job-search self-efficacy |
| `job_satisfaction` | job satisfaction at follow-up, 1–5 |
| `depress` | depression score at 6 months |

## Question

If job-search self-efficacy were held at 4.10 for everyone, what would be the average effect of attending the job-search workshop on depression score at 6 months?

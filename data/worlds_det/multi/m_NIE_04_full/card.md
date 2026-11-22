# m_NIE_04_full: S51 + S55 for NIE

**PASSED** verification after 1 attempt(s). Domain: jobsII. Archetype: xs. Generated deterministically by `idbench.det` (seed 2922947005, replicate 4); no language model was used.

| Field | Value |
|---|---|
| Estimand | **NIE**: Natural Indirect Effect (NIE) |
| Target strategies | **S51** Imai et al. sequential ignorability, **S55** IV mediation |
| Question | What is the average effect on depression score at 6 months of changing job-search self-efficacy from its value without the treatment (attending the job-search workshop) to its value with it, for job seekers who receive the treatment? |
| Truth | 0.2646 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'nojump', 'did': 'ant'} |
| Also hold (logically implied) | S7 |
| Violated / absent | 2 / 33 |

## Target

- **S51 Imai et al. sequential ignorability**: estimate 0.291 (SE 0.020), z = 1.34. Every assumption holds.
- **S55 IV mediation**: estimate 0.302 (SE 0.034), z = 1.10. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 1.473 | 0.046 | 8.76 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 0.956 | 0.029 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 0.303 | 0.014 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 0.767 | 0.138 | — |
| S18 IV with homogeneity | absent |  | 0.767 | 0.138 | — |
| S19 IV with full support | absent |  | 0.767 | 0.138 | — |
| S20 IV with no always-takers | absent |  | 0.767 | 0.138 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 0.887 | 0.192 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 0.561 | 0.025 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 0.561 | 0.025 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 0.749 | 0.038 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 0.641 | 0.032 | — |
| S51 Imai et al. sequential ignorability | **target** |  | 0.291 | 0.020 | — |
| S55 IV mediation | **target** |  | 0.302 | 0.034 | — |
| S56 DiD mediation | violated | S56.2, S56.4 | 0.300 | 0.013 | 0.93 (imprecise) |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S7**: Treatment is unconfounded given the covariates; this identifies the total effect only.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `attended` was chosen by the people involved; it depends on `age`, `female`, `experience`, `prior_wage`, `months_unemp` and `invited`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S56 DiD mediation

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S56.1 Treatment affects the mediator | Testable | no | | | | |
| S56.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `attended` was chosen by the people involved; it depends on `age`, `female`, `experience`, `prior_wage`, `months_unemp` and `invited`. | `` | {"t_mode": "index"} | description |
| S56.3 Treatment moves the mediator in the same direction for everyone | Untestable | no | | | | |
| S56.4 Without treatment, outcome trends would be parallel across groups defined by how the mediator responds | Untestable | **yes** | `depress_base` was measured after `attended` was known, and treated job seekers had already responded. | `Ypre += 0.58·T` | {"ant": 0.58} | description |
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

- first_stage_F (Z on T): 562.4
- P(T=1 | Z off): 0.321
- P(T=1 | Z on): 0.613
- effect of T on M (difference in means): 1.189
- baseline outcome gap, treated minus untreated: 1.308
- first_stage_F (Z2 on M): 1093.2

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.16 + 0.9(0.6·X1 + X2 − 0.45) + 0·U + 1.46·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0·T + 0.5·X1 + N(0,1)
M = 0.9·T + 0.4·X1 + 0·U + 0·W + 0.52·L + 1.13·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.07·U + 0.74·W + 0.44·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.48·L + 0.49·M + εy
effect_i = 1.03 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.07 − 0)·U + 0·W + (0.44 − 0)·Rf + 0.58·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.35·C1 + -0.36·C2 + 0.46·C3
Y0part and Ypre += 0.52·C1 + 0.49·C2 + 0.52·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A job-search workshop for recently unemployed adults, with follow-up surveys on mental health. The data contain 6,000 rows.

`age`, `female`, `hardship`, `experience`, `prior_wage`, `months_unemp`, `married` and `children` were recorded at baseline, before `attended`. `invited` records whether the job seeker was invited to the workshop. It was determined by chance. `coach_call` records whether the job seeker received a separate reminder aimed at `self_efficacy`, assigned by a separate lottery. `attended` was chosen by the job seekers and the staff working with them; the choice took account of `age`, `female`, `experience`, `prior_wage`, `months_unemp` and `invited`. Nothing else entered the choice. `depress_base` is the same outcome as `depress`, measured once earlier; job seekers learned their `attended` status before it was measured. `employer_contacts` and `self_efficacy` were measured after `attended` began and before `depress`. `job_satisfaction` was recorded at the follow-up, at the same time as `depress`. Apart from its effect on `attended`, `invited` has no effect on `depress`. No job seeker is less likely to take `attended` because of `invited`. `attended` has the same effect on `depress` for every job seeker. Without `attended`, the change from `depress_base` to `depress` would on average have been the same for job seekers that took `attended` as for comparable job seekers that did not. Nothing unrecorded affects both `self_efficacy` and `depress`. Apart from its effect on `self_efficacy`, `coach_call` has no effect on `depress`.

`depress_base` was measured after `attended` was known, and treated job seekers had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `hardship` | economic hardship score |
| `experience` | years of work experience |
| `prior_wage` | hourly wage at the last job, $ |
| `months_unemp` | months unemployed before baseline |
| `married` | married (1 = yes) |
| `children` | number of children |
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

# hm_NIE_00_dataonly: S51 + S55 for NIE

**PASSED** verification after 1 attempt(s). Domain: star_canada. Archetype: xs. Generated deterministically by `idbench.det` (seed 3452276191, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **NIE**: Natural Indirect Effect (NIE) |
| Target strategies | **S51** Imai et al. sequential ignorability, **S55** IV mediation |
| Question | What is the average effect on second-year grade-point average of changing credits earned in the first year from its value without the treatment (using the advising services) to its value with it, for students who receive the treatment? |
| Truth | 0.1950 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'nojump', 'did': 'ant'} |
| Also hold (logically implied) | S7 |
| Violated / absent | 1 / 34 |

## Target

- **S51 Imai et al. sequential ignorability**: estimate 0.201 (SE 0.032), z = 0.20. Every assumption holds.
- **S55 IV mediation**: estimate 0.281 (SE 0.069), z = 1.25. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 1.646 | 0.075 | 6.41 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 0.797 | 0.070 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 0.182 | 0.027 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 0.898 | 0.280 | — |
| S18 IV with homogeneity | absent |  | 0.898 | 0.280 | — |
| S19 IV with full support | absent |  | 0.898 | 0.280 | — |
| S20 IV with no always-takers | absent |  | 0.898 | 0.280 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 0.869 | 0.451 | — |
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
| S49 Randomized treatment and mediator | absent |  | 1.142 | 0.077 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 0.613 | 0.069 | — |
| S51 Imai et al. sequential ignorability | **target** |  | 0.201 | 0.032 | — |
| S55 IV mediation | **target** |  | 0.281 | 0.069 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `used_services` was chosen by the people involved; it depends on `hs_avg`, `female`, `attendance_prev`, `parent_income` and `offered`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All students come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `gpa2` is recorded for the same students as `used_services`; there is no experimental sample with only short-term outcomes. |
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
| S34 DiD | `gpa2` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per student and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `gpa2` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are student-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are student-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are student-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S56 DiD mediation | `gpa2` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 153.1
- P(T=1 | Z off): 0.315
- P(T=1 | Z on): 0.619
- effect of T on M (difference in means): 0.903
- first_stage_F (Z2 on M): 212.4

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.17 + 0.96(0.6·X1 + X2 − 0.45) + 0·U + 1.43·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0·T + 0.5·X1 + N(0,1)
M = 0.65·T + 0.4·X1 + 0·U + 0·W + 0.52·L + 1.03·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1·U + 0.78·W + 0.4·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.49·L + 0.5·M + εy
effect_i = 1 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1 − 0)·U + 0·W + (0.4 − 0)·Rf + 0.25·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.45·C1 + -0.37·C2
Y0part and Ypre += 0.45·C1 + 0.55·C2
irrelevant covariates N1 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.57·(X1² − 1);  Y0part and Ypre += 0.96·(X1² − 1) + 0.96·X3·(X2 − 0.45)
```

## Description the tested model sees

First-year students at a university that offered advising, peer support and grade incentives to a random subset. The data contain 1,500 rows.

`hs_avg`, `female`, `age`, `attendance_prev`, `parent_income` and `urban` were recorded at baseline, before `used_services`. `offered` records whether the student was offered the services. It was determined by chance. `study_nudge` records whether the student received a separate reminder aimed at `credits`, assigned by a separate lottery. `used_services` was chosen by the students and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `advisor_meetings` and `credits` were measured after `used_services` began and before `gpa2`. `homework_hrs` comes from the follow-up survey. Apart from its effect on `used_services`, `offered` has no effect on `gpa2`. No student is less likely to take `used_services` because of `offered`. `used_services` has the same effect on `gpa2` for every student. Nothing unrecorded affects both `credits` and `gpa2`. Apart from its effect on `credits`, `study_nudge` has no effect on `gpa2`.



## Variables

| Column | Meaning |
|---|---|
| `hs_avg` | high-school grade average |
| `female` | female (1 = yes) |
| `age` | age |
| `attendance_prev` | attendance rate the year before, % |
| `parent_income` | parents' income, $1000s |
| `urban` | lives in an urban area (1 = yes) |
| `offered` | offered services and incentives (1 = yes) |
| `study_nudge` | got weekly email nudges about study time (1 = yes) |
| `used_services` | used the advising services (1 = yes) |
| `advisor_meetings` | advisor meetings |
| `credits` | credits earned in the first year |
| `homework_hrs` | weekly homework hours at follow-up |
| `gpa2` | second-year grade-point average |

## Question

What is the average effect on second-year grade-point average of changing credits earned in the first year from its value without the treatment (using the advising services) to its value with it, for students who receive the treatment?

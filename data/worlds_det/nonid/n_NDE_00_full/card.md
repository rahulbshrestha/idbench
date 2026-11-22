# n_NDE_00_full:  for NDE

**PASSED** verification after 1 attempt(s). Domain: star_canada. Archetype: xs. Generated deterministically by `idbench.det` (seed 3746211574, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **NDE**: Natural Direct Effect (NDE) |
| Target strategies |  |
| Question | What is the average effect of using the advising services on second-year grade-point average that does not run through credits earned in the first year, that is, with credits earned in the first year kept at the value it would take without the treatment? |
| Truth | 1.0575 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'nojump', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 34 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 2.219 | 0.039 | 10.05 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 2.013 | 0.033 | 9.57 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 0.512 | 0.021 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 2.839 | 7.356 | — |
| S18 IV with homogeneity | absent |  | 2.839 | 7.356 | — |
| S19 IV with full support | absent |  | 2.839 | 7.356 | — |
| S20 IV with no always-takers | absent |  | 2.839 | 7.356 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 1.655 | 1.496 | — |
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
| S49 Randomized treatment and mediator | absent |  | 1.369 | 0.041 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 1.558 | 0.035 | — |
| S51 Imai et al. sequential ignorability | violated | S51.2, S51.3, S51.5 | 1.398 | 0.039 | 2.94 |
| S55 IV mediation | violated | S55.1, S55.2 | 0.738 | 41.079 | 0.00 (imprecise) |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `used_services` was chosen by the people involved; it depends on `hs_avg`, `female`, `urban`, `commute_min`, `special_ed` and `siblings`, and on the student's ability. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 1.06} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The student's ability, which was not recorded, raises both the chance of `used_services` and `gpa2`; {P1} and {P2} measure it only with error. | `T index += 1.06·U ;  Y += 1.19·U` | {"t_u": 1.06, "bu": 1.19} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S51 Imai et al. sequential ignorability

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S51.1 Positivity for treatment and mediator | Testable | no | | | | |
| S51.2 Treatment is unconfounded given X | Untestable | **yes** | The student's ability, which was not recorded, raises both the chance of `used_services` and `gpa2`; {P1} and {P2} measure it only with error. | `T index += 1.06·U ;  Y += 1.19·U` | {"t_u": 1.06, "bu": 1.19} | description |
| S51.3 Mediator is unconfounded given treatment and X | Untestable | **yes** | The student's study habits, which was not recorded, moves both `credits` and `gpa2`. | `M += 0.66·W ;  Y += 0.7·W` | {"m_w": 0.66, "y_w": 0.7} | description |
| S51.4 Cross-world independence: Y(t, m) ⫫ M(t′) | X | Untestable | no | | | | |
| S51.5 No mediator-outcome confounder is affected by treatment | Untestable | **yes** | `advisor_meetings` is changed by `used_services` and then affects both `credits` and `gpa2`: a mediator-outcome confounder that treatment itself moves. | `L = 0.72·T + … ;  M += 0.41·L ;  Y += 0.52·L` | {"l_t": 0.72, "l_m": 0.41, "l_y": 0.52} | description |
| S51.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S51.7 No interference between units | Untestable | no | | | | |

### S55 IV mediation

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S55.1 Instrument affects treatment | Testable | **yes** | `offered` does not change who gets `used_services`: `used_services` was chosen by the people involved; it depends on `hs_avg`, `female`, `urban`, `commute_min`, `special_ed` and `siblings`, and on the student's ability. | `no Z term in the treatment equation` | {"t_mode": "index", "t_z": 0.0} | data |
| S55.2 A second instrument affects the mediator | Testable | **yes** | `study_nudge` does not move `credits`. | `no Z2 term in the mediator equation` | {"m_z2": 0.0} | data |
| S55.3 Instrument is as good as random | Untestable | no | | | | |
| S55.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S55.5 The mediator's instrument is as good as random and affects the outcome only through the mediator | Untestable | no | | | | |
| S55.6 Monotonicity: no defiers | Untestable | no | | | | |
| S55.7 The mediator responds to its instrument in the same direction for everyone | Untestable | no | | | | |
| S55.8 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S55.9 No interference between units | Untestable | no | | | | |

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

- first_stage_F (Z on T): 3.3
- P(T=1 | Z off): 0.546
- P(T=1 | Z on): 0.523
- effect of T on M (difference in means): 1.263
- first_stage_F (Z2 on M): 0.2

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.19 + 0.91(0.6·X1 + X2 − 0.45) + 1.06·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.72·T + 0.5·X1 + N(0,1)
M = 0.7·T + 0.4·X1 + 0·U + 0.66·W + 0.41·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.19·U + 0.7·W + 0.57·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.52·L + 0.42·M + εy
effect_i = 1.15 + 0.53·X2 + 0.5·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.19 − 0.65)·U + 0·W + (0.57 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.44·C1 + -0.48·C2 + 0.38·C3 + -0.38·C4
Y0part and Ypre += 0.47·C1 + 0.4·C2 + 0.46·C3 + 0.57·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

First-year students at a university that offered advising, peer support and grade incentives to a random subset. The data contain 6,000 rows.

`hs_avg`, `female`, `age`, `urban`, `commute_min`, `special_ed`, `siblings`, `books_home`, `attendance_prev` and `parent_income` were recorded at baseline, before `used_services`. `offered` records whether the student was offered the services. It was determined by chance. `study_nudge` records whether the student received a separate reminder aimed at `credits`, assigned by a separate lottery. `used_services` was chosen by the students and the staff working with them; the choice took account of `hs_avg`, `female`, `urban`, `commute_min`, `special_ed` and `siblings`. The choice also depended on the student's ability, which was not recorded. `credits` also depended on the student's study habits, which was not recorded and which also shapes `gpa2`. `advisor_meetings` and `credits` were measured after `used_services` began and before `gpa2`. `homework_hrs` was recorded at the follow-up, at the same time as `gpa2`. Apart from its effect on `used_services`, `offered` has no effect on `gpa2`. No student is less likely to take `used_services` because of `offered`. Apart from its effect on `credits`, `study_nudge` has no effect on `gpa2`.

`advisor_meetings` is changed by `used_services` and then affects both `credits` and `gpa2`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `hs_avg` | high-school grade average |
| `female` | female (1 = yes) |
| `age` | age |
| `urban` | lives in an urban area (1 = yes) |
| `commute_min` | commute to school, minutes |
| `special_ed` | special-education status (1 = yes) |
| `siblings` | number of siblings |
| `books_home` | books at home, tens |
| `attendance_prev` | attendance rate the year before, % |
| `parent_income` | parents' income, $1000s |
| `offered` | offered services and incentives (1 = yes) |
| `study_nudge` | got weekly email nudges about study time (1 = yes) |
| `used_services` | used the advising services (1 = yes) |
| `advisor_meetings` | advisor meetings |
| `credits` | credits earned in the first year |
| `homework_hrs` | weekly homework hours at follow-up |
| `gpa2` | second-year grade-point average |

## Question

What is the average effect of using the advising services on second-year grade-point average that does not run through credits earned in the first year, that is, with credits earned in the first year kept at the value it would take without the treatment?

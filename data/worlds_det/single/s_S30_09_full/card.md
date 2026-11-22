# s_S30_09_full: S30 for LATE

**PASSED** verification after 1 attempt(s). Domain: colombia_vouchers. Archetype: xs. Generated deterministically by `idbench.det` (seed 3916646300, replicate 9); no language model was used.

| Field | Value |
|---|---|
| Estimand | **LATE**: Local Average Treatment Effect (LATE) |
| Target strategies | **S30** Fuzzy RDD |
| Question | What is the average effect of attending a private school on years of schooling completed by 21 among the students at the threshold value 0.00 of the poverty score below the voucher threshold who would receive the treatment (attending a private school) if they were above the threshold, and would not receive it otherwise? |
| Truth | 2.8801 |
| Decoy violations picked (rotation) | {'iv': 'excl', 'rd': 'protected', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 34 |

## Target

- **S30 Fuzzy RDD**: estimate 1.823 (SE 0.880), z = 1.20. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 6.092 | 0.108 | 9.94 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 4.665 | 0.102 | 5.84 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | violated | S16.3 | 5.780 | 0.435 | 2.22 |
| S18 IV with homogeneity | absent |  | 5.780 | 0.435 | — |
| S19 IV with full support | absent |  | 5.780 | 0.435 | — |
| S20 IV with no always-takers | absent |  | 5.780 | 0.435 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 6.326 | 0.562 | — |
| S29 Sharp RDD | absent |  | 0.943 | 0.355 | — |
| S30 Fuzzy RDD | **target** |  | 1.823 | 0.880 | — |
| S31 Local randomization RDD | absent |  | 2.063 | 0.772 | — |
| S32 RDD with strong assumptions | absent |  | 0.943 | 0.355 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `private` was chosen by the people involved; it depends on `age`, `girl`, `commute_min`, `won_voucher` and whether `poverty_stratum` is at or above the cutoff 0.00, and on the child's motivation. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.96} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The child's motivation, which was not recorded, raises both the chance of `private` and `years_school`; {P1} and {P2} measure it only with error. | `T index += 0.96·U ;  Y += 1.1·U` | {"t_u": 0.96, "bu": 1.1} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S16 IV

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S16.1 Instrument affects treatment | Testable | no | | | | |
| S16.2 Instrument is as good as random | Untestable | no | | | | |
| S16.3 Exclusion: instrument affects the outcome only through treatment | Untestable | **yes** | `won_voucher` changes `years_school` directly, whether or not the student takes `private`. | `Y += 0.53·Z` | {"y_z": 0.53} | description |
| S16.4 Monotonicity: no defiers | Untestable | no | | | | |
| S16.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S16.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All students come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `years_school` is recorded for the same students as `private`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `private` to `years_school` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | Identifies a different estimand (CATE), not the one asked for. |
| S31 Local randomization RDD | Identifies a different estimand (CATE), not the one asked for. |
| S32 RDD with strong assumptions | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S34 DiD | `years_school` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per student and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `years_school` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are student-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are student-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are student-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `private` to `years_school` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `private` to `years_school` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `private` to `years_school` is recorded. |
| S55 IV mediation | No variable on the path from `private` to `years_school` is recorded. |
| S56 DiD mediation | No variable on the path from `private` to `years_school` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 419.2
- P(T=1 | Z off): 0.342
- P(T=1 | Z on): 0.597
- jump in P(T) at the cutoff (|R| < 0.25): 0.428
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 0.92

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.21 + 0.89(0.6·X1 + X2 − 0.45) + 0.96·U + 1.66·s·Zc + 2.38(E − 0.5) + logistic > 0}
L = 0.64·T + 0.5·X1 + N(0,1)
M = 0.69·T + 0.4·X1 + 0·U + 0.78·W + 0.51·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.1·U + 0.72·W + 0.6·Rf + 0.53·Zc + 0·E + 0·P1 + 0·Z2 + 0.47·L + 0.42·M + εy
effect_i = 0.93 + 0.56·X2 + 0.52·U + 0.4·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.1 − 0)·U + 0·W + (0.6 − 0)·Rf + 0.62·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.32·C1
Y0part and Ypre += 0.48·C1
irrelevant covariates N1 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Records of a national lottery for private-secondary-school vouchers, followed to young adulthood. The data contain 6,000 rows.

`age`, `girl`, `hh_income`, `commute_min` and `books_home` were recorded at baseline, before `private`. `poverty_stratum` measures how far the family's poverty score was below the voucher threshold, which sits at 0.00. `won_voucher` records whether the student won the voucher lottery. It was determined by chance. `private` was chosen by the students and the staff working with them; the choice took account of `age`, `girl`, `commute_min`, `won_voucher` and whether `poverty_stratum` is at or above the cutoff 0.00. The choice also depended on the child's motivation, which was not recorded. `homework_hrs` was recorded at the follow-up, at the same time as `years_school`. No student is less likely to take `private` because of `won_voucher`. Nothing else changes for students at the cutoff of `poverty_stratum`.

`won_voucher` changes `years_school` directly, whether or not the student takes `private`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age at the lottery |
| `girl` | girl (1 = yes) |
| `hh_income` | household income index |
| `commute_min` | commute to school, minutes |
| `books_home` | books at home, tens |
| `poverty_stratum` | poverty score below the voucher threshold |
| `won_voucher` | won the voucher lottery (1 = yes) |
| `private` | attended a private school (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `years_school` | years of schooling completed by 21 |

## Question

What is the average effect of attending a private school on years of schooling completed by 21 among the students at the threshold value 0.00 of the poverty score below the voucher threshold who would receive the treatment (attending a private school) if they were above the threshold, and would not receive it otherwise?

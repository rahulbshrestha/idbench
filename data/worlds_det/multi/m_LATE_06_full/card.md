# m_LATE_06_full: S16 + S30 for LATE

**PASSED** verification after 1 attempt(s). Domain: colombia_vouchers. Archetype: xs. Generated deterministically by `idbench.det` (seed 2529779216, replicate 6); no language model was used.

| Field | Value |
|---|---|
| Estimand | **LATE**: Local Average Treatment Effect (LATE) |
| Target strategies | **S16** IV, **S30** Fuzzy RDD |
| Question | What is the average effect of attending a private school on years of schooling completed by 21 among the students at the threshold value 0.00 of the poverty score below the voucher threshold who would receive the treatment (attending a private school) if they were above the threshold, and would not receive it otherwise? |
| Truth | 3.0568 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'protected', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 34 |

## Target

- **S16 IV**: estimate 3.544 (SE 0.567), z = 0.86. Every assumption holds.
- **S30 Fuzzy RDD**: estimate 3.623 (SE 0.906), z = 0.62. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 5.801 | 0.126 | 7.26 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 4.646 | 0.110 | 4.83 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | **target** |  | 3.544 | 0.567 | — |
| S18 IV with homogeneity | absent |  | 3.544 | 0.567 | — |
| S19 IV with full support | absent |  | 3.544 | 0.567 | — |
| S20 IV with no always-takers | absent |  | 3.544 | 0.567 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 4.201 | 0.555 | — |
| S29 Sharp RDD | absent |  | 1.710 | 0.409 | — |
| S30 Fuzzy RDD | **target** |  | 3.623 | 0.906 | — |
| S31 Local randomization RDD | absent |  | 4.262 | 0.820 | — |
| S32 RDD with strong assumptions | absent |  | 1.710 | 0.409 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `private` was chosen by the people involved; it depends on `age`, `girl`, `books_home`, `attendance_prev`, `siblings`, `parent_income`, `won_voucher` and whether `poverty_stratum` is at or above the cutoff 0.00, and on the child's motivation. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.95} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The child's motivation, which was not recorded, raises both the chance of `private` and `years_school`; {P1} and {P2} measure it only with error. | `T index += 0.95·U ;  Y += 1.2·U` | {"t_u": 0.95, "bu": 1.2} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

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

- first_stage_F (Z on T): 360.9
- P(T=1 | Z off): 0.371
- P(T=1 | Z on): 0.609
- jump in P(T) at the cutoff (|R| < 0.25): 0.448
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 0.93

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.17 + 0.93(0.6·X1 + X2 − 0.45) + 0.95·U + 1.57·s·Zc + 2.74(E − 0.5) + logistic > 0}
L = 0.58·T + 0.5·X1 + N(0,1)
M = 0.77·T + 0.4·X1 + 0·U + 0.71·W + 0.59·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.2·U + 0.6·W + 0.44·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.54·L + 0.53·M + εy
effect_i = 0.85 + 0.62·X2 + 0.5·U + 0.4·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.2 − 0.71)·U + 0·W + (0.44 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.44·C1 + -0.45·C2 + 0.47·C3 + -0.47·C4
Y0part and Ypre += 0.55·C1 + 0.43·C2 + 0.48·C3 + 0.56·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Records of a national lottery for private-secondary-school vouchers, followed to young adulthood. The data contain 6,000 rows.

`age`, `girl`, `hh_income`, `books_home`, `attendance_prev`, `siblings`, `parent_income`, `special_ed`, `urban` and `commute_min` were recorded at baseline, before `private`. `poverty_stratum` measures how far the family's poverty score was below the voucher threshold, which sits at 0.00. `won_voucher` records whether the student won the voucher lottery. It was determined by chance. `private` was chosen by the students and the staff working with them; the choice took account of `age`, `girl`, `books_home`, `attendance_prev`, `siblings`, `parent_income`, `won_voucher` and whether `poverty_stratum` is at or above the cutoff 0.00. The choice also depended on the child's motivation, which was not recorded. `homework_hrs` was recorded at the follow-up, at the same time as `years_school`. Apart from its effect on `private`, `won_voucher` has no effect on `years_school`. No student is less likely to take `private` because of `won_voucher`. Nothing else changes for students at the cutoff of `poverty_stratum`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age at the lottery |
| `girl` | girl (1 = yes) |
| `hh_income` | household income index |
| `books_home` | books at home, tens |
| `attendance_prev` | attendance rate the year before, % |
| `siblings` | number of siblings |
| `parent_income` | parents' income, $1000s |
| `special_ed` | special-education status (1 = yes) |
| `urban` | lives in an urban area (1 = yes) |
| `commute_min` | commute to school, minutes |
| `poverty_stratum` | poverty score below the voucher threshold |
| `won_voucher` | won the voucher lottery (1 = yes) |
| `private` | attended a private school (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `years_school` | years of schooling completed by 21 |

## Question

What is the average effect of attending a private school on years of schooling completed by 21 among the students at the threshold value 0.00 of the poverty score below the voucher threshold who would receive the treatment (attending a private school) if they were above the threshold, and would not receive it otherwise?

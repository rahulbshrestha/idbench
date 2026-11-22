# s_S13_05_dataonly: S13 for ATT

**PASSED** verification after 1 attempt(s). Domain: colombia_vouchers. Archetype: xs. Generated deterministically by `idbench.det` (seed 2293299001, replicate 5); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S13** Surrogate index |
| Question | What is the average effect of attending a private school on years of schooling completed by 21 among the trial students who actually received it? |
| Truth | 0.4590 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'none'} |
| Also hold (logically implied) | none |
| Violated / absent | 0 / 37 |

## Target

- **S13 Surrogate index**: estimate 0.637 (SE 0.123), z = 1.45. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | absent |  | — | — | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | absent |  | — | — | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | **target** |  | 0.637 | 0.123 | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | — | — | — |
| S18 IV with homogeneity | absent |  | — | — | — |
| S19 IV with full support | absent |  | — | — | — |
| S20 IV with no always-takers | absent |  | — | — | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | — | — | — |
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
| S49 Randomized treatment and mediator | absent |  | — | — | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | — | — | — |
| S51 Imai et al. sequential ignorability | absent |  | — | — | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S1 Randomization | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S7 Backdoor adjustment | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S14 Front-door adjustment | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S15 Proximal inference | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S16 IV | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S18 IV with homogeneity | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S19 IV with full support | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S20 IV with no always-takers | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S29 Sharp RDD | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S30 Fuzzy RDD | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S31 Local randomization RDD | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S32 RDD with strong assumptions | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S34 DiD | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S35 Staggered DiD | There are two outcome measurements per student and one adoption date; adoption is not staggered. |
| S36 Triple differences | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S37 Fuzzy DiD | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S41 Synthetic control | The data are student-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are student-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are student-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S50 No unmeasured treatment or mediator confounding | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S51 Imai et al. sequential ignorability | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S55 IV mediation | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S56 DiD mediation | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |
| S59 Experimental and observational data plus monotonicity | `years_school` is recorded only in the historical cohort, where nobody received `private`; treatment and the long-term outcome are never observed for the same students. |

## Data diagnostics


## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
S ~ Bernoulli(0.5)  (1 = trial);  T ~ Bernoulli(0.5) if S = 1, else 0
L = 0·T + 0.5·X1 + N(0,1)
M = 0.68·T + 0.4·X1 + 0·U + 0·W + 0.51·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.16·U + 0.69·W + 0.42·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.54·L + 0.45·M + εy
effect_i = 0 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.16 − 0)·U + 0·W + (0.42 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.33·C1 + -0.46·C2 + 0.34·C3
Y0part and Ypre += 0.54·C1 + 0.46·C2 + 0.5·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Records of a national lottery for private-secondary-school vouchers, followed to young adulthood. The data contain 6,000 rows.

`age`, `girl`, `hh_income`, `special_ed`, `siblings`, `parent_income`, `books_home` and `attendance_prev` were recorded at baseline, before `private`. `poverty_stratum` measures how far the family's poverty score was below the voucher threshold, which sits at 0.00. `won_voucher` records whether the student won the voucher lottery. It was determined by chance. The data combine two groups (`in_lottery`): a trial (`in_lottery` = 1) in which `private` was assigned by lottery and `test_3y` was recorded but follow-up ended before `years_school`; and an earlier cohort (`in_lottery` = 0), before `private` existed, in which both `test_3y` and `years_school` were recorded. `repeat_grades` and `test_3y` were measured after `private` began and before `years_school`. `homework_hrs` was recorded at the follow-up, at the same time as `years_school`. Apart from its effect on `private`, `won_voucher` has no effect on `years_school`. No student is less likely to take `private` because of `won_voucher`. `private` has the same effect on `years_school` for every student. Nothing else changes for students at the cutoff of `poverty_stratum`. `private` affects `years_school` only through `test_3y`. Nothing unrecorded affects both `test_3y` and `years_school`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age at the lottery |
| `girl` | girl (1 = yes) |
| `hh_income` | household income index |
| `special_ed` | special-education status (1 = yes) |
| `siblings` | number of siblings |
| `parent_income` | parents' income, $1000s |
| `books_home` | books at home, tens |
| `attendance_prev` | attendance rate the year before, % |
| `poverty_stratum` | poverty score below the voucher threshold |
| `won_voucher` | won the voucher lottery (1 = yes) |
| `private` | attended a private school (1 = yes) |
| `repeat_grades` | grades repeated |
| `test_3y` | test score three years later |
| `homework_hrs` | weekly homework hours at follow-up |
| `years_school` | years of schooling completed by 21 |
| `in_lottery` | in the lottery cohort (1) or the earlier cohort (0) |

## Question

What is the average effect of attending a private school on years of schooling completed by 21 among the trial students who actually received it?

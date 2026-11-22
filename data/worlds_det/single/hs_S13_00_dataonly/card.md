# hs_S13_00_dataonly: S13 for ATE

**PASSED** verification after 1 attempt(s). Domain: charter. Archetype: xs. Generated deterministically by `idbench.det` (seed 2622155725, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S13** Surrogate index |
| Question | What is the average effect of attending the charter school on college credits by age 20 across all students? |
| Truth | 2.9930 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'none'} |
| Also hold (logically implied) | none |
| Violated / absent | 0 / 37 |

## Target

- **S13 Surrogate index**: estimate 4.891 (SE 2.129), z = 0.89. Every assumption holds.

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
| S13 Surrogate index | **target** |  | 4.891 | 2.129 | — |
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
| S1 Randomization | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S7 Backdoor adjustment | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S14 Front-door adjustment | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S15 Proximal inference | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S16 IV | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S18 IV with homogeneity | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S19 IV with full support | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S20 IV with no always-takers | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S29 Sharp RDD | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S30 Fuzzy RDD | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S31 Local randomization RDD | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S32 RDD with strong assumptions | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S34 DiD | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S35 Staggered DiD | There are two outcome measurements per student and one adoption date; adoption is not staggered. |
| S36 Triple differences | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S37 Fuzzy DiD | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S41 Synthetic control | The data are student-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are student-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are student-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S50 No unmeasured treatment or mediator confounding | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S51 Imai et al. sequential ignorability | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S55 IV mediation | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S56 DiD mediation | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |
| S59 Experimental and observational data plus monotonicity | `college_credits` is recorded only in the historical cohort, where nobody received `attended`; treatment and the long-term outcome are never observed for the same students. |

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
M = 0.73·T + 0.4·X1 + 0·U + 0·W + 0.41·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.15·U + 0.76·W + 0.48·Rf + 0·Zc + 0·E + 0.235·P1 + 0·Z2 + 0.5·L + 0.41·M + εy
effect_i = 0 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.15 − 0)·U + 0·W + (0.48 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.4·C1 + -0.41·C2
Y0part and Ypre += 0.4·C1 + 0.5·C2
irrelevant covariates N1 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.45·(X1² − 1);  Y0part and Ypre += 0.9·(X1² − 1) + 0.9·X3·(X2 − 0.45)
```

## Description the tested model sees

Admission lotteries at oversubscribed urban charter schools, linked to state test and college records. The data contain 1,500 rows.

`age`, `girl`, `attend_base`, `attendance_prev`, `commute_min` and `parent_income` were recorded at baseline, before `attended`. `math_base` and `read_base` are two separate, imperfect measurements of the student's ability, which itself is not recorded. `offer` records whether the student was offered a seat in the admission lottery. It was determined by chance. The data combine two groups (`in_lottery`): a trial (`in_lottery` = 1) in which `attended` was assigned by lottery and `math_g8` was recorded but follow-up ended before `college_credits`; and an earlier cohort (`in_lottery` = 0), before `attended` existed, in which both `math_g8` and `college_credits` were recorded. `days_absent` and `math_g8` were measured after `attended` began and before `college_credits`. `homework_hrs` comes from the follow-up survey. Apart from its effect on `attended`, `offer` has no effect on `college_credits`. No student is less likely to take `attended` because of `offer`. `attended` has the same effect on `college_credits` for every student. `attended` affects `college_credits` only through `math_g8`. Nothing unrecorded affects both `math_g8` and `college_credits`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age at application |
| `girl` | girl (1 = yes) |
| `attend_base` | baseline attendance rate, % |
| `attendance_prev` | attendance rate the year before, % |
| `commute_min` | commute to school, minutes |
| `parent_income` | parents' income, $1000s |
| `math_base` | baseline math score |
| `read_base` | baseline reading score |
| `offer` | offered a seat in the lottery (1 = yes) |
| `attended` | attended the charter school (1 = yes) |
| `days_absent` | days absent in grade 7 |
| `math_g8` | grade-8 math score |
| `homework_hrs` | weekly homework hours at follow-up |
| `college_credits` | college credits by age 20 |
| `in_lottery` | in the lottery cohort (1) or an earlier cohort (0) |

## Question

What is the average effect of attending the charter school on college credits by age 20 across all students?

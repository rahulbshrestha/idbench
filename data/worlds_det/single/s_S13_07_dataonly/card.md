# s_S13_07_dataonly: S13 for ATT

**PASSED** verification after 1 attempt(s). Domain: summer_jobs. Archetype: xs. Generated deterministically by `idbench.det` (seed 1723766293, replicate 7); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S13** Surrogate index |
| Question | What is the average effect of working in the summer-jobs programme on violent-crime arrests per 100 among the trial youths who actually received it? |
| Truth | 0.3444 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'none'} |
| Also hold (logically implied) | none |
| Violated / absent | 0 / 37 |

## Target

- **S13 Surrogate index**: estimate 0.281 (SE 0.084), z = 0.76. Every assumption holds.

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
| S13 Surrogate index | **target** |  | 0.281 | 0.084 | — |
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
| S1 Randomization | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S7 Backdoor adjustment | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S14 Front-door adjustment | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S15 Proximal inference | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S16 IV | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S18 IV with homogeneity | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S19 IV with full support | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S20 IV with no always-takers | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S29 Sharp RDD | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S30 Fuzzy RDD | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S31 Local randomization RDD | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S32 RDD with strong assumptions | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S34 DiD | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S35 Staggered DiD | There are two outcome measurements per youth and one adoption date; adoption is not staggered. |
| S36 Triple differences | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S37 Fuzzy DiD | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S41 Synthetic control | The data are youth-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are youth-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are youth-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S50 No unmeasured treatment or mediator confounding | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S51 Imai et al. sequential ignorability | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S55 IV mediation | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S56 DiD mediation | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |
| S59 Experimental and observational data plus monotonicity | `violent_arrests` is recorded only in the historical cohort, where nobody received `worked`; treatment and the long-term outcome are never observed for the same youths. |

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
M = 0.82·T + 0.4·X1 + 0·U + 0·W + 0.54·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.85·U + 0.8·W + 0.56·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.58·L + 0.42·M + εy
effect_i = 0 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.85 − 0)·U + 0·W + (0.56 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.35·C1 + -0.46·C2 + 0.44·C3 + -0.47·C4
Y0part and Ypre += 0.49·C1 + 0.44·C2 + 0.41·C3 + 0.48·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A city summer-jobs programme that admitted applicants by lottery, followed with arrest records. The data contain 6,000 rows.

`age`, `male`, `gpa`, `school_years`, `neighbourhood_crime`, `household_income`, `age_first_arrest`, `gang_area`, `employed_before` and `prior_arrests` were recorded at baseline, before `worked`. `lottery` records whether the youth won a programme slot. It was determined by chance. The data combine two groups (`in_lottery`): a trial (`in_lottery` = 1) in which `worked` was assigned by lottery and `work_hours` was recorded but follow-up ended before `violent_arrests`; and an earlier cohort (`in_lottery` = 0), before `worked` existed, in which both `work_hours` and `violent_arrests` were recorded. `school_days` and `work_hours` were measured after `worked` began and before `violent_arrests`. `police_contacts` was recorded at the follow-up, at the same time as `violent_arrests`. Apart from its effect on `worked`, `lottery` has no effect on `violent_arrests`. No youth is less likely to take `worked` because of `lottery`. `worked` has the same effect on `violent_arrests` for every youth. `worked` affects `violent_arrests` only through `work_hours`. Nothing unrecorded affects both `work_hours` and `violent_arrests`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `gpa` | grade-point average |
| `school_years` | years of schooling |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `household_income` | household income, $1000s |
| `age_first_arrest` | age at first arrest |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `employed_before` | employed in the year before (1 = yes) |
| `prior_arrests` | prior arrests |
| `lottery` | won a programme slot (1 = yes) |
| `worked` | worked in the programme (1 = yes) |
| `school_days` | school days attended next year |
| `work_hours` | hours worked in the following year |
| `police_contacts` | police contacts after baseline |
| `violent_arrests` | violent-crime arrests per 100 |
| `in_lottery` | in the lottery cohort (1) or the earlier cohort (0) |

## Question

What is the average effect of working in the summer-jobs programme on violent-crime arrests per 100 among the trial youths who actually received it?

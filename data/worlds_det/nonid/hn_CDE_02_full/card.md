# hn_CDE_02_full:  for CDE

**PASSED** verification after 1 attempt(s). Domain: summer_jobs. Archetype: xs. Generated deterministically by `idbench.det` (seed 3913956479, replicate 2); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CDE**: Controlled Direct Effect (CDE) |
| Target strategies |  |
| Question | If hours worked in the following year were held at 377.0 for everyone, what would be the average effect of working in the summer-jobs programme on violent-crime arrests per 100? |
| Truth | 1.5448 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'nojump', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 34 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 3.723 | 0.162 | 4.48 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 2.465 | 0.143 | 2.15 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 1.101 | 0.076 | — |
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
| S49 Randomized treatment and mediator | violated | S49.2 | 2.067 | 0.140 | 1.24 |
| S50 No unmeasured treatment or mediator confounding | violated | S50.2, S50.3 | 1.584 | 0.133 | 0.10 ⚠ close to truth |
| S51 Imai et al. sequential ignorability | absent |  | 1.340 | 0.130 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `worked` was chosen by the people involved; it depends on `age`, `male`, `household_income`, `employed_before`, `gang_area` and `neighbourhood_crime`, and on the youth's exposure to risk. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.365} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The youth's exposure to risk, which was not recorded, raises both the chance of `worked` and `violent_arrests`; {P1} and {P2} measure it only with error. | `T index += 0.365·U ;  Y += 0.98·U` | {"t_u": 0.365, "bu": 0.98} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S49 Randomized treatment and mediator

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S49.1 Each treatment and mediator combination occurs | Testable | no | | | | |
| S49.2 Treatment and mediator were randomly assigned | By design | **yes** | `work_hours` was not assigned at random; it follows from `worked`, `age`, `school_days` and unrecorded factors. Treatment was not randomized: `worked` was chosen by the people involved; it depends on `age`, `male`, `household_income`, `employed_before`, `gang_area` and `neighbourhood_crime`, and on the youth's exposure to risk. | `M = m_t·T + 0.4·X1 + m_w·W + l_m·L + noise` | {"m_mode": "natural", "t_mode": "index"} | description |
| S49.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S49.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S49.5 No interference between units | Untestable | no | | | | |

### S50 No unmeasured treatment or mediator confounding

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S50.1 Positivity for treatment and mediator | Testable | no | | | | |
| S50.2 Treatment is unconfounded given X | Untestable | **yes** | The youth's exposure to risk, which was not recorded, raises both the chance of `worked` and `violent_arrests`; {P1} and {P2} measure it only with error. | `T index += 0.365·U ;  Y += 0.98·U` | {"t_u": 0.365, "bu": 0.98} | description |
| S50.3 Mediator is unconfounded given treatment and X | Untestable | **yes** | The youth's peer network, which was not recorded, moves both `work_hours` and `violent_arrests`. | `M += 0.29·W ;  Y += 0.62·W` | {"m_w": 0.29, "y_w": 0.62} | description |
| S50.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S50.5 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All youths come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `violent_arrests` is recorded for the same youths as `worked`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `worked` from outside the youth's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `worked` from outside the youth's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `worked` from outside the youth's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `worked` from outside the youth's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `worked` from outside the youth's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `violent_arrests` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per youth and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `violent_arrests` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are youth-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are youth-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are youth-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S55 IV mediation | No instrument is recorded: no variable shifts `worked` from outside the youth's own choice. |
| S56 DiD mediation | `violent_arrests` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- effect of T on M (difference in means): 1.396

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.19 + 0.8(0.6·X1 + X2 − 0.45) + 0.365·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.66·T + 0.5·X1 + N(0,1)
M = 0.75·T + 0.4·X1 + 0·U + 0.29·W + 0.58·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.98·U + 0.62·W + 0.44·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.52·L + 0.59·M + εy
effect_i = 0.95 + 0.56·X2 + 0.5·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.98 − 0.245)·U + 0·W + (0.44 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.35·C1 + -0.42·C2 + 0.43·C3 + -0.36·C4
Y0part and Ypre += 0.49·C1 + 0.45·C2 + 0.49·C3 + 0.58·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.48·(X1² − 1);  Y0part and Ypre += 0.88·(X1² − 1) + 0.88·X3·(X2 − 0.45)
```

## Description the tested model sees

A city summer-jobs programme that admitted applicants by lottery, followed with arrest records. The data contain 1,500 rows.

`age`, `male`, `gpa`, `household_income`, `employed_before`, `gang_area`, `neighbourhood_crime`, `prior_arrests`, `school_years` and `age_first_arrest` were recorded at baseline, before `worked`. `worked` was chosen by the youths and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the youth's exposure to risk, which was not recorded. `work_hours` also depended on the youth's peer network, which was not recorded and which also shapes `violent_arrests`. `school_days` and `work_hours` were measured after `worked` began and before `violent_arrests`. `police_contacts` comes from the follow-up survey.

Treatment was not randomized: `worked` was chosen by the people involved; it depends on `age`, `male`, `household_income`, `employed_before`, `gang_area` and `neighbourhood_crime`, and on the youth's exposure to risk. `work_hours` was not assigned at random; it follows from `worked`, `age`, `school_days` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `gpa` | grade-point average |
| `household_income` | household income, $1000s |
| `employed_before` | employed in the year before (1 = yes) |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `prior_arrests` | prior arrests |
| `school_years` | years of schooling |
| `age_first_arrest` | age at first arrest |
| `worked` | worked in the programme (1 = yes) |
| `school_days` | school days attended next year |
| `work_hours` | hours worked in the following year |
| `police_contacts` | police contacts after baseline |
| `violent_arrests` | violent-crime arrests per 100 |

## Question

If hours worked in the following year were held at 377.0 for everyone, what would be the average effect of working in the summer-jobs programme on violent-crime arrests per 100?

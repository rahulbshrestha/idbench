# hs_S24_03_full: S24 for QTE

**PASSED** verification after 1 attempt(s). Domain: qob. Archetype: xs. Generated deterministically by `idbench.det` (seed 3744790558, replicate 3); no language model was used.

| Field | Value |
|---|---|
| Estimand | **QTE**: Quantile Treatment Effect (QTE) |
| Target strategies | **S24** IV quantile regression |
| Question | By how much does completing an extra year of school shift the 75th percentile of weekly log wage, comparing everyone receiving it with no one receiving it? |
| Truth | 143.3983 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'manip', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 35 |

## Target

- **S24 IV quantile regression**: estimate 221.310 (SE 111.958), z = 0.70. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 263.560 | 21.380 | 1.87 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 165.891 | 11.776 | 0.64 (imprecise) |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 173.912 | 60.829 | — |
| S18 IV with homogeneity | absent |  | 173.912 | 60.829 | — |
| S19 IV with full support | absent |  | 173.912 | 60.829 | — |
| S20 IV with no always-takers | absent |  | 173.912 | 60.829 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | **target** |  | 221.310 | 111.958 | — |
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

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `extra_year` was chosen by the people involved; it depends on `birth_year`, `black`, `parent_income`, `attendance_prev` and `born_q1`, and on the man's ability. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.495} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The man's ability, which was not recorded, raises both the chance of `extra_year` and `log_wage`; {P1} and {P2} measure it only with error. | `T index += 0.495·U ;  Y += 0.93·U` | {"t_u": 0.495, "bu": 0.93} | description |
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
| S12 Transportability | All men come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `log_wage` is recorded for the same men as `extra_year`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `extra_year` to `log_wage` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `log_wage` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per man and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `log_wage` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are man-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are man-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are man-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `extra_year` to `log_wage` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `extra_year` to `log_wage` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `extra_year` to `log_wage` is recorded. |
| S55 IV mediation | No variable on the path from `extra_year` to `log_wage` is recorded. |
| S56 DiD mediation | No variable on the path from `extra_year` to `log_wage` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 65.4
- P(T=1 | Z off): 0.354
- P(T=1 | Z on): 0.557

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = −1 for 12% of units, else +1
Z2 ~ Bernoulli(0.5)
T = 1{-0.18 + 0.84(0.6·X1 + X2 − 0.45) + 0.495·U + 1.18·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.6·T + 0.5·X1 + N(0,1)
M = 0.8·T + 0.4·X1 + 0·U + 0.365·W + 0.49·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.93·U + 0.82·W + 0.53·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.58·L + 0.43·M + εy
effect_i = 0.83 + 0·X2 + 0·U + 0·Rf + 0.44·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.93 − 0)·U + 0·W + (0.53 − 0)·Rf + 0.27·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.45·C1 + -0.41·C2
Y0part and Ypre += 0.53·C1 + 0.51·C2
irrelevant covariates N1 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.46·(X1² − 1);  Y0part and Ypre += 0.79·(X1² − 1) + 0.79·X3·(X2 − 0.45)
```

## Description the tested model sees

Census microdata on men born across several decades, with schooling and weekly earnings. The data contain 1,500 rows.

`birth_year`, `black`, `state_income`, `parent_income`, `attendance_prev` and `books_home` were recorded at baseline, before `extra_year`. `born_q1` records whether the man was born in the first quarter of the year. `extra_year` was chosen by the men and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the man's ability, which was not recorded. `homework_hrs` comes from the follow-up survey. Apart from its effect on `extra_year`, `born_q1` has no effect on `log_wage`.



## Variables

| Column | Meaning |
|---|---|
| `birth_year` | year of birth, offset |
| `black` | black (1 = yes) |
| `state_income` | state income index |
| `parent_income` | parents' income, $1000s |
| `attendance_prev` | attendance rate the year before, % |
| `books_home` | books at home, tens |
| `born_q1` | born in the first quarter of the year (1 = yes) |
| `extra_year` | completed an extra year of school (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `log_wage` | weekly log wage, ×100 |

## Question

By how much does completing an extra year of school shift the 75th percentile of weekly log wage, comparing everyone receiving it with no one receiving it?

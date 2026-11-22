# n_CATE_05_full:  for CATE

**PASSED** verification after 1 attempt(s). Domain: insurance19. Archetype: xs. Generated deterministically by `idbench.det` (seed 3221570438, replicate 5); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CATE**: Conditional Average Treatment Effect (CATE) |
| Target strategies |  |
| Question | What is the average effect of being uninsured on emergency visits per 100 person-years among students? |
| Truth | 18.0152 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'manip', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 34 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 30.611 | 0.826 | 5.08 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 27.242 | 0.636 | 4.83 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | — | — | — |
| S18 IV with homogeneity | absent |  | — | — | — |
| S19 IV with full support | absent |  | — | — | — |
| S20 IV with no always-takers | absent |  | — | — | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | — | — | — |
| S29 Sharp RDD | violated | S29.1, S29.3 | 17.513 | 1.996 | 0.08 ⚠ close to truth |
| S30 Fuzzy RDD | absent |  | 42.395 | 4.762 | — |
| S31 Local randomization RDD | violated | S31.4 | 42.723 | 4.784 | 1.72 |
| S32 RDD with strong assumptions | absent |  | 17.513 | 1.996 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `uninsured` was chosen by the people involved; it depends on `income_k`, `student`, `insured_before`, `household_size` and whether `age_days` is at or above the cutoff 0.0, and on the person's underlying health risk. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 1.05} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The person's underlying health risk, which was not recorded, raises both the chance of `uninsured` and `ed_visits`; {P1} and {P2} measure it only with error. | `T index += 1.05·U ;  Y += 1.07·U` | {"t_u": 1.05, "bu": 1.07} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S29 Sharp RDD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S29.1 Treatment jumps from 0 to 1 at the cutoff | Testable | **yes** | Crossing the cutoff of `age_days` does not move treatment from 0 to 1: it only raises the chance of `uninsured`. | `t_e = 1.06` | {"t_mode": "index", "t_e": 1.06} | data |
| S29.2 Potential outcomes are continuous at the cutoff | Untestable | no | | | | |
| S29.3 No precise manipulation of the score | Untestable | **yes** | Units just below the cutoff where the person's underlying health risk, which was not recorded, was high got their `age_days` pushed just above it. | `if −0.4 < R < 0 and U > 0: R → −R/2 with probability 0.7` | {"manip": 0.7} | data + description |
| S29.4 No other treatment changes at the same cutoff | Untestable | no | | | | |
| S29.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S29.6 No interference between units | Untestable | no | | | | |

### S31 Local randomization RDD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S31.1 Treatment or its probability jumps at the cutoff | Testable | no | | | | |
| S31.2 Within a small window around the cutoff, treatment is as good as randomly assigned | Untestable | no | | | | |
| S31.3 Within the window, outcomes don't depend on the score, or the dependence is modeled correctly | Untestable | no | | | | |
| S31.4 No precise manipulation of the score | Untestable | **yes** | Units just below the cutoff where the person's underlying health risk, which was not recorded, was high got their `age_days` pushed just above it. | `if −0.4 < R < 0 and U > 0: R → −R/2 with probability 0.7` | {"manip": 0.7} | data + description |
| S31.5 No other treatment changes at the same cutoff | Untestable | no | | | | |
| S31.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S31.7 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All young adults come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `ed_visits` is recorded for the same young adults as `uninsured`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `uninsured` to `ed_visits` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `uninsured` from outside the young adult's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `uninsured` from outside the young adult's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `uninsured` from outside the young adult's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `uninsured` from outside the young adult's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `uninsured` from outside the young adult's own choice. |
| S30 Fuzzy RDD | Identifies a different estimand (LATE), not the one asked for. |
| S32 RDD with strong assumptions | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S34 DiD | `ed_visits` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per young adult and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `ed_visits` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are young adult-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are young adult-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are young adult-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `uninsured` to `ed_visits` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `uninsured` to `ed_visits` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `uninsured` to `ed_visits` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `uninsured` from outside the young adult's own choice. |
| S56 DiD mediation | No variable on the path from `uninsured` to `ed_visits` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- jump in P(T) at the cutoff (|R| < 0.25): 0.369
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 2.76

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1);  if −0.4 < R < 0 and U > 0: R → −R/2 with probability 0.7   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.24 + 0.72(0.6·X1 + X2 − 0.45) + 1.05·U + 0·s·Zc + 1.06(E − 0.5) + logistic > 0}
L = 0.58·T + 0.5·X1 + N(0,1)
M = 0.81·T + 0.4·X1 + 0·U + 0.56·W + 0.49·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.07·U + 0.58·W + 0.41·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.43·L + 0.46·M + εy
effect_i = 1 + 0.5·X2 + 0.47·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.07 − 0.59)·U + 0·W + (0.41 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.46·C1 + -0.45·C2
Y0part and Ypre += 0.56·C1 + 0.58·C2
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Hospital and survey records around the age at which young adults lose coverage through their parents' plans. The data contain 6,000 rows.

`income_k`, `student`, `chronic`, `insured_before`, `household_size`, `smoker` and `distance_km` were recorded at baseline, before `uninsured`. `age_days` counts days from the young adult's 19th birthday (0.0), the age at which coverage through parents' plans can end. `uninsured` was chosen by the young adults and the staff working with them; the choice took account of `income_k`, `student`, `insured_before`, `household_size` and whether `age_days` is at or above the cutoff 0.0. The choice also depended on the person's underlying health risk, which was not recorded. `satisfaction` was recorded at the follow-up, at the same time as `ed_visits`. Nothing else changes for young adults at the cutoff of `age_days`.

Units just below the cutoff where the person's underlying health risk, which was not recorded, was high got their `age_days` pushed just above it.

## Variables

| Column | Meaning |
|---|---|
| `income_k` | household income, $1000s |
| `student` | enrolled in school (1 = yes) |
| `chronic` | chronic-condition score |
| `insured_before` | insured in the year before (1 = yes) |
| `household_size` | household members |
| `smoker` | current smoker (1 = yes) |
| `distance_km` | km to the nearest clinic |
| `age_days` | age relative to the 19th birthday, days |
| `uninsured` | no health insurance (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `ed_visits` | emergency visits per 100 person-years |

## Question

What is the average effect of being uninsured on emergency visits per 100 person-years among students?

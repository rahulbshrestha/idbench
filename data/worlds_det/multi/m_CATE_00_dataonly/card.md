# m_CATE_00_dataonly: S1 + S7 for CATE

**PASSED** verification after 1 attempt(s). Domain: incarceration_vote. Archetype: xs. Generated deterministically by `idbench.det` (seed 2313325516, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CATE**: Conditional Average Treatment Effect (CATE) |
| Target strategies | **S1** Randomization, **S7** Backdoor adjustment |
| Question | What is the average effect of being sentenced to prison on turnout score among black defendants? |
| Truth | 31.1993 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 0 / 36 |

## Target

- **S1 Randomization**: estimate 31.872 (SE 1.461), z = 0.46. Every assumption holds.
- **S7 Backdoor adjustment**: estimate 32.049 (SE 1.001), z = 0.85. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | **target** |  | 31.872 | 1.461 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | **target** |  | 32.049 | 1.001 | — |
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
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All defendants come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `voted` is recorded for the same defendants as `incarcerated`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `incarcerated` to `voted` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `incarcerated` from outside the defendant's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `incarcerated` from outside the defendant's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `incarcerated` from outside the defendant's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `incarcerated` from outside the defendant's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `incarcerated` from outside the defendant's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `voted` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per defendant and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `voted` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are defendant-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are defendant-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are defendant-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `incarcerated` to `voted` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `incarcerated` to `voted` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `incarcerated` to `voted` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `incarcerated` from outside the defendant's own choice. |
| S56 DiD mediation | No variable on the path from `incarcerated` to `voted` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics


## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T ~ Bernoulli(0.47)
L = 0.51·T + 0.5·X1 + N(0,1)
M = 0.84·T + 0.4·X1 + 0·U + 0.64·W + 0.42·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.02·U + 0.62·W + 0.54·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.45·L + 0.58·M + εy
effect_i = 1.2 + 0.56·X2 + 0.56·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.02 − 0)·U + 0·W + (0.54 − 0)·Rf + 0.54·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.4·C1 + -0.39·C2 + 0.43·C3
Y0part and Ypre += 0.59·C1 + 0.49·C2 + 0.53·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Felony court records linked to voter files, with cases assigned to judges of differing harshness. The data contain 6,000 rows.

`age`, `black`, `prior`, `age_first_arrest`, `prior_arrests`, `employed_before`, `school_years`, `neighbourhood_crime` and `household_income` were recorded at baseline, before `incarcerated`. `incarcerated` was assigned by a computer-generated lottery. `police_contacts` was recorded at the follow-up, at the same time as `voted`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `prior` | prior convictions |
| `age_first_arrest` | age at first arrest |
| `prior_arrests` | prior arrests |
| `employed_before` | employed in the year before (1 = yes) |
| `school_years` | years of schooling |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `household_income` | household income, $1000s |
| `incarcerated` | sentenced to prison (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `voted` | turnout score |

## Question

What is the average effect of being sentenced to prison on turnout score among black defendants?

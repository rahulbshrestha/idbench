# hm_ATT_00_dataonly: S7 + S34 for ATT

**PASSED** verification after 1 attempt(s). Domain: paid_leave. Archetype: xs. Generated deterministically by `idbench.det` (seed 1279679683, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S7** Backdoor adjustment, **S34** DiD |
| Question | What is the average effect of coverage by the extended leave on months at home after the birth among the mothers who actually received it? |
| Truth | 5.6422 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'nojump', 'did': 'protected'} |
| Also hold (logically implied) | none |
| Violated / absent | 1 / 35 |

## Target

- **S7 Backdoor adjustment**: estimate 5.645 (SE 0.389), z = 0.01. Every assumption holds.
- **S34 DiD**: estimate 5.545 (SE 0.276), z = 0.35. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 8.358 | 0.417 | 2.17 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | **target** |  | 5.645 | 0.389 | — |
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
| S34 DiD | **target** |  | 5.545 | 0.276 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 5.545 | 0.276 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `extended` was chosen by the people involved; it depends on `age`, `married`, `rent_burden`, `moves`, `disabled` and `hh_income`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All mothers come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `months_home` is recorded for the same mothers as `extended`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `extended` to `months_home` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `extended` from outside the mother's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `extended` from outside the mother's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `extended` from outside the mother's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `extended` from outside the mother's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `extended` from outside the mother's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S35 Staggered DiD | There are two outcome measurements per mother and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are mother-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are mother-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are mother-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `extended` to `months_home` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `extended` to `months_home` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `extended` to `months_home` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `extended` from outside the mother's own choice. |
| S56 DiD mediation | No variable on the path from `extended` to `months_home` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- baseline outcome gap, treated minus untreated: 0.903

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.22 + 0.93(0.6·X1 + X2 − 0.45) + 0·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.71·T + 0.5·X1 + N(0,1)
M = 0.88·T + 0.4·X1 + 0·U + 0.405·W + 0.6·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.18·U + 0.61·W + 0.56·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.46·L + 0.6·M + εy
effect_i = 0.87 + 0.51·X2 + 0.52·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.18 − 0)·U + 0·W + (0.56 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.36·C1 + -0.42·C2 + 0.47·C3 + -0.35·C4
Y0part and Ypre += 0.55·C1 + 0.48·C2 + 0.45·C3 + 0.57·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.54·(X1² − 1);  Y0part and Ypre += 0.81·(X1² − 1) + 0.81·X3·(X2 − 0.45)
```

## Description the tested model sees

Labour-force survey records of mothers across provinces that extended job-protected leave at different times. The data contain 1,500 rows.

`age`, `married`, `school_years`, `rent_burden`, `moves`, `disabled`, `hh_income`, `benefit_months`, `children` and `single_parent` were recorded at baseline, before `extended`. `extended` was chosen by the mothers and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `home_prev` is the same outcome as `months_home`, measured once earlier; it was measured before `extended` began. `wellbeing` comes from the follow-up survey. Without `extended`, the change from `home_prev` to `months_home` would on average have been the same for mothers that took `extended` as for comparable mothers that did not.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `married` | married (1 = yes) |
| `school_years` | years of schooling |
| `rent_burden` | rent as share of income, % |
| `moves` | residential moves in the past 3 years |
| `disabled` | household member with a disability (1 = yes) |
| `hh_income` | household income, $1000s |
| `benefit_months` | months on benefits before baseline |
| `children` | number of children |
| `single_parent` | single parent (1 = yes) |
| `extended` | covered by the extended leave (1 = yes) |
| `home_prev` | months at home after an earlier birth |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `months_home` | months at home after the birth |

## Question

What is the average effect of coverage by the extended leave on months at home after the birth among the mothers who actually received it?

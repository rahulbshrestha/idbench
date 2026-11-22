# hs_S37_00_full: S37 for LATE

**PASSED** verification after 1 attempt(s). Domain: housing_vouchers. Archetype: xs. Generated deterministically by `idbench.det` (seed 1776824314, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **LATE**: Local Average Treatment Effect (LATE) |
| Target strategies | **S37** Fuzzy DiD |
| Question | What is the average effect of the higher payment standard on monthly rent among the rental rental units in zip codes in the expansion area who started the treatment (the higher payment standard) between the two measurements because take-up rose there? |
| Truth | 274.3562 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'manip', 'did': 'protected'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 35 |

## Target

- **S37 Fuzzy DiD**: estimate 247.512 (SE 29.006), z = 0.93. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 621.044 | 25.480 | 4.54 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 405.452 | 18.938 | 2.31 |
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
| S34 DiD | absent |  | 141.104 | 13.734 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | **target** |  | 247.512 | 29.006 | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 141.104 | 13.734 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `higher_std` was chosen by the people involved; uptake rose in one group (`expansion_zip`). | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "fuzzydid", "t_u": 0.465} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The rental unit's quality, which was not recorded, raises both the chance of `higher_std` and `rent`; {P1} and {P2} measure it only with error. | `T index += 0.465·U ;  Y += 0.88·U` | {"t_u": 0.465, "bu": 0.88} | description |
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
| S12 Transportability | All rental units come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `rent` is recorded for the same rental units as `higher_std`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `higher_std` to `rent` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `higher_std` from outside the rental rental unit's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `higher_std` from outside the rental rental unit's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `higher_std` from outside the rental rental unit's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `higher_std` from outside the rental rental unit's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `higher_std` from outside the rental rental unit's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per rental unit and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are rental unit-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are rental unit-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are rental unit-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `higher_std` to `rent` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `higher_std` to `rent` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `higher_std` to `rent` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `higher_std` from outside the rental rental unit's own choice. |
| S56 DiD mediation | No variable on the path from `higher_std` to `rent` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- baseline outcome gap, treated minus untreated: 2.384

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
Tpre = 1{idx0 − 1 > 0},  T = 1{idx0 − 1 + 2.39·G > 0},  idx0 = -0.16 + 0.73(0.6·X1 + X2 − 0.45) + 0.465·U + 0(E − 0.5) + logistic,  G ~ Bernoulli(0.5)
L = 0.54·T + 0.5·X1 + N(0,1)
M = 0.74·T + 0.4·X1 + 0·U + 0.29·W + 0.52·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.88·U + 0.73·W + 0.55·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0·L + 0·M + εy + 0.87·G + 0·G
effect_i = 1.06 + 0.62·X2 + 0.47·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.88 − 0.245)·U + 0·W + (0.55 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre + 0.87·G + effect_i·Tpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.34·C1 + -0.42·C2 + 0.43·C3 + -0.39·C4
Y0part and Ypre += 0.54·C1 + 0.6·C2 + 0.41·C3 + 0.41·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.47·(X1² − 1);  Y0part and Ypre += 0.89·(X1² − 1) + 0.89·X3·(X2 − 0.45)
```

## Description the tested model sees

Rental listings in a metro area where the voucher payment standard was raised in some zip codes. The data contain 1,500 rows.

`bedrooms`, `renovated`, `nbhd_idx`, `rent_burden`, `disabled`, `moves`, `single_parent`, `hh_income`, `benefit_months` and `children` were recorded at baseline, before `higher_std`. Some rental units already had `higher_std` at the first measurement (`voucher_before`). Between the two measurements, take-up rose sharply in one group of rental units (`expansion_zip` = 1) and little elsewhere. `rent_prev` is the same outcome as `rent`, measured once earlier; it was measured before `higher_std` began. `wellbeing` comes from the follow-up survey.



## Variables

| Column | Meaning |
|---|---|
| `bedrooms` | bedrooms |
| `renovated` | renovated recently (1 = yes) |
| `nbhd_idx` | neighbourhood quality index |
| `rent_burden` | rent as share of income, % |
| `disabled` | household member with a disability (1 = yes) |
| `moves` | residential moves in the past 3 years |
| `single_parent` | single parent (1 = yes) |
| `hh_income` | household income, $1000s |
| `benefit_months` | months on benefits before baseline |
| `children` | number of children |
| `higher_std` | higher payment standard applied (1 = yes) |
| `rent_prev` | monthly rent before |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `rent` | monthly rent, $ |
| `expansion_zip` | zip code in the expansion area (1 = yes) |
| `voucher_before` | rented to a voucher holder before (1 = yes) |

## Question

What is the average effect of the higher payment standard on monthly rent among the rental rental units in zip codes in the expansion area who started the treatment (the higher payment standard) between the two measurements because take-up rose there?

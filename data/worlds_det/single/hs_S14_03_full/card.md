# hs_S14_03_full: S14 for ATT

**PASSED** verification after 1 attempt(s). Domain: hivstatus. Archetype: xs. Generated deterministically by `idbench.det` (seed 2559869646, replicate 3); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S14** Front-door adjustment |
| Question | What is the average effect of collecting one's HIV test results on condoms bought at follow-up among the people who actually received it? |
| Truth | 0.5693 |
| Decoy violations picked (rotation) | {'iv': 'excl', 'rd': 'manip', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 33 |

## Target

- **S14 Front-door adjustment**: estimate 0.465 (SE 0.059), z = 1.75. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 3.009 | 0.228 | 3.57 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 0.769 | 0.163 | 0.41 (imprecise) |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | **target** |  | 0.465 | 0.059 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 3.262 | 0.964 | — |
| S18 IV with homogeneity | absent |  | 3.262 | 0.964 | — |
| S19 IV with full support | absent |  | 3.262 | 0.964 | — |
| S20 IV with no always-takers | violated | S20.4, S20.2 | 3.262 | 0.964 | 0.93 (imprecise) |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 4.458 | 1.928 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | violated | S34.3, S34.2 | 0.072 | 0.117 | 1.42 |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 0.072 | 0.117 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 1.838 | 0.242 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 0.403 | 0.153 | — |
| S51 Imai et al. sequential ignorability | absent |  | 0.327 | 0.138 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | -0.448 | 0.098 | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `learned_status` was chosen by the people involved; it depends on `age`, `male`, `n_meds`, `insured_before`, `distance_km`, `household_size` and `voucher`, and on the person's concern about sexual health. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.405} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The person's concern about sexual health, which was not recorded, raises both the chance of `learned_status` and `condoms`; {P1} and {P2} measure it only with error. | `T index += 0.405·U ;  Y += 0.89·U` | {"t_u": 0.405, "bu": 0.89} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S20 IV with no always-takers

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S20.1 Instrument affects treatment | Testable | no | | | | |
| S20.2 No treated units when the instrument is off | Testable | **yes** | Units without `voucher` can still get `learned_status` (always-takers exist). | `P(T=1 | Z=0) > 0` | {"t_mode": "index"} | data |
| S20.3 Instrument is as good as random | Untestable | no | | | | |
| S20.4 Exclusion: instrument affects the outcome only through treatment | Untestable | **yes** | `voucher` changes `condoms` directly, whether or not the person takes `learned_status`. | `Y += 0.305·Z` | {"y_z": 0.305} | description |
| S20.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S20.6 No interference between units | Untestable | no | | | | |

### S34 DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S34.1 Observed group composition is stable over time | Testable | no | | | | |
| S34.2 Parallel trends without treatment | Untestable | **yes** | `voucher` affects `condoms` but not `condoms_base`, and it also drives `learned_status`: the outcome changed differently for treated and untreated people. | `Y += 0.305·Z (not in Ypre)` | {"y_z": 0.305, "t_z": 1.25} | description |
| S34.3 No anticipation | Untestable | **yes** | `condoms_base` was measured after `learned_status` was known, and treated people had already responded. | `Ypre += 0.295·T` | {"ant": 0.295} | description |
| S34.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S34.5 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All people come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `condoms` is recorded for the same people as `learned_status`; there is no experimental sample with only short-term outcomes. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S35 Staggered DiD | There are two outcome measurements per person and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are person-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are person-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are person-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S55 IV mediation | No separate instrument for a mediator is recorded. |
| S56 DiD mediation | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 99.5
- P(T=1 | Z off): 0.303
- P(T=1 | Z on): 0.55
- effect of T on M (difference in means): 0.877
- baseline outcome gap, treated minus untreated: 1.67

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.18 + 0.75(0.6·X1 + X2 − 0.45) + 0.405·U + 1.25·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0·T + 0.5·X1 + N(0,1)
M = 0.69·T + 0.4·X1 + 0·U + 0·W + 0.49·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.89·U + 0.65·W + 0.6·Rf + 0.305·Zc + 0·E + 0·P1 + 0·Z2 + 0.44·L + 0.55·M + εy
effect_i = 0 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.89 − 0)·U + 0·W + (0.6 − 0)·Rf + 0.295·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.36·C1 + -0.4·C2 + 0.37·C3 + -0.44·C4
Y0part and Ypre += 0.51·C1 + 0.59·C2 + 0.58·C3 + 0.46·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.59·(X1² − 1);  Y0part and Ypre += 0.73·(X1² − 1) + 0.73·X3·(X2 − 0.45)
```

## Description the tested model sees

A door-to-door HIV testing campaign in rural districts that offered small cash vouchers for collecting results. The data contain 1,500 rows.

`age`, `male`, `school_years`, `n_meds`, `insured_before`, `distance_km`, `household_size`, `smoker`, `sbp` and `bmi` were recorded at baseline, before `learned_status`. `learned_status` was chosen by the people and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the person's concern about sexual health, which was not recorded. `condoms_base` is the same outcome as `condoms`, measured once earlier; people learned their `learned_status` status before it was measured. `counselling_min` and `knowledge` were measured after `learned_status` began and before `condoms`. `satisfaction` comes from the follow-up survey. No person is less likely to take `learned_status` because of `voucher`. `learned_status` has the same effect on `condoms` for every person. `learned_status` affects `condoms` only through `knowledge`. Nothing unrecorded affects both `knowledge` and `condoms`.

`condoms_base` was measured after `learned_status` was known, and treated people had already responded. `voucher` changes `condoms` directly, whether or not the person takes `learned_status`. `voucher` affects `condoms` but not `condoms_base`, and it also drives `learned_status`: the outcome changed differently for treated and untreated people.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `school_years` | years of schooling |
| `n_meds` | regular medications |
| `insured_before` | insured in the year before (1 = yes) |
| `distance_km` | km to the nearest clinic |
| `household_size` | household members |
| `smoker` | current smoker (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `bmi` | body-mass index |
| `voucher` | received a cash voucher for collecting results (1 = yes) |
| `learned_status` | collected HIV test results (1 = yes) |
| `counselling_min` | counselling minutes received |
| `knowledge` | HIV-prevention knowledge score |
| `condoms_base` | condoms bought at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `condoms` | condoms bought at follow-up |

## Question

What is the average effect of collecting one's HIV test results on condoms bought at follow-up among the people who actually received it?

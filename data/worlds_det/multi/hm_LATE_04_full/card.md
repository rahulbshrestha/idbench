# hm_LATE_04_full: S16 + S30 for LATE

**PASSED** verification after 1 attempt(s). Domain: oregon. Archetype: xs. Generated deterministically by `idbench.det` (seed 3212052320, replicate 4); no language model was used.

| Field | Value |
|---|---|
| Estimand | **LATE**: Local Average Treatment Effect (LATE) |
| Target strategies | **S16** IV, **S30** Fuzzy RDD |
| Question | What is the average effect of enrolment in public insurance on self-rated health score at 12 months among the adults at the threshold value 0.0 of the income below the eligibility line who would receive the treatment (enrolment in public insurance) if they were above the threshold, and would not receive it otherwise? |
| Truth | 20.2442 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'protected', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 34 |

## Target

- **S16 IV**: estimate 30.963 (SE 8.475), z = 1.26. Every assumption holds.
- **S30 Fuzzy RDD**: estimate 17.574 (SE 10.442), z = 0.26. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 37.472 | 1.678 | 3.42 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 25.295 | 1.216 | 1.38 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | **target** |  | 30.963 | 8.475 | — |
| S18 IV with homogeneity | absent |  | 30.963 | 8.475 | — |
| S19 IV with full support | absent |  | 30.963 | 8.475 | — |
| S20 IV with no always-takers | absent |  | 30.963 | 8.475 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 35.967 | 10.475 | — |
| S29 Sharp RDD | absent |  | 7.942 | 4.403 | — |
| S30 Fuzzy RDD | **target** |  | 17.574 | 10.442 | — |
| S31 Local randomization RDD | absent |  | 31.223 | 10.194 | — |
| S32 RDD with strong assumptions | absent |  | 7.942 | 4.403 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `medicaid` was chosen by the people involved; it depends on `age`, `female`, `household_size`, `bmi`, `sbp`, `insured_before`, `lottery_win` and whether `income_gap` is at or above the cutoff 0.0, and on the person's underlying health. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.525} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The person's underlying health, which was not recorded, raises both the chance of `medicaid` and `health_12m`; {P1} and {P2} measure it only with error. | `T index += 0.525·U ;  Y += 0.98·U` | {"t_u": 0.525, "bu": 0.98} | description |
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
| S12 Transportability | All adults come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `health_12m` is recorded for the same adults as `medicaid`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `medicaid` to `health_12m` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | Identifies a different estimand (CATE), not the one asked for. |
| S31 Local randomization RDD | Identifies a different estimand (CATE), not the one asked for. |
| S32 RDD with strong assumptions | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S34 DiD | `health_12m` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per adult and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `health_12m` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are adult-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are adult-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are adult-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `medicaid` to `health_12m` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `medicaid` to `health_12m` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `medicaid` to `health_12m` is recorded. |
| S55 IV mediation | No variable on the path from `medicaid` to `health_12m` is recorded. |
| S56 DiD mediation | No variable on the path from `medicaid` to `health_12m` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 58.3
- P(T=1 | Z off): 0.351
- P(T=1 | Z on): 0.544
- jump in P(T) at the cutoff (|R| < 0.25): 0.434
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 0.91

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.23 + 0.82(0.6·X1 + X2 − 0.45) + 0.525·U + 1.34·s·Zc + 2.57(E − 0.5) + logistic > 0}
L = 0.6·T + 0.5·X1 + N(0,1)
M = 0.91·T + 0.4·X1 + 0·U + 0.28·W + 0.58·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.98·U + 0.73·W + 0.49·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.44·L + 0.44·M + εy
effect_i = 0.94 + 0.54·X2 + 0.47·U + 0.46·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.98 − 0.33)·U + 0·W + (0.49 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.44·C1 + -0.4·C2 + 0.36·C3 + -0.38·C4
Y0part and Ypre += 0.44·C1 + 0.52·C2 + 0.54·C3 + 0.57·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.5·(X1² − 1);  Y0part and Ypre += 0.64·(X1² − 1) + 0.64·X3·(X2 − 0.45)
```

## Description the tested model sees

Survey and administrative records from a state lottery that offered public health insurance to low-income uninsured adults. The data contain 1,500 rows.

`age`, `female`, `income_fpl`, `household_size`, `bmi`, `sbp`, `insured_before`, `n_meds`, `distance_km` and `smoker` were recorded at baseline, before `medicaid`. `income_gap` measures how far the adult's income was below the programme's eligibility line, which sits at 0.0. `lottery_win` records whether the adult was selected in the coverage lottery. It was determined by chance. `medicaid` was chosen by the adults and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the person's underlying health, which was not recorded. `satisfaction` comes from the follow-up survey. Apart from its effect on `medicaid`, `lottery_win` has no effect on `health_12m`. No adult is less likely to take `medicaid` because of `lottery_win`. Nothing else changes for adults at the cutoff of `income_gap`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income_fpl` | household income, % of the poverty line |
| `household_size` | household members |
| `bmi` | body-mass index |
| `sbp` | systolic blood pressure, mmHg |
| `insured_before` | insured in the year before (1 = yes) |
| `n_meds` | regular medications |
| `distance_km` | km to the nearest clinic |
| `smoker` | current smoker (1 = yes) |
| `income_gap` | income below the eligibility line, % of the poverty line |
| `lottery_win` | selected in the coverage lottery (1 = yes) |
| `medicaid` | enrolled in public insurance (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_12m` | self-rated health score at 12 months |

## Question

What is the average effect of enrolment in public insurance on self-rated health score at 12 months among the adults at the threshold value 0.0 of the income below the eligibility line who would receive the treatment (enrolment in public insurance) if they were above the threshold, and would not receive it otherwise?

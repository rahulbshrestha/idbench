# s_S7_07_full: S7 for QTE

**PASSED** verification after 1 attempt(s). Domain: oregon. Archetype: xs. Generated deterministically by `idbench.det` (seed 2942312600, replicate 7); no language model was used.

| Field | Value |
|---|---|
| Estimand | **QTE**: Quantile Treatment Effect (QTE) |
| Target strategies | **S7** Backdoor adjustment |
| Question | By how much does enrolment in public insurance shift the 75th percentile of self-rated health score at 12 months, comparing everyone receiving it with no one receiving it? |
| Truth | 23.6845 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'other', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 35 |

## Target

- **S7 Backdoor adjustment**: estimate 24.304 (SE 0.914), z = 0.68. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 34.919 | 1.077 | 3.48 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | **target** |  | 24.304 | 0.914 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 68.984 | 383.244 | — |
| S18 IV with homogeneity | absent |  | 68.984 | 383.244 | — |
| S19 IV with full support | absent |  | 68.984 | 383.244 | — |
| S20 IV with no always-takers | absent |  | 68.984 | 383.244 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | violated | S24.1, S24.4 | 0.572 | 33.626 | 0.23 (imprecise) |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `medicaid` was chosen by the people involved; it depends on `age`, `female`, `bmi`, `insured_before` and `sbp`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S24 IV quantile regression

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S24.1 Instrument affects treatment | Testable | **yes** | `lottery_win` does not change who gets `medicaid`: `medicaid` was chosen by the people involved; it depends on `age`, `female`, `bmi`, `insured_before` and `sbp`. | `no Z term in the treatment equation` | {"t_mode": "index", "t_z": 0.0} | data |
| S24.2 Instrument is as good as random | Untestable | no | | | | |
| S24.3 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S24.4 Rank similarity: a unit's rank in the outcome distribution is similar under treatment and control | Untestable | **yes** | The adults who select into `medicaid` gain a different amount from it (the gain varies with `female`, which also drives take-up), so a adult's rank in the outcome distribution shifts with treatment. | `effect_i = … + 0.69·X2 + 0.42·U` | {"tau_u": 0.42, "tau_x2": 0.69, "t_u": 0.0} | description |
| S24.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S24.6 No interference between units | Untestable | no | | | | |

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
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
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

- first_stage_F (Z on T): 0.0
- P(T=1 | Z off): 0.427
- P(T=1 | Z on): 0.429

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.18 + 0.77(0.6·X1 + X2 − 0.45) + 0·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.68·T + 0.5·X1 + N(0,1)
M = 0.94·T + 0.4·X1 + 0·U + 0.74·W + 0.47·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.98·U + 0.76·W + 0.42·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.59·L + 0.43·M + εy
effect_i = 0.96 + 0.69·X2 + 0.42·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.98 − 0)·U + 0·W + (0.42 − 0)·Rf + 0.6·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.44·C1 + -0.42·C2 + 0.33·C3
Y0part and Ypre += 0.43·C1 + 0.53·C2 + 0.41·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Survey and administrative records from a state lottery that offered public health insurance to low-income uninsured adults. The data contain 6,000 rows.

`age`, `female`, `income_fpl`, `bmi`, `insured_before`, `sbp`, `smoker`, `household_size` and `n_meds` were recorded at baseline, before `medicaid`. `lottery_win` records whether the adult was selected in the coverage lottery. It was determined by chance. `medicaid` was chosen by the adults and the staff working with them; the choice took account of `age`, `female`, `bmi`, `insured_before` and `sbp`. Nothing else entered the choice. `satisfaction` was recorded at the follow-up, at the same time as `health_12m`. Apart from its effect on `medicaid`, `lottery_win` has no effect on `health_12m`. No adult is less likely to take `medicaid` because of `lottery_win`.

The adults who select into `medicaid` gain a different amount from it (the gain varies with `female`, which also drives take-up), so a adult's rank in the outcome distribution shifts with treatment.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income_fpl` | household income, % of the poverty line |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `smoker` | current smoker (1 = yes) |
| `household_size` | household members |
| `n_meds` | regular medications |
| `lottery_win` | selected in the coverage lottery (1 = yes) |
| `medicaid` | enrolled in public insurance (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_12m` | self-rated health score at 12 months |

## Question

By how much does enrolment in public insurance shift the 75th percentile of self-rated health score at 12 months, comparing everyone receiving it with no one receiving it?

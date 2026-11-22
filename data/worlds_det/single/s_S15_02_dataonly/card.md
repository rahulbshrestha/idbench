# s_S15_02_dataonly: S15 for CATE

**PASSED** verification after 1 attempt(s). Domain: springs. Archetype: xs. Generated deterministically by `idbench.det` (seed 868171078, replicate 2); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CATE**: Conditional Average Treatment Effect (CATE) |
| Target strategies | **S15** Proximal inference |
| Question | What is the average effect of drawing water mainly from the protected spring on child diarrhoea days in the past month among female-headed households? |
| Truth | 3.7223 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'other', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 35 |

## Target

- **S15 Proximal inference**: estimate 3.778 (SE 0.142), z = 0.39. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 5.573 | 0.149 | 4.14 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 4.072 | 0.119 | 0.98 (imprecise) |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | **target** |  | 3.778 | 0.142 | — |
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

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `uses_spring` was chosen by the people involved; it depends on `hh_size`, `female_head`, `household_size`, `distance_km`, `bmi` and `insured_before`, and on the household's hygiene practices. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 1.05} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The household's hygiene practices, which was not recorded, raises both the chance of `uses_spring` and `diarrhea_days`; `hygiene_v1` and `hygiene_v2` measure it only with error. | `T index += 1.05·U ;  Y += 0.85·U` | {"t_u": 1.05, "bu": 0.85} | description |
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
| S12 Transportability | All households come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `diarrhea_days` is recorded for the same households as `uses_spring`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `uses_spring` from outside the household's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `uses_spring` from outside the household's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `uses_spring` from outside the household's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `uses_spring` from outside the household's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `uses_spring` from outside the household's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `diarrhea_days` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per household and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `diarrhea_days` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are household-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `uses_spring` from outside the household's own choice. |
| S56 DiD mediation | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- corr(P1, T): 0.303

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.18 + 0.77(0.6·X1 + X2 − 0.45) + 1.05·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.63·T + 0.5·X1 + N(0,1)
M = 0.9·T + 0.4·X1 + 0·U + 0.73·W + 0.47·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.85·U + 0.68·W + 0.51·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.52·L + 0.53·M + εy
effect_i = 0.93 + 0.59·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.85 − 0.52)·U + 0·W + (0.51 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.45·C1 + -0.45·C2 + 0.46·C3 + -0.48·C4
Y0part and Ypre += 0.48·C1 + 0.43·C2 + 0.5·C3 + 0.5·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A rural water programme that protected natural springs in some areas and tracked household water use and child health. The data contain 6,000 rows.

`hh_size`, `female_head`, `ecoli_base`, `household_size`, `distance_km`, `bmi`, `insured_before`, `smoker`, `sbp` and `n_meds` were recorded at baseline, before `uses_spring`. `hygiene_v1` and `hygiene_v2` are two separate, imperfect measurements of the household's hygiene practices, which itself is not recorded. `uses_spring` was chosen by the households and the staff working with them; the choice took account of `hh_size`, `female_head`, `household_size`, `distance_km`, `bmi` and `insured_before`. The choice also depended on the household's hygiene practices, which was not recorded. `satisfaction` was recorded at the follow-up, at the same time as `diarrhea_days`. `hygiene_v1` and `hygiene_v2` have no effect on `diarrhea_days` themselves.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed household (1 = yes) |
| `ecoli_base` | E. coli at the home water source, log |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `smoker` | current smoker (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `n_meds` | regular medications |
| `hygiene_v1` | enumerator hygiene rating, visit 1 |
| `hygiene_v2` | enumerator hygiene rating, visit 2 |
| `uses_spring` | collects water mainly from the protected spring (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `diarrhea_days` | child diarrhoea days in the past month |

## Question

What is the average effect of drawing water mainly from the protected spring on child diarrhoea days in the past month among female-headed households?

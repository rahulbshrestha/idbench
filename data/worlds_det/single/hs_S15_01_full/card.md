# hs_S15_01_full: S15 for ATT

**PASSED** verification after 1 attempt(s). Domain: springs. Archetype: xs. Generated deterministically by `idbench.det` (seed 3458630791, replicate 1); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S15** Proximal inference |
| Question | What is the average effect of drawing water mainly from the protected spring on child diarrhoea days in the past month among the households who actually received it? |
| Truth | 3.0070 |
| Decoy violations picked (rotation) | {'iv': 'conf', 'rd': 'nojump', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 33 |

## Target

- **S15 Proximal inference**: estimate 3.322 (SE 0.186), z = 1.70. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 5.653 | 0.225 | 3.92 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 3.390 | 0.204 | 0.62 (imprecise) |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | **target** |  | 3.322 | 0.186 | — |
| S16 IV | absent |  | 3.841 | 0.698 | — |
| S18 IV with homogeneity | absent |  | 3.841 | 0.698 | — |
| S19 IV with full support | absent |  | 3.841 | 0.698 | — |
| S20 IV with no always-takers | violated | S20.3, S20.2 | 3.841 | 0.698 | 0.40 (imprecise) |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 4.861 | 1.074 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | violated | S34.3 | 2.706 | 0.173 | 0.58 (imprecise) |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 2.706 | 0.173 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `uses_spring` was chosen by the people involved; it depends on `hh_size`, `female_head`, `smoker`, `n_meds`, `distance_km`, `insured_before` and `area_protected`, and on the household's hygiene practices. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.41} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The household's hygiene practices, which was not recorded, raises both the chance of `uses_spring` and `diarrhea_days`; `hygiene_v1` and `hygiene_v2` measure it only with error. | `T index += 0.41·U ;  Y += 0.88·U` | {"t_u": 0.41, "bu": 0.88} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S20 IV with no always-takers

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S20.1 Instrument affects treatment | Testable | no | | | | |
| S20.2 No treated units when the instrument is off | Testable | **yes** | Units without `area_protected` can still get `uses_spring` (always-takers exist). | `P(T=1 | Z=0) > 0` | {"t_mode": "index"} | data |
| S20.3 Instrument is as good as random | Untestable | **yes** | `area_protected` was not handed out at random: households where the household's hygiene practices, which was not recorded, is higher were more likely to get it, and the household's hygiene practices also raises `diarrhea_days`. | `P(Z=1) = σ(0.46·U)` | {"z_u": 0.46, "bu": 0.88} | description |
| S20.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S20.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S20.6 No interference between units | Untestable | no | | | | |

### S34 DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S34.1 Observed group composition is stable over time | Testable | no | | | | |
| S34.2 Parallel trends without treatment | Untestable | no | | | | |
| S34.3 No anticipation | Untestable | **yes** | `diarrhea_base` was measured after `uses_spring` was known, and treated households had already responded. | `Ypre += 0.36·T` | {"ant": 0.36} | description |
| S34.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S34.5 No interference between units | Untestable | no | | | | |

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
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S35 Staggered DiD | There are two outcome measurements per household and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are household-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S55 IV mediation | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S56 DiD mediation | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 190.1
- P(T=1 | Z off): 0.292
- P(T=1 | Z on): 0.626
- corr(P1, T): 0.224
- baseline outcome gap, treated minus untreated: 1.788

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0.46·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.24 + 0.72(0.6·X1 + X2 − 0.45) + 0.41·U + 1.54·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.59·T + 0.5·X1 + N(0,1)
M = 0.88·T + 0.4·X1 + 0·U + 0.395·W + 0.44·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.88·U + 0.59·W + 0.45·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.55·L + 0.42·M + εy
effect_i = 0.9 + 0.58·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.88 − 0)·U + 0·W + (0.45 − 0)·Rf + 0.36·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.39·C1 + -0.38·C2 + 0.42·C3 + -0.35·C4
Y0part and Ypre += 0.41·C1 + 0.53·C2 + 0.45·C3 + 0.55·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.51·(X1² − 1);  Y0part and Ypre += 0.82·(X1² − 1) + 0.82·X3·(X2 − 0.45)
```

## Description the tested model sees

A rural water programme that protected natural springs in some areas and tracked household water use and child health. The data contain 1,500 rows.

`hh_size`, `female_head`, `ecoli_base`, `smoker`, `n_meds`, `distance_km`, `insured_before`, `sbp`, `bmi` and `household_size` were recorded at baseline, before `uses_spring`. `hygiene_v1` and `hygiene_v2` are two separate, imperfect measurements of the household's hygiene practices, which itself is not recorded. `area_protected` records whether the spring nearest the household was among those protected. `uses_spring` was chosen by the households and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the household's hygiene practices, which was not recorded. `diarrhea_base` is the same outcome as `diarrhea_days`, measured once earlier; households learned their `uses_spring` status before it was measured. `satisfaction` comes from the follow-up survey. Apart from its effect on `uses_spring`, `area_protected` has no effect on `diarrhea_days`. No household is less likely to take `uses_spring` because of `area_protected`. Without `uses_spring`, the change from `diarrhea_base` to `diarrhea_days` would on average have been the same for households that took `uses_spring` as for comparable households that did not. `hygiene_v1` and `hygiene_v2` have no effect on `diarrhea_days` themselves.

`area_protected` was not handed out at random: households where the household's hygiene practices, which was not recorded, is higher were more likely to get it, and the household's hygiene practices also raises `diarrhea_days`. `diarrhea_base` was measured after `uses_spring` was known, and treated households had already responded.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed household (1 = yes) |
| `ecoli_base` | E. coli at the home water source, log |
| `smoker` | current smoker (1 = yes) |
| `n_meds` | regular medications |
| `distance_km` | km to the nearest clinic |
| `insured_before` | insured in the year before (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `bmi` | body-mass index |
| `household_size` | household members |
| `hygiene_v1` | enumerator hygiene rating, visit 1 |
| `hygiene_v2` | enumerator hygiene rating, visit 2 |
| `area_protected` | the spring in the household's area was protected (1 = yes) |
| `uses_spring` | collects water mainly from the protected spring (1 = yes) |
| `diarrhea_base` | child diarrhoea days at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `diarrhea_days` | child diarrhoea days in the past month |

## Question

What is the average effect of drawing water mainly from the protected spring on child diarrhoea days in the past month among the households who actually received it?

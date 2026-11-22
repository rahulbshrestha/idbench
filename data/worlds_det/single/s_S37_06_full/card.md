# s_S37_06_full: S37 for LATE

**PASSED** verification after 1 attempt(s). Domain: microcredit. Archetype: xs. Generated deterministically by `idbench.det` (seed 3826999988, replicate 6); no language model was used.

| Field | Value |
|---|---|
| Estimand | **LATE**: Local Average Treatment Effect (LATE) |
| Target strategies | **S37** Fuzzy DiD |
| Question | What is the average effect of taking a microloan on business profits among the households in areas where a branch opened between the survey rounds who started the treatment (taking a microloan) between the two measurements because take-up rose there? |
| Truth | 1213.6461 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'manip', 'did': 'protected'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 34 |

## Target

- **S37 Fuzzy DiD**: estimate 1176.348 (SE 73.345), z = 0.51. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 2495.513 | 44.840 | 9.53 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 2132.429 | 39.449 | 7.76 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | violated | S16.1 | -264.448 | 13883.792 | 0.04 (imprecise) |
| S18 IV with homogeneity | absent |  | -264.448 | 13883.792 | — |
| S19 IV with full support | absent |  | -264.448 | 13883.792 | — |
| S20 IV with no always-takers | absent |  | -264.448 | 13883.792 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 1110.128 | 1698.785 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 811.436 | 31.499 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | **target** |  | 1176.348 | 73.345 | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 811.436 | 31.499 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `borrowed` was chosen by the people involved; uptake rose in one group (`new_branch`). | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "fuzzydid", "t_u": 0.77} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The household's entrepreneurship, which was not recorded, raises both the chance of `borrowed` and `profits`; {P1} and {P2} measure it only with error. | `T index += 0.77·U ;  Y += 1.14·U` | {"t_u": 0.77, "bu": 1.14} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S16 IV

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S16.1 Instrument affects treatment | Testable | **yes** | `branch_area` does not change who gets `borrowed`: `borrowed` was chosen by the people involved; uptake rose in one group (`new_branch`). | `no Z term in the treatment equation` | {"t_mode": "fuzzydid", "t_z": 1.32} | data |
| S16.2 Instrument is as good as random | Untestable | no | | | | |
| S16.3 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S16.4 Monotonicity: no defiers | Untestable | no | | | | |
| S16.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S16.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All households come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `profits` is recorded for the same households as `borrowed`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `borrowed` to `profits` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per household and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are household-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `borrowed` to `profits` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `borrowed` to `profits` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `borrowed` to `profits` is recorded. |
| S55 IV mediation | No variable on the path from `borrowed` to `profits` is recorded. |
| S56 DiD mediation | No variable on the path from `borrowed` to `profits` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 1.1
- P(T=1 | Z off): 0.472
- P(T=1 | Z on): 0.485
- baseline outcome gap, treated minus untreated: 2.133

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
Tpre = 1{idx0 − 1 > 0},  T = 1{idx0 − 1 + 2.15·G > 0},  idx0 = -0.19 + 0.8(0.6·X1 + X2 − 0.45) + 0.77·U + 0(E − 0.5) + logistic,  G ~ Bernoulli(0.5)
L = 0.57·T + 0.5·X1 + N(0,1)
M = 0.79·T + 0.4·X1 + 0·U + 0.82·W + 0.55·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.14·U + 0.65·W + 0.49·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0·L + 0·M + εy + 0.86·G + 0·G
effect_i = 1.18 + 0.71·X2 + 0.51·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.14 − 0.59)·U + 0·W + (0.49 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre + 0.86·G + effect_i·Tpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.36·C1 + -0.41·C2 + 0.41·C3
Y0part and Ypre += 0.51·C1 + 0.46·C2 + 0.57·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Household surveys in urban neighbourhoods where a microlender opened branches. The data contain 6,000 rows.

`hh_size`, `female_head`, `assets`, `mobile_phone`, `roof_metal`, `livestock`, `hh_members`, `land_acres` and `head_school` were recorded at baseline, before `borrowed`. `branch_area` records whether the household's neighbourhood was chosen for a new branch. It was determined by chance. Some households already had `borrowed` at the first measurement (`loan_before`). Between the two measurements, take-up rose sharply in one group of households (`new_branch` = 1) and little elsewhere. `profit_prev` is the same outcome as `profits`, measured once earlier; it was measured before `borrowed` began. `savings_followup` was recorded at the follow-up, at the same time as `profits`. Apart from its effect on `borrowed`, `branch_area` has no effect on `profits`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `assets` | assets index |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `roof_metal` | metal roof (1 = yes) |
| `livestock` | livestock units |
| `hh_members` | household members |
| `land_acres` | land owned, acres |
| `head_school` | years of schooling of the household head |
| `branch_area` | neighbourhood got a branch (1 = yes) |
| `borrowed` | took a microloan (1 = yes) |
| `profit_prev` | business profits at the first round |
| `savings_followup` | savings at follow-up, $10s |
| `profits` | business profits, per month |
| `new_branch` | area where a branch opened between survey rounds (1 = yes) |
| `loan_before` | had a microloan at the first round (1 = yes) |

## Question

What is the average effect of taking a microloan on business profits among the households in areas where a branch opened between the survey rounds who started the treatment (taking a microloan) between the two measurements because take-up rose there?

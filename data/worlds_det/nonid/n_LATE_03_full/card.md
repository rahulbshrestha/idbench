# n_LATE_03_full:  for LATE

**PASSED** verification after 1 attempt(s). Domain: minimal_persuasion. Archetype: xs. Generated deterministically by `idbench.det` (seed 3744372314, replicate 3); no language model was used.

| Field | Value |
|---|---|
| Estimand | **LATE**: Local Average Treatment Effect (LATE) |
| Target strategies |  |
| Question | What is the average effect of being contacted by a canvasser on support for the candidate among the voters who would receive the treatment (being contacted by a canvasser) if their household is assigned a canvassing visit, and would not receive it otherwise? |
| Truth | 45.2365 |
| Decoy violations picked (rotation) | {'iv': 'excl', 'rd': 'manip', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 35 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 73.154 | 1.361 | 6.84 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 60.137 | 1.213 | 4.09 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | violated | S16.3 | 99.762 | 6.795 | 2.67 |
| S18 IV with homogeneity | absent |  | 99.762 | 6.795 | — |
| S19 IV with full support | absent |  | 99.762 | 6.795 | — |
| S20 IV with no always-takers | absent |  | 99.762 | 6.795 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 103.562 | 10.005 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `contacted` was chosen by the people involved; it depends on `age`, `woman`, `union_hh`, `party_id`, `registered_years`, `homeowner` and `assigned`, and on the voter's political interest. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.88} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The voter's political interest, which was not recorded, raises both the chance of `contacted` and `support`; {P1} and {P2} measure it only with error. | `T index += 0.88·U ;  Y += 0.83·U` | {"t_u": 0.88, "bu": 0.83} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S16 IV

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S16.1 Instrument affects treatment | Testable | no | | | | |
| S16.2 Instrument is as good as random | Untestable | no | | | | |
| S16.3 Exclusion: instrument affects the outcome only through treatment | Untestable | **yes** | `assigned` changes `support` directly, whether or not the voter takes `contacted`. | `Y += 0.62·Z` | {"y_z": 0.62} | description |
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
| S12 Transportability | All voters come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `support` is recorded for the same voters as `contacted`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `contacted` to `support` is recorded. |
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
| S34 DiD | `support` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per voter and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `support` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are voter-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are voter-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are voter-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `contacted` to `support` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `contacted` to `support` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `contacted` to `support` is recorded. |
| S55 IV mediation | No variable on the path from `contacted` to `support` is recorded. |
| S56 DiD mediation | No variable on the path from `contacted` to `support` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 350.0
- P(T=1 | Z off): 0.357
- P(T=1 | Z on): 0.592

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.19 + 0.8(0.6·X1 + X2 − 0.45) + 0.88·U + 1.2·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.67·T + 0.5·X1 + N(0,1)
M = 0.73·T + 0.4·X1 + 0·U + 0.82·W + 0.43·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.83·U + 0.77·W + 0.5·Rf + 0.62·Zc + 0·E + 0·P1 + 0·Z2 + 0.41·L + 0.5·M + εy
effect_i = 1.13 + 0.71·X2 + 0.57·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.83 − 0.59)·U + 0·W + (0.5 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.41·C1 + -0.41·C2 + 0.43·C3 + -0.41·C4
Y0part and Ypre += 0.42·C1 + 0.5·C2 + 0.58·C3 + 0.53·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A field experiment in which campaign volunteers knocked on doors before a general election. The data contain 6,000 rows.

`age`, `woman`, `past_turnout`, `union_hh`, `party_id`, `registered_years`, `homeowner`, `precinct_density`, `news_days` and `church` were recorded at baseline, before `contacted`. `assigned` records whether the voter's household was assigned a canvassing visit. It was determined by chance. `contacted` was chosen by the voters and the staff working with them; the choice took account of `age`, `woman`, `union_hh`, `party_id`, `registered_years`, `homeowner` and `assigned`. The choice also depended on the voter's political interest, which was not recorded. `interest_followup` was recorded at the follow-up, at the same time as `support`. No voter is less likely to take `contacted` because of `assigned`.

`assigned` changes `support` directly, whether or not the voter takes `contacted`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `woman` | woman (1 = yes) |
| `past_turnout` | elections voted in out of four |
| `union_hh` | union household (1 = yes) |
| `party_id` | party identification, 1–7 |
| `registered_years` | years registered to vote |
| `homeowner` | owns a home (1 = yes) |
| `precinct_density` | precinct population density, log |
| `news_days` | days a week following the news |
| `church` | attends religious services weekly (1 = yes) |
| `assigned` | assigned a canvassing visit (1 = yes) |
| `contacted` | spoke with a canvasser (1 = yes) |
| `interest_followup` | political interest at follow-up, 1–4 |
| `support` | support for the candidate, 0–100 |

## Question

What is the average effect of being contacted by a canvasser on support for the candidate among the voters who would receive the treatment (being contacted by a canvasser) if their household is assigned a canvassing visit, and would not receive it otherwise?

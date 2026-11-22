# hs_S30_02_full: S30 for LATE

**PASSED** verification after 1 attempt(s). Domain: disasters_vote. Archetype: xs. Generated deterministically by `idbench.det` (seed 439449199, replicate 2); no language model was used.

| Field | Value |
|---|---|
| Estimand | **LATE**: Local Average Treatment Effect (LATE) |
| Target strategies | **S30** Fuzzy RDD |
| Question | What is the average effect of a federal disaster declaration on incumbent party's share among the counties at the threshold value 0.00 of the assessed damage per capita who would receive the treatment (a federal disaster declaration) if they were above the threshold, and would not receive it otherwise? |
| Truth | 14.9332 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'protected', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 35 |

## Target

- **S30 Fuzzy RDD**: estimate 1.850 (SE 11.469), z = 1.14. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 32.381 | 1.188 | 4.89 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 18.110 | 0.989 | 1.07 |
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
| S29 Sharp RDD | absent |  | 0.271 | 4.026 | — |
| S30 Fuzzy RDD | **target** |  | 1.850 | 11.469 | — |
| S31 Local randomization RDD | absent |  | 5.420 | 10.292 | — |
| S32 RDD with strong assumptions | absent |  | 0.271 | 4.026 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `declared` was chosen by the people involved; it depends on `pop_k`, `swing`, `news_trust`, `ideology`, `contact_score`, `religious` and whether `damage_idx` is at or above the cutoff 0.00, and on the county's partisanship. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.4} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The county's partisanship, which was not recorded, raises both the chance of `declared` and `inc_share`; {P1} and {P2} measure it only with error. | `T index += 0.4·U ;  Y += 1.07·U` | {"t_u": 0.4, "bu": 1.07} | description |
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
| S12 Transportability | All counties come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `inc_share` is recorded for the same counties as `declared`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `declared` to `inc_share` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `declared` from outside the county's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `declared` from outside the county's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `declared` from outside the county's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `declared` from outside the county's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `declared` from outside the county's own choice. |
| S29 Sharp RDD | Identifies a different estimand (CATE), not the one asked for. |
| S31 Local randomization RDD | Identifies a different estimand (CATE), not the one asked for. |
| S32 RDD with strong assumptions | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S34 DiD | `inc_share` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per county and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `inc_share` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are county-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are county-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are county-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `declared` to `inc_share` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `declared` to `inc_share` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `declared` to `inc_share` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `declared` from outside the county's own choice. |
| S56 DiD mediation | No variable on the path from `declared` to `inc_share` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- jump in P(T) at the cutoff (|R| < 0.25): 0.391
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 0.89

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.23 + 0.85(0.6·X1 + X2 − 0.45) + 0.4·U + 0·s·Zc + 2.34(E − 0.5) + logistic > 0}
L = 0.51·T + 0.5·X1 + N(0,1)
M = 0.68·T + 0.4·X1 + 0·U + 0.36·W + 0.42·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.07·U + 0.75·W + 0.53·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.43·L + 0.43·M + εy
effect_i = 0.99 + 0.54·X2 + 0.59·U + 0.47·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.07 − 0.265)·U + 0·W + (0.53 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.43·C1 + -0.39·C2 + 0.39·C3 + -0.41·C4
Y0part and Ypre += 0.57·C1 + 0.41·C2 + 0.58·C3 + 0.52·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.54·(X1² − 1);  Y0part and Ypre += 0.89·(X1² − 1) + 0.89·X3·(X2 − 0.45)
```

## Description the tested model sees

County election returns after severe weather events and federal disaster declarations. The data contain 1,500 rows.

`pop_k`, `swing`, `damage`, `news_trust`, `ideology`, `contact_score`, `religious`, `foreign_born_share`, `income_band` and `rural` were recorded at baseline, before `declared`. `damage_idx` is assessed damage per capita relative to the declaration threshold, which sits at 0.00. `declared` was chosen by the counties and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the county's partisanship, which was not recorded. `followup_mood` comes from the follow-up survey. Nothing else changes for counties at the cutoff of `damage_idx`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `swing` | in a swing state (1 = yes) |
| `damage` | storm damage, $m |
| `news_trust` | trust in news media, 1–5 |
| `ideology` | self-placed ideology, 1–7 |
| `contact_score` | contact with outgroups, 1–5 |
| `religious` | religious (1 = yes) |
| `foreign_born_share` | foreign-born share of the area, % |
| `income_band` | household income band, 1–10 |
| `rural` | lives in a rural area (1 = yes) |
| `damage_idx` | assessed damage per capita, relative to the threshold |
| `declared` | received a disaster declaration (1 = yes) |
| `followup_mood` | mood at follow-up, 1–5 |
| `inc_share` | incumbent party's share, % |

## Question

What is the average effect of a federal disaster declaration on incumbent party's share among the counties at the threshold value 0.00 of the assessed damage per capita who would receive the treatment (a federal disaster declaration) if they were above the threshold, and would not receive it otherwise?

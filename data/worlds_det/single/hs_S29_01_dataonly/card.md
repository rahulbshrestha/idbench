# hs_S29_01_dataonly: S29 for CATE

**PASSED** verification after 1 attempt(s). Domain: panes. Archetype: xs. Generated deterministically by `idbench.det` (seed 3276816879, replicate 1); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CATE**: Conditional Average Treatment Effect (CATE) |
| Target strategies | **S29** Sharp RDD |
| Question | What is the average effect of receiving the emergency transfer on support for the government for all households exactly at the threshold value 0.00 of the need score (higher = poorer) (every such household, whatever its treatment would have been)? |
| Truth | 37.1472 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'protected', 'did': 'ant'} |
| Also hold (logically implied) | S31 |
| Violated / absent | 2 / 34 |

## Target

- **S29 Sharp RDD**: estimate 30.523 (SE 8.266), z = 0.80. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 59.989 | 2.968 | 2.57 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.1 | 36.004 | 2.758 | 0.14 ⚠ close to truth |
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
| S29 Sharp RDD | **target** |  | 30.523 | 8.266 | — |
| S30 Fuzzy RDD | absent |  | 36.730 | 9.018 | — |
| S31 Local randomization RDD | also holds |  | 31.718 | 8.783 | — |
| S32 RDD with strong assumptions | absent |  | 30.523 | 8.266 | — |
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

## Strategies implied by the target

- **S31**: With no manipulation and no other change at the cutoff, units in a narrow window are as good as randomized.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `transfer` was set by the rule `need_score` >= cutoff, not at random. | `T mode = sharp` | {"t_mode": "sharp", "t_u": 0.535} | data + description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | **yes** | Treatment is a deterministic function of recorded variables, so no covariate profile contains both treated and untreated households. | `T = 1{R >= 0}` | {"t_mode": "sharp"} | data |
| S7.2 No unmeasured confounding given X | Untestable | no | | | | |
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
| S13 Surrogate index | `gov_support` is recorded for the same households as `transfer`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `transfer` to `gov_support` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `transfer` from outside the household's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `transfer` from outside the household's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `transfer` from outside the household's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `transfer` from outside the household's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `transfer` from outside the household's own choice. |
| S30 Fuzzy RDD | Identifies a different estimand (LATE), not the one asked for. |
| S32 RDD with strong assumptions | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S34 DiD | `gov_support` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per household and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `gov_support` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are household-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `transfer` to `gov_support` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `transfer` to `gov_support` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `transfer` to `gov_support` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `transfer` from outside the household's own choice. |
| S56 DiD mediation | No variable on the path from `transfer` to `gov_support` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- jump in P(T) at the cutoff (|R| < 0.25): 1.0
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 1.16

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = E
L = 0.55·T + 0.5·X1 + N(0,1)
M = 0.65·T + 0.4·X1 + 0·U + 0.36·W + 0.5·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.87·U + 0.76·W + 0.41·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.49·L + 0.41·M + εy
effect_i = 0.96 + 0.57·X2 + 0.6·U + 0.47·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.87 − 0)·U + 0·W + (0.41 − 0)·Rf + 0.245·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.4·C1 + -0.37·C2 + 0.4·C3 + -0.48·C4
Y0part and Ypre += 0.41·C1 + 0.6·C2 + 0.56·C3 + 0.56·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.43·(X1² − 1);  Y0part and Ypre += 0.64·(X1² − 1) + 0.64·X3·(X2 − 0.45)
```

## Description the tested model sees

A national emergency cash-transfer programme that used a predicted-income score for eligibility. The data contain 1,500 rows.

`hh_size`, `female_head`, `age_head`, `roof_metal`, `mobile_phone`, `dist_market`, `hh_members`, `land_acres`, `livestock` and `head_school` were recorded at baseline, before `transfer`. `need_score` is the household's need score; the programme's qualifying threshold sits at 0.00. `transfer` was given to every household with `need_score` at or above 0.00 and to no household below it. `savings_followup` comes from the follow-up survey. Nothing else changes for households at the cutoff of `need_score`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `age_head` | age of the head |
| `roof_metal` | metal roof (1 = yes) |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `dist_market` | km to the nearest market |
| `hh_members` | household members |
| `land_acres` | land owned, acres |
| `livestock` | livestock units |
| `head_school` | years of schooling of the household head |
| `need_score` | need score (higher = poorer) |
| `transfer` | received the transfer (1 = yes) |
| `savings_followup` | savings at follow-up, $10s |
| `gov_support` | support for the government, 0–100 |

## Question

What is the average effect of receiving the emergency transfer on support for the government for all households exactly at the threshold value 0.00 of the need score (higher = poorer) (every such household, whatever its treatment would have been)?

# hs_S31_01_full: S31 for CATE

**PASSED** verification after 1 attempt(s). Domain: tracking. Archetype: xs. Generated deterministically by `idbench.det` (seed 998523056, replicate 1); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CATE**: Conditional Average Treatment Effect (CATE) |
| Target strategies | **S31** Local randomization RDD |
| Question | What is the average effect of placement in the upper section on endline test score for pupils whose value of the baseline score lies within 5.6 of the threshold 50.0? |
| Truth | 19.4830 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'protected', 'did': 'ant'} |
| Also hold (logically implied) | S29 |
| Violated / absent | 3 / 33 |

## Target

- **S31 Local randomization RDD**: estimate 17.401 (SE 2.859), z = 0.73. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 23.791 | 1.528 | 0.94 (imprecise) |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.1 | 15.546 | 1.445 | 0.91 (imprecise) |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | violated | S15.1, S15.2 | 19.827 | 2.503 | 0.05 ⚠ close to truth |
| S16 IV | absent |  | — | — | — |
| S18 IV with homogeneity | absent |  | — | — | — |
| S19 IV with full support | absent |  | — | — | — |
| S20 IV with no always-takers | absent |  | — | — | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | — | — | — |
| S29 Sharp RDD | also holds |  | 17.728 | 3.730 | — |
| S30 Fuzzy RDD | absent |  | 19.514 | 4.494 | — |
| S31 Local randomization RDD | **target** |  | 17.401 | 2.859 | — |
| S32 RDD with strong assumptions | absent |  | 17.728 | 3.730 | — |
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

- **S29**: The outcome is continuous in the score at the cutoff, so the continuity-based design holds.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `upper` was set by the rule `base_pct` >= cutoff, not at random. | `T mode = sharp` | {"t_mode": "sharp", "t_u": 0.365} | data + description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | **yes** | Treatment is a deterministic function of recorded variables, so no covariate profile contains both treated and untreated pupils. | `T = 1{R >= 0}` | {"t_mode": "sharp"} | data |
| S7.2 No unmeasured confounding given X | Untestable | no | | | | |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S15 Proximal inference

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S15.1 Proxies are related to treatment and outcome | Testable | **yes** | Given the recorded covariates, `read_base` is unrelated to `upper`: the hidden factor it measures plays no part in who is treated. | `no U term in the treatment equation` | {"t_u": 0.365, "t_mode": "sharp"} | data |
| S15.2 Proxy independence conditions hold | Untestable | **yes** | `read_base`, the proxy meant to stand in for treatment selection, changes `endline` directly. | `Y += 0.215·P1` | {"y_p1": 0.215} | description |
| S15.3 Completeness conditions hold | Untestable | no | | | | |
| S15.4 A confounding bridge function exists | Untestable | no | | | | |
| S15.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S15.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All pupils come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `endline` is recorded for the same pupils as `upper`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `upper` to `endline` is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `upper` from outside the pupil's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `upper` from outside the pupil's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `upper` from outside the pupil's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `upper` from outside the pupil's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `upper` from outside the pupil's own choice. |
| S30 Fuzzy RDD | Identifies a different estimand (LATE), not the one asked for. |
| S32 RDD with strong assumptions | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S34 DiD | `endline` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per pupil and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `endline` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are pupil-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are pupil-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are pupil-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `upper` to `endline` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `upper` to `endline` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `upper` to `endline` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `upper` from outside the pupil's own choice. |
| S56 DiD mediation | No variable on the path from `upper` to `endline` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- jump in P(T) at the cutoff (|R| < 0.25): 1.0
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 0.98
- corr(P1, T): -0.041

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = E
L = 0.7·T + 0.5·X1 + N(0,1)
M = 0.66·T + 0.4·X1 + 0·U + 0.295·W + 0.56·L + 0·Z2 + N(0,1)
Rf = R − clip(R, −w, w), w = 0.28
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.15·U + 0.83·W + 0.54·Rf + 0·Zc + 0·E + 0.215·P1 + 0·Z2 + 0.41·L + 0.41·M + εy
effect_i = 0.98 + 0.56·X2 + 0.4·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.15 − 0)·U + 0·W + (0.54 − 0)·Rf + 0.31·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.47·C1 + -0.37·C2 + 0.36·C3 + -0.35·C4
Y0part and Ypre += 0.53·C1 + 0.48·C2 + 0.41·C3 + 0.56·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.53·(X1² − 1);  Y0part and Ypre += 0.76·(X1² − 1) + 0.76·X3·(X2 − 0.45)
```

## Description the tested model sees

Primary schools that split first-grade pupils into two sections by baseline test score. The data contain 1,500 rows.

`age`, `girl`, `parent_school`, `books_home`, `urban`, `parent_income`, `special_ed`, `commute_min`, `siblings` and `attendance_prev` were recorded at baseline, before `upper`. `read_base` and `math_base` are two separate, imperfect measurements of the pupil's ability, which itself is not recorded. `base_pct` is the pupil's baseline percentile within the school; the section boundary sits at 50.0. `upper` was given to every pupil with `base_pct` at or above 50.0 and to no pupil below it. `homework_hrs` comes from the follow-up survey. Nothing else changes for pupils at the cutoff of `base_pct`.

`read_base`, the proxy meant to stand in for treatment selection, changes `endline` directly.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `girl` | girl (1 = yes) |
| `parent_school` | parents' years of schooling |
| `books_home` | books at home, tens |
| `urban` | lives in an urban area (1 = yes) |
| `parent_income` | parents' income, $1000s |
| `special_ed` | special-education status (1 = yes) |
| `commute_min` | commute to school, minutes |
| `siblings` | number of siblings |
| `attendance_prev` | attendance rate the year before, % |
| `read_base` | baseline reading test |
| `math_base` | baseline math test |
| `base_pct` | baseline score, percentile within school |
| `upper` | placed in the upper section (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `endline` | endline test score |

## Question

What is the average effect of placement in the upper section on endline test score for pupils whose value of the baseline score lies within 5.6 of the threshold 50.0?

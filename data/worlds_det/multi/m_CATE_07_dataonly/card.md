# m_CATE_07_dataonly: S29 + S31 for CATE

**PASSED** verification after 1 attempt(s). Domain: colombia_vouchers. Archetype: xs. Generated deterministically by `idbench.det` (seed 394665583, replicate 7); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CATE**: Conditional Average Treatment Effect (CATE) |
| Target strategies | **S29** Sharp RDD, **S31** Local randomization RDD |
| Question | What is the average effect of attending a private school on years of schooling completed by 21 for students whose value of the poverty score below the voucher threshold lies within 0.29 of the threshold 0.00? |
| Truth | 2.9627 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'protected', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 34 |

## Target

- **S29 Sharp RDD**: estimate 2.632 (SE 0.352), z = 0.94. Every assumption holds.
- **S31 Local randomization RDD**: estimate 2.999 (SE 0.242), z = 0.15. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 4.113 | 0.105 | 3.64 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.1 | 2.759 | 0.143 | 0.47 (imprecise) |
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
| S29 Sharp RDD | **target** |  | 2.632 | 0.352 | — |
| S30 Fuzzy RDD | absent |  | 2.653 | 0.394 | — |
| S31 Local randomization RDD | **target** |  | 2.999 | 0.242 | — |
| S32 RDD with strong assumptions | absent |  | 2.632 | 0.352 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `private` was set by the rule `poverty_stratum` >= cutoff, not at random. | `T mode = sharp` | {"t_mode": "sharp", "t_u": 0.96} | data + description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | **yes** | Treatment is a deterministic function of recorded variables, so no covariate profile contains both treated and untreated students. | `T = 1{R >= 0}` | {"t_mode": "sharp"} | data |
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
| S12 Transportability | All students come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `years_school` is recorded for the same students as `private`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `private` to `years_school` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `private` from outside the student's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `private` from outside the student's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `private` from outside the student's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `private` from outside the student's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `private` from outside the student's own choice. |
| S30 Fuzzy RDD | Identifies a different estimand (LATE), not the one asked for. |
| S32 RDD with strong assumptions | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S34 DiD | `years_school` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per student and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `years_school` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are student-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are student-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are student-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `private` to `years_school` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `private` to `years_school` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `private` to `years_school` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `private` from outside the student's own choice. |
| S56 DiD mediation | No variable on the path from `private` to `years_school` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- jump in P(T) at the cutoff (|R| < 0.25): 1.0
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 1.04

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = E
L = 0.53·T + 0.5·X1 + N(0,1)
M = 0.77·T + 0.4·X1 + 0·U + 0.66·W + 0.43·L + 0·Z2 + N(0,1)
Rf = R − clip(R, −w, w), w = 0.29
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.8·U + 0.77·W + 0.46·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.55·L + 0.59·M + εy
effect_i = 0.85 + 0.55·X2 + 0.59·U + 0.5·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.8 − 0)·U + 0·W + (0.46 − 0)·Rf + 0.64·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.35·C1 + -0.36·C2 + 0.43·C3 + -0.41·C4
Y0part and Ypre += 0.53·C1 + 0.44·C2 + 0.56·C3 + 0.5·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Records of a national lottery for private-secondary-school vouchers, followed to young adulthood. The data contain 6,000 rows.

`age`, `girl`, `hh_income`, `books_home`, `attendance_prev`, `parent_income`, `siblings`, `urban`, `special_ed` and `commute_min` were recorded at baseline, before `private`. `poverty_stratum` measures how far the family's poverty score was below the voucher threshold, which sits at 0.00. `private` was given to every student with `poverty_stratum` at or above 0.00 and to no student below it. `homework_hrs` was recorded at the follow-up, at the same time as `years_school`. Nothing else changes for students at the cutoff of `poverty_stratum`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age at the lottery |
| `girl` | girl (1 = yes) |
| `hh_income` | household income index |
| `books_home` | books at home, tens |
| `attendance_prev` | attendance rate the year before, % |
| `parent_income` | parents' income, $1000s |
| `siblings` | number of siblings |
| `urban` | lives in an urban area (1 = yes) |
| `special_ed` | special-education status (1 = yes) |
| `commute_min` | commute to school, minutes |
| `poverty_stratum` | poverty score below the voucher threshold |
| `private` | attended a private school (1 = yes) |
| `homework_hrs` | weekly homework hours at follow-up |
| `years_school` | years of schooling completed by 21 |

## Question

What is the average effect of attending a private school on years of schooling completed by 21 for students whose value of the poverty score below the voucher threshold lies within 0.29 of the threshold 0.00?

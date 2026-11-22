# s_S19_03_dataonly: S19 for ATE

**PASSED** verification after 1 attempt(s). Domain: ezpass. Archetype: xs. Generated deterministically by `idbench.det` (seed 242135656, replicate 3); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S19** IV with full support |
| Question | What is the average effect of living within 2 km of a toll plaza on birth weight across all births? |
| Truth | 909.3985 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'manip', 'did': 'ant'} |
| Also hold (logically implied) | S7, S18, S39 |
| Violated / absent | 1 / 33 |

## Target

- **S19 IV with full support**: estimate 986.121 (SE 63.291), z = 1.21. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 1047.236 | 26.964 | 1.70 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 872.602 | 35.012 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | — | — | — |
| S18 IV with homogeneity | also holds |  | — | — | — |
| S19 IV with full support | **target** |  | 986.121 | 63.291 | — |
| S20 IV with no always-takers | absent |  | — | — | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | — | — | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 891.284 | 37.306 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | also holds |  | 891.284 | 37.306 | — |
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

- **S7**: No violation shows in the data, and none was left hidden in the SCM (dataonly mode).
- **S18**: No violation shows in the data, and none was left hidden in the SCM (dataonly mode).
- **S39**: No violation shows in the data, and none was left hidden in the SCM (dataonly mode).

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `near_toll` was chosen by the people involved; it depends on `mother_age`, `smoker`, `income_k`, `owner`, `occupants`, `home_sqm` and `closeness_toll`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All births come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `birth_weight` is recorded for the same births as `near_toll`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `near_toll` to `birth_weight` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per birth and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S41 Synthetic control | The data are birth-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are birth-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are birth-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `near_toll` to `birth_weight` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `near_toll` to `birth_weight` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `near_toll` to `birth_weight` is recorded. |
| S55 IV mediation | No variable on the path from `near_toll` to `birth_weight` is recorded. |
| S56 DiD mediation | No variable on the path from `near_toll` to `birth_weight` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 25711.3
- P(T=1 | Z off): 0.06
- P(T=1 | Z on): 0.884
- baseline outcome gap, treated minus untreated: 0.189

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Uniform(−1, 1)   Zc = Z   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.23 + 0.76(0.6·X1 + X2 − 0.45) + 0·U + 8.96·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.53·T + 0.5·X1 + N(0,1)
M = 0.88·T + 0.4·X1 + 0·U + 0.76·W + 0.57·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.91·U + 0.76·W + 0.54·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.5·L + 0.57·M + εy
effect_i = 0.88 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.91 − 0)·U + 0·W + (0.54 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.33·C1 + -0.43·C2 + 0.44·C3 + -0.34·C4
Y0part and Ypre += 0.59·C1 + 0.59·C2 + 0.55·C3 + 0.45·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Birth records for mothers living near highway toll plazas before and after electronic tolling. The data contain 12,000 rows.

`mother_age`, `smoker`, `school_years`, `income_k`, `owner`, `occupants`, `home_sqm`, `heating_degree`, `home_age` and `pool` were recorded at baseline, before `near_toll`. `closeness_toll` measures how close the birth's mother lived to a toll plaza; it varies continuously across births. It is unrelated to the birth's unrecorded characteristics. `near_toll` was chosen by the births and the staff working with them; the choice took account of `mother_age`, `smoker`, `income_k`, `owner`, `occupants`, `home_sqm` and `closeness_toll`. Nothing else entered the choice. `bw_sibling` is the same outcome as `birth_weight`, measured once earlier; it was measured before `near_toll` began. `survey_concern` was recorded at the follow-up, at the same time as `birth_weight`. Apart from its effect on `near_toll`, `closeness_toll` has no effect on `birth_weight`. No birth is less likely to take `near_toll` because of `closeness_toll`. `near_toll` has the same effect on `birth_weight` for every birth. Without `near_toll`, the change from `bw_sibling` to `birth_weight` would on average have been the same for births that took `near_toll` as for comparable births that did not.



## Variables

| Column | Meaning |
|---|---|
| `mother_age` | mother's age |
| `smoker` | mother smoked (1 = yes) |
| `school_years` | mother's years of schooling |
| `income_k` | household income, $1000s |
| `owner` | owns the home (1 = yes) |
| `occupants` | occupants |
| `home_sqm` | floor area, m² |
| `heating_degree` | heating degree days, hundreds |
| `home_age` | age of the home, years |
| `pool` | has a pool (1 = yes) |
| `closeness_toll` | closeness to a toll plaza (higher = closer) |
| `near_toll` | mother lived within 2 km of a toll plaza (1 = yes) |
| `bw_sibling` | older sibling's birth weight |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `birth_weight` | birth weight, g |

## Question

What is the average effect of living within 2 km of a toll plaza on birth weight across all births?

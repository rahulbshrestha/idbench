# s_S19_05_dataonly: S19 for ATE

**PASSED** verification after 1 attempt(s). Domain: hivstatus. Archetype: xs. Generated deterministically by `idbench.det` (seed 3876394845, replicate 5); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S19** IV with full support |
| Question | What is the average effect of collecting one's HIV test results on condoms bought at follow-up across all people? |
| Truth | 0.6345 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'other', 'did': 'ant'} |
| Also hold (logically implied) | S7, S14, S18, S39 |
| Violated / absent | 1 / 32 |

## Target

- **S19 IV with full support**: estimate 0.628 (SE 0.135), z = 0.05. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 0.949 | 0.069 | 1.53 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 0.665 | 0.076 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | also holds |  | 0.540 | 0.028 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | — | — | — |
| S18 IV with homogeneity | also holds |  | — | — | — |
| S19 IV with full support | **target** |  | 0.628 | 0.135 | — |
| S20 IV with no always-takers | absent |  | — | — | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | — | — | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 0.634 | 0.062 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | also holds |  | 0.634 | 0.062 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | -0.521 | 0.066 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 0.165 | 0.088 | — |
| S51 Imai et al. sequential ignorability | absent |  | 0.112 | 0.075 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | 0.093 | 0.048 | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S7**: No violation shows in the data, and none was left hidden in the SCM (dataonly mode).
- **S14**: No violation shows in the data, and none was left hidden in the SCM (dataonly mode).
- **S18**: No violation shows in the data, and none was left hidden in the SCM (dataonly mode).
- **S39**: No violation shows in the data, and none was left hidden in the SCM (dataonly mode).

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `learned_status` was chosen by the people involved; it depends on `age`, `male`, `smoker` and `closeness_vct`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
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
| S12 Transportability | All people come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `condoms` is recorded for the same people as `learned_status`; there is no experimental sample with only short-term outcomes. |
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
| S35 Staggered DiD | There are two outcome measurements per person and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S41 Synthetic control | The data are person-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are person-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are person-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S55 IV mediation | No separate instrument for a mediator is recorded. |
| S56 DiD mediation | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 25322.8
- P(T=1 | Z off): 0.083
- P(T=1 | Z on): 0.906
- effect of T on M (difference in means): 0.916
- baseline outcome gap, treated minus untreated: 0.149

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Uniform(−1, 1)   Zc = Z   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.16 + 0.7(0.6·X1 + X2 − 0.45) + 0·U + 8.38·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0·T + 0.5·X1 + N(0,1)
M = 0.9·T + 0.4·X1 + 0·U + 0·W + 0.42·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.81·U + 0.56·W + 0.54·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.53·L + 0.47·M + εy
effect_i = 0 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.81 − 0)·U + 0·W + (0.54 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.33·C1
Y0part and Ypre += 0.57·C1
irrelevant covariates N1 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A door-to-door HIV testing campaign in rural districts that offered small cash vouchers for collecting results. The data contain 12,000 rows.

`age`, `male`, `school_years`, `smoker` and `household_size` were recorded at baseline, before `learned_status`. `closeness_vct` measures how close the person lived to the results centre; it varies continuously across people. It is unrelated to the person's unrecorded characteristics. `learned_status` was chosen by the people and the staff working with them; the choice took account of `age`, `male`, `smoker` and `closeness_vct`. Nothing else entered the choice. `condoms_base` is the same outcome as `condoms`, measured once earlier; it was measured before `learned_status` began. `counselling_min` and `knowledge` were measured after `learned_status` began and before `condoms`. `satisfaction` was recorded at the follow-up, at the same time as `condoms`. Apart from its effect on `learned_status`, `closeness_vct` has no effect on `condoms`. No person is less likely to take `learned_status` because of `closeness_vct`. `learned_status` has the same effect on `condoms` for every person. Without `learned_status`, the change from `condoms_base` to `condoms` would on average have been the same for people that took `learned_status` as for comparable people that did not. `learned_status` affects `condoms` only through `knowledge`. Nothing unrecorded affects both `knowledge` and `condoms`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `school_years` | years of schooling |
| `smoker` | current smoker (1 = yes) |
| `household_size` | household members |
| `closeness_vct` | closeness to the results centre (higher = closer) |
| `learned_status` | collected HIV test results (1 = yes) |
| `counselling_min` | counselling minutes received |
| `knowledge` | HIV-prevention knowledge score |
| `condoms_base` | condoms bought at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `condoms` | condoms bought at follow-up |

## Question

What is the average effect of collecting one's HIV test results on condoms bought at follow-up across all people?

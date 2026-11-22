# d_S16_00: S16 for LATE

**PASSED** verification after 1 attempt(s). Domain: clinical_medicine. Archetype: xs. Generated deterministically by `idbench.det` (seed 3473208196, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **LATE**: Local Average Treatment Effect (LATE) |
| Target strategies | **S16** IV |
| Question | What is the average effect of `rehab` on `fitness_12m` among the patients who take `rehab` if invited by `invited` and not otherwise? |
| Truth | 4.2224 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'manip', 'did': 'trend'} |
| Also hold (logically implied) | S7, S14, S18, S24, S34, S39, S50, S51 |
| Violated / absent | 11 / 18 |

## Target

- **S16 IV**: estimate 7.380 (SE 2.168), z = 1.46. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 11.399 | 0.534 | 4.48 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 3.506 | 0.362 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | also holds |  | 4.109 | 0.195 | — |
| S15 Proximal inference | violated | S15.1 | 3.416 | 0.398 | 0.67 (imprecise) |
| S16 IV | **target** |  | 7.380 | 2.168 | — |
| S18 IV with homogeneity | also holds |  | 7.380 | 2.168 | — |
| S19 IV with full support | violated | S19.2 | 7.380 | 2.168 | 0.49 (imprecise) |
| S20 IV with no always-takers | violated | S20.2 | 7.380 | 2.168 | 0.49 (imprecise) |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | also holds |  | 5.872 | 2.796 | — |
| S29 Sharp RDD | violated | S29.1, S29.3 | 5.651 | 1.506 | 0.32 (imprecise) |
| S30 Fuzzy RDD | violated | S30.3 | 26.882 | 9.522 | 0.79 (imprecise) |
| S31 Local randomization RDD | violated | S31.4 | 21.124 | 7.538 | 0.75 (imprecise) |
| S32 RDD with strong assumptions | violated | S32.3 | 5.651 | 1.506 | 0.32 (imprecise) |
| S34 DiD | also holds |  | 3.926 | 0.322 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | also holds |  | 3.926 | 0.322 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | violated | S49.2 | 0.178 | 0.439 | 3.07 |
| S50 No unmeasured treatment or mediator confounding | also holds |  | -0.613 | 0.327 | — |
| S51 Imai et al. sequential ignorability | also holds |  | -0.838 | 0.361 | — |
| S55 IV mediation | violated | S55.2 | 171.923 | 166.505 | 0.34 (imprecise) |
| S56 DiD mediation | violated | S56.2 | -0.190 | 0.278 | 5.29 |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S7**: No violation is visible in the data, and none was hidden in the SCM.
- **S14**: No violation is visible in the data, and none was hidden in the SCM.
- **S18**: No violation is visible in the data, and none was hidden in the SCM.
- **S24**: No violation is visible in the data, and none was hidden in the SCM.
- **S34**: No violation is visible in the data, and none was hidden in the SCM.
- **S39**: No violation is visible in the data, and none was hidden in the SCM.
- **S50**: No violation is visible in the data, and none was hidden in the SCM.
- **S51**: No violation is visible in the data, and none was hidden in the SCM.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `rehab` was chosen by the people involved; it depends on `age`, `female`, the invitation `invited` and whether `risk_score` is at or above the cutoff 40.0. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | design (stated as a fact of how treatment was assigned) |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S15 Proximal inference

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S15.1 Proxies are related to treatment and outcome | Testable | **yes** | Given the recorded covariates, `frailty_nurse` is unrelated to `rehab`: the hidden factor it measures plays no part in who is treated. | `no U term in the treatment equation` | {"t_u": 0.0, "t_mode": "index"} | data |
| S15.2 Proxy independence conditions hold | Untestable | no | | | | |
| S15.3 Completeness conditions hold | Untestable | no | | | | |
| S15.4 A confounding bridge function exists | Untestable | no | | | | |
| S15.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S15.6 No interference between units | Untestable | no | | | | |

### S19 IV with full support

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S19.1 Instrument affects treatment | Testable | no | | | | |
| S19.2 Treatment probability reaches 0 and 1 across instrument values | Testable | **yes** | At every value of `invited` some patients take `rehab` and some do not; the treatment probability never reaches 0 or 1. | `0 < P(T=1 | Z=z) < 1 for all z` | {"z_kind": "binary", "t_z": 1.16} | data |
| S19.3 Instrument is as good as random | Untestable | no | | | | |
| S19.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S19.5 Monotonicity: no defiers | Untestable | no | | | | |
| S19.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S19.7 No interference between units | Untestable | no | | | | |

### S20 IV with no always-takers

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S20.1 Instrument affects treatment | Testable | no | | | | |
| S20.2 No treated units when the instrument is off | Testable | **yes** | Units without `invited` can still get `rehab` (always-takers exist). | `P(T=1 | Z=0) > 0` | {"t_mode": "index"} | data |
| S20.3 Instrument is as good as random | Untestable | no | | | | |
| S20.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S20.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S20.6 No interference between units | Untestable | no | | | | |

### S29 Sharp RDD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S29.1 Treatment jumps from 0 to 1 at the cutoff | Testable | **yes** | Crossing the cutoff of `risk_score` does not move treatment from 0 to 1: it only raises the chance of `rehab`. | `t_e = 1.13` | {"t_mode": "index", "t_e": 1.13} | data |
| S29.2 Potential outcomes are continuous at the cutoff | Untestable | no | | | | |
| S29.3 No precise manipulation of the score | Untestable | **yes** | Units just below the cutoff with high unrecorded patient's underlying physical resilience got their `risk_score` pushed just above it. | `if −0.4 < R < 0 and U > 0: R → −R/2 with probability 0.76` | {"manip": 0.76} | data |
| S29.4 No other treatment changes at the same cutoff | Untestable | no | | | | |
| S29.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S29.6 No interference between units | Untestable | no | | | | |

### S30 Fuzzy RDD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S30.1 Treatment probability jumps at the cutoff | Testable | no | | | | |
| S30.2 Potential outcomes are continuous at the cutoff | Untestable | no | | | | |
| S30.3 No precise manipulation of the score | Untestable | **yes** | Units just below the cutoff with high unrecorded patient's underlying physical resilience got their `risk_score` pushed just above it. | `if −0.4 < R < 0 and U > 0: R → −R/2 with probability 0.76` | {"manip": 0.76} | data |
| S30.4 Crossing the cutoff affects outcomes only through treatment | Untestable | no | | | | |
| S30.5 Monotonicity at the cutoff | Untestable | no | | | | |
| S30.6 No other treatment changes at the same cutoff | Untestable | no | | | | |
| S30.7 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S30.8 No interference between units | Untestable | no | | | | |

### S31 Local randomization RDD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S31.1 Treatment or its probability jumps at the cutoff | Testable | no | | | | |
| S31.2 Within a small window around the cutoff, treatment is as good as randomly assigned | Untestable | no | | | | |
| S31.3 Within the window, outcomes don't depend on the score, or the dependence is modeled correctly | Untestable | no | | | | |
| S31.4 No precise manipulation of the score | Untestable | **yes** | Units just below the cutoff with high unrecorded patient's underlying physical resilience got their `risk_score` pushed just above it. | `if −0.4 < R < 0 and U > 0: R → −R/2 with probability 0.76` | {"manip": 0.76} | data |
| S31.5 No other treatment changes at the same cutoff | Untestable | no | | | | |
| S31.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S31.7 No interference between units | Untestable | no | | | | |

### S32 RDD with strong assumptions

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S32.1 Treatment or its probability jumps at the cutoff | Testable | no | | | | |
| S32.2 Potential outcomes are continuous at the cutoff | Untestable | no | | | | |
| S32.3 No precise manipulation of the score | Untestable | **yes** | Units just below the cutoff with high unrecorded patient's underlying physical resilience got their `risk_score` pushed just above it. | `if −0.4 < R < 0 and U > 0: R → −R/2 with probability 0.76` | {"manip": 0.76} | data |
| S32.4 Constant effects, conditional independence, or a correct extrapolation model | Untestable | no | | | | |
| S32.5 No other treatment changes at the same cutoff | Untestable | no | | | | |
| S32.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S32.7 No interference between units | Untestable | no | | | | |

### S49 Randomized treatment and mediator

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S49.1 Each treatment and mediator combination occurs | Testable | no | | | | |
| S49.2 Treatment and mediator were randomly assigned | By design | **yes** | `exercise_hours` was not assigned at random; it follows from `rehab`, `age`, `bp_change` and unrecorded factors. Treatment was not randomized: `rehab` was chosen by the people involved; it depends on `age`, `female`, the invitation `invited` and whether `risk_score` is at or above the cutoff 40.0. | `M = m_t·T + 0.4·X1 + m_w·W + l_m·L + noise` | {"m_mode": "natural", "t_mode": "index"} | design (stated as a fact of how treatment was assigned) |
| S49.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S49.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S49.5 No interference between units | Untestable | no | | | | |

### S55 IV mediation

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S55.1 Instrument affects treatment | Testable | no | | | | |
| S55.2 A second instrument affects the mediator | Testable | **yes** | `reminder` does not move `exercise_hours`. | `no Z2 term in the mediator equation` | {"m_z2": 0.0} | data |
| S55.3 Instrument is as good as random | Untestable | no | | | | |
| S55.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S55.5 The mediator's instrument is as good as random and affects the outcome only through the mediator | Untestable | no | | | | |
| S55.6 Monotonicity: no defiers | Untestable | no | | | | |
| S55.7 The mediator responds to its instrument in the same direction for everyone | Untestable | no | | | | |
| S55.8 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S55.9 No interference between units | Untestable | no | | | | |

### S56 DiD mediation

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S56.1 Treatment affects the mediator | Testable | no | | | | |
| S56.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `rehab` was chosen by the people involved; it depends on `age`, `female`, the invitation `invited` and whether `risk_score` is at or above the cutoff 40.0. | `` | {"t_mode": "index"} | design (stated as a fact of how treatment was assigned) |
| S56.3 Treatment moves the mediator in the same direction for everyone | Untestable | no | | | | |
| S56.4 Without treatment, outcome trends would be parallel across groups defined by how the mediator responds | Untestable | no | | | | |
| S56.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S56.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All patients come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `fitness_12m` is recorded for the same patients as `rehab`; there is no experimental sample with only short-term outcomes. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S35 Staggered DiD | There are two outcome measurements per patient and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S41 Synthetic control | The data are patient-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are patient-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are patient-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 452.1
- P(T=1 | Z off): 0.336
- P(T=1 | Z on): 0.601
- jump in P(T) at the cutoff (|R| < 0.25): 0.225
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 2.78
- effect of T on M (difference in means): 1.128
- corr(P1, T): 0.028
- first_stage_F (Z2 on M): 0.1

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1);  if −0.4 < R < 0 and U > 0: R → −R/2 with probability 0.76   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.23 + 0.81(0.6·X1 + X2 − 0.45) + 0·U + 1.16·s·Zc + 1.13(E − 0.5) + logistic > 0}
L = 0·T + 0.5·X1 + N(0,1)
M = 0.91·T + 0.4·X1 + 0·U + 0·W + 0.49·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.98·U + 0.66·W + 0.47·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.56·L + 0.58·M + εy
effect_i = 0 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.98 − 0)·U + 0·W + (0.47 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
```

## Description the tested model sees

# d_S16_00

Records from the 9 hospitals of the (invented) Norvale Regional Health Service, 2019–2023. The data contain 6,000 rows.

`age`, `female` and `creatinine` were recorded at enrolment. `frailty_nurse` and `frailty_physio` are two separate, imperfect measurements of patient's underlying physical resilience, which itself is not recorded. `risk_score` is a score computed at enrolment; patients with `risk_score` at or above 40.0 are flagged for priority. `invited` records whether the patient received an invitation encouraging `rehab`, handed out by lottery. `reminder` records whether the patient received a separate reminder aimed at `exercise_hours`, handed out by lottery. `rehab` was chosen by the patients and the staff working with them; the choice took account of `age`, `female`, the invitation `invited` and whether `risk_score` is at or above the cutoff 40.0. `fitness_base` is the same outcome as `fitness_12m`, measured once earlier; it was measured before `rehab` began. `bp_change` and `exercise_hours` were measured after `rehab` began and before `fitness_12m`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `creatinine` | serum creatinine, mg/dL |
| `frailty_nurse` | frailty score from the admission nurse |
| `frailty_physio` | frailty score from the physiotherapy screen |
| `risk_score` | admission risk score |
| `invited` | received an invitation letter (1 = yes) |
| `reminder` | received the text-message reminder to exercise (1 = yes) |
| `rehab` | enrolled in cardiac rehabilitation (1 = yes) |
| `bp_change` | change in systolic BP at 6 weeks, mmHg |
| `exercise_hours` | weekly exercise hours at 3 months |
| `fitness_base` | fitness score at the earlier visit |
| `fitness_12m` | fitness score at 12 months |

## Question

What is the average effect of `rehab` on `fitness_12m` among the patients who take `rehab` if invited by `invited` and not otherwise?

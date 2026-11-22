# s_S32_05_full: S32 for ATT

**PASSED** verification after 1 attempt(s). Domain: oregon. Archetype: xs. Generated deterministically by `idbench.det` (seed 1254933308, replicate 5); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S32** RDD with strong assumptions |
| Question | What is the average effect of enrolment in public insurance on self-rated health score at 12 months among the adults who actually received it? |
| Truth | 18.1478 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'protected', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 5 / 32 |

## Target

- **S32 RDD with strong assumptions**: estimate 16.695 (SE 1.989), z = 0.73. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 26.951 | 0.703 | 4.17 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.1 | 17.004 | 1.165 | 0.33 (imprecise) |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | violated | S14.3, S14.5 | 10.356 | 0.664 | 3.91 |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 262.095 | 347.815 | — |
| S18 IV with homogeneity | absent |  | 262.095 | 347.815 | — |
| S19 IV with full support | absent |  | 262.095 | 347.815 | — |
| S20 IV with no always-takers | violated | S20.1, S20.2 | 262.095 | 347.815 | 0.23 (imprecise) |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 32.637 | 30.133 | — |
| S29 Sharp RDD | absent |  | 16.695 | 1.989 | — |
| S30 Fuzzy RDD | absent |  | 16.306 | 2.253 | — |
| S31 Local randomization RDD | absent |  | 17.725 | 1.932 | — |
| S32 RDD with strong assumptions | **target** |  | 16.695 | 1.989 | — |
| S34 DiD | violated | S34.3 | 10.292 | 1.038 | 2.52 |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 10.292 | 1.038 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 13.143 | 0.598 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 7.989 | 0.735 | — |
| S51 Imai et al. sequential ignorability | absent |  | 6.678 | 0.681 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | 0.547 | 0.482 | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `medicaid` was set by the rule `income_gap` >= cutoff, not at random. | `T mode = sharp` | {"t_mode": "sharp", "t_u": 0.99} | data + description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | **yes** | Treatment is a deterministic function of recorded variables, so no covariate profile contains both treated and untreated adults. | `T = 1{R >= 0}` | {"t_mode": "sharp"} | data |
| S7.2 No unmeasured confounding given X | Untestable | no | | | | |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S14 Front-door adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S14.1 Treatment affects the mediator | Testable | no | | | | |
| S14.2 Positivity for treatment and mediator | Testable | no | | | | |
| S14.3 Mediator fully carries the effect | Untestable | **yes** | `medicaid` changes `health_12m` through routes other than `doctor_visits`, including through `new_diagnoses`. | `Y += T·(0.98 + …) in addition to 0.58·M` | {"tau": 0.98, "l_t": 0.55, "l_y": 0.42} | description |
| S14.4 No unmeasured treatment-mediator confounding | Untestable | no | | | | |
| S14.5 No unmeasured mediator-outcome confounding, given treatment | Untestable | **yes** | The person's habits of seeking care, which was not recorded, moves both `doctor_visits` and `health_12m`. | `M += 0.61·W ;  Y += 0.83·W` | {"m_w": 0.61, "y_w": 0.83} | description |
| S14.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S14.7 No interference between units | Untestable | no | | | | |

### S20 IV with no always-takers

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S20.1 Instrument affects treatment | Testable | **yes** | `lottery_win` does not change who gets `medicaid`: `medicaid` was set by the rule `income_gap` >= cutoff, not at random. | `no Z term in the treatment equation` | {"t_mode": "sharp", "t_z": 1.52} | data |
| S20.2 No treated units when the instrument is off | Testable | **yes** | Units without `lottery_win` are treated whenever `income_gap` is above the cutoff. | `P(T=1 | Z=0) > 0` | {"t_mode": "sharp"} | data |
| S20.3 Instrument is as good as random | Untestable | no | | | | |
| S20.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S20.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S20.6 No interference between units | Untestable | no | | | | |

### S34 DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S34.1 Observed group composition is stable over time | Testable | no | | | | |
| S34.2 Parallel trends without treatment | Untestable | no | | | | |
| S34.3 No anticipation | Untestable | **yes** | `health_base` was measured after `medicaid` was known, and treated adults had already responded. | `Ypre += 0.72·T` | {"ant": 0.72} | description |
| S34.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S34.5 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All adults come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `health_12m` is recorded for the same adults as `medicaid`; there is no experimental sample with only short-term outcomes. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | Identifies a different estimand (CATE), not the one asked for. |
| S30 Fuzzy RDD | Identifies a different estimand (LATE), not the one asked for. |
| S31 Local randomization RDD | Identifies a different estimand (CATE), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per adult and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are adult-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are adult-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are adult-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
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

- first_stage_F (Z on T): 0.0
- P(T=1 | Z off): 0.512
- P(T=1 | Z on): 0.51
- jump in P(T) at the cutoff (|R| < 0.25): 1.0
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 1.11
- effect of T on M (difference in means): 1.032
- baseline outcome gap, treated minus untreated: 1.592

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
M = 0.81·T + 0.4·X1 + 0·U + 0.61·W + 0.42·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.06·U + 0.83·W + 0.57·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.42·L + 0.58·M + εy
effect_i = 0.98 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.06 − 0)·U + 0·W + (0.57 − 0)·Rf + 0.72·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.34·C1 + -0.36·C2
Y0part and Ypre += 0.43·C1 + 0.45·C2
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Survey and administrative records from a state lottery that offered public health insurance to low-income uninsured adults. The data contain 6,000 rows.

`age`, `female`, `income_fpl`, `distance_km`, `household_size`, `smoker` and `insured_before` were recorded at baseline, before `medicaid`. `income_gap` measures how far the adult's income was below the programme's eligibility line, which sits at 0.0. `lottery_win` records whether the adult was selected in the coverage lottery. It was determined by chance. `medicaid` was given to every adult with `income_gap` at or above 0.0 and to no adult below it. `doctor_visits` also depended on the person's habits of seeking care, which was not recorded and which also shapes `health_12m`. `health_base` is the same outcome as `health_12m`, measured once earlier; adults learned their `medicaid` status before it was measured. `new_diagnoses` and `doctor_visits` were measured after `medicaid` began and before `health_12m`. `satisfaction` was recorded at the follow-up, at the same time as `health_12m`. Apart from its effect on `medicaid`, `lottery_win` has no effect on `health_12m`. `medicaid` has the same effect on `health_12m` for every adult. Nothing else changes for adults at the cutoff of `income_gap`. Without `medicaid`, the change from `health_base` to `health_12m` would on average have been the same for adults that took `medicaid` as for comparable adults that did not.

`medicaid` changes `health_12m` through routes other than `doctor_visits`, including through `new_diagnoses`. `health_base` was measured after `medicaid` was known, and treated adults had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income_fpl` | household income, % of the poverty line |
| `distance_km` | km to the nearest clinic |
| `household_size` | household members |
| `smoker` | current smoker (1 = yes) |
| `insured_before` | insured in the year before (1 = yes) |
| `income_gap` | income below the eligibility line, % of the poverty line |
| `lottery_win` | selected in the coverage lottery (1 = yes) |
| `medicaid` | enrolled in public insurance (1 = yes) |
| `new_diagnoses` | new chronic-condition diagnoses score |
| `doctor_visits` | outpatient visits in the past six months |
| `health_base` | self-rated health score at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_12m` | self-rated health score at 12 months |

## Question

What is the average effect of enrolment in public insurance on self-rated health score at 12 months among the adults who actually received it?

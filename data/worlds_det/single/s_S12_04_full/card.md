# s_S12_04_full: S12 for ATE

**PASSED** verification after 1 attempt(s). Domain: oregon. Archetype: xs. Generated deterministically by `idbench.det` (seed 1191944394, replicate 4); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S12** Transportability |
| Question | What is the average effect of enrolment in public insurance on self-rated health score at 12 months across all adults in the second population (the adults who were not in the trial)? |
| Truth | 20.0851 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | S1, S7 |
| Violated / absent | 5 / 30 |

## Target

- **S12 Transportability**: estimate 19.877 (SE 1.111), z = 0.19. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | also holds |  | 23.552 | 1.021 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 23.149 | 0.735 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | **target** |  | 19.877 | 1.111 | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | violated | S14.3, S14.5 | 9.573 | 0.520 | 6.73 |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 117.138 | 953.790 | — |
| S18 IV with homogeneity | violated | S18.1, S18.5 | 117.138 | 953.790 | 0.03 (imprecise) |
| S19 IV with full support | violated | S19.1, S19.2 | 117.138 | 953.790 | 0.03 (imprecise) |
| S20 IV with no always-takers | absent |  | 117.138 | 953.790 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 40.733 | 33.983 | — |
| S29 Sharp RDD | absent |  | -1.037 | 3.113 | — |
| S30 Fuzzy RDD | absent |  | -16.935 | 2158.892 | — |
| S31 Local randomization RDD | absent |  | -98.477 | 2612.231 | — |
| S32 RDD with strong assumptions | violated | S32.1, S32.4 | -1.037 | 3.113 | 2.26 |
| S34 DiD | absent |  | 16.608 | 0.615 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | violated | S39.3, S39.4 | 16.608 | 0.615 | 1.88 |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 10.422 | 0.891 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 15.014 | 0.683 | — |
| S51 Imai et al. sequential ignorability | absent |  | 12.538 | 0.694 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | 7.224 | 0.455 | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S1**: Holds in the source sample only; it identifies the source effect, not the target one.
- **S7**: Holds in the source sample only.

## How each strategy was violated

### S14 Front-door adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S14.1 Treatment affects the mediator | Testable | no | | | | |
| S14.2 Positivity for treatment and mediator | Testable | no | | | | |
| S14.3 Mediator fully carries the effect | Untestable | **yes** | `medicaid` changes `health_12m` through routes other than `doctor_visits`, including through `new_diagnoses`. | `Y += T·(1.06 + …) in addition to 0.45·M` | {"tau": 1.06, "l_t": 0.61, "l_y": 0.58} | description |
| S14.4 No unmeasured treatment-mediator confounding | Untestable | no | | | | |
| S14.5 No unmeasured mediator-outcome confounding, given treatment | Untestable | **yes** | The person's habits of seeking care, which was not recorded, moves both `doctor_visits` and `health_12m`. | `M += 0.6·W ;  Y += 0.75·W` | {"m_w": 0.6, "y_w": 0.75} | description |
| S14.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S14.7 No interference between units | Untestable | no | | | | |

### S18 IV with homogeneity

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S18.1 Instrument affects treatment | Testable | **yes** | `lottery_win` does not change who gets `medicaid`: treatment was assigned at random. | `no Z term in the treatment equation` | {"t_mode": "random", "t_z": 1.16} | data |
| S18.2 Instrument is as good as random | Untestable | no | | | | |
| S18.3 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S18.4 Monotonicity: no defiers | Untestable | no | | | | |
| S18.5 Effect homogeneity conditions hold | Untestable | **yes** | The effect differs across adults (it varies with `female` and the person's underlying health), so the complier effect is not the population effect. | `effect_i = 1.06 + 0.65·X2 + 0.47·U + 0.0·R + 0.0·(Y0_i − mean)` | {"tau_x2": 0.65, "tau_u": 0.47, "tau_r": 0.0, "tau_rank": 0.0} | description |
| S18.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S18.7 No interference between units | Untestable | no | | | | |

### S19 IV with full support

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S19.1 Instrument affects treatment | Testable | **yes** | `lottery_win` does not change who gets `medicaid`: treatment was assigned at random. | `no Z term in the treatment equation` | {"t_mode": "random", "t_z": 1.16} | data |
| S19.2 Treatment probability reaches 0 and 1 across instrument values | Testable | **yes** | At every value of `lottery_win` some adults take `medicaid` and some do not; the treatment probability never reaches 0 or 1. | `0 < P(T=1 | Z=z) < 1 for all z` | {"z_kind": "binary", "t_z": 1.16} | data |
| S19.3 Instrument is as good as random | Untestable | no | | | | |
| S19.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S19.5 Monotonicity: no defiers | Untestable | no | | | | |
| S19.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S19.7 No interference between units | Untestable | no | | | | |

### S32 RDD with strong assumptions

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S32.1 Treatment or its probability jumps at the cutoff | Testable | **yes** | The chance of `medicaid` does not change at the cutoff of `income_gap`. | `no cutoff term in the treatment equation` | {"t_mode": "random", "t_e": 1.26} | data |
| S32.2 Potential outcomes are continuous at the cutoff | Untestable | no | | | | |
| S32.3 No precise manipulation of the score | Untestable | no | | | | |
| S32.4 Constant effects, conditional independence, or a correct extrapolation model | Untestable | **yes** | The effect differs across adults (it varies with `female` and the person's underlying health), so the effect at the cutoff does not extend to adults away from it. | `effect_i = 1.06 + 0.65·X2 + 0.47·U + 0.0·R` | {"tau_x2": 0.65, "tau_u": 0.47, "tau_r": 0.0} | description |
| S32.5 No other treatment changes at the same cutoff | Untestable | no | | | | |
| S32.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S32.7 No interference between units | Untestable | no | | | | |

### S39 DiD with strong assumptions

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S39.1 Observed group composition is stable over time | Testable | no | | | | |
| S39.2 Parallel trends without treatment | Untestable | no | | | | |
| S39.3 No anticipation | Untestable | **yes** | `health_base` was measured after `medicaid` was known, and treated adults had already responded. | `Ypre += 0.67·T` | {"ant": 0.67} | description |
| S39.4 An assumption extends effects from the treated to the untreated | Untestable | **yes** | The effect differs between the kinds of adults that take `medicaid` and those that do not, so the effect on the treated does not extend to the rest. | `effect_i = 1.06 + 0.65·X2 + 0.47·U` | {"tau_x2": 0.65, "tau_u": 0.47} | description |
| S39.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S39.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S13 Surrogate index | `health_12m` is recorded for the same adults as `medicaid`; there is no experimental sample with only short-term outcomes. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | Identifies a different estimand (CATE), not the one asked for. |
| S30 Fuzzy RDD | Identifies a different estimand (LATE), not the one asked for. |
| S31 Local randomization RDD | Identifies a different estimand (CATE), not the one asked for. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per adult and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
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

- first_stage_F (Z on T): 0.3
- P(T=1 | Z off): 0.512
- P(T=1 | Z on): 0.503
- jump in P(T) at the cutoff (|R| < 0.25): -0.019
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 1.04
- effect of T on M (difference in means): 1.046
- baseline outcome gap, treated minus untreated: 0.668

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
S ~ Bernoulli(σ(1.15·2(X2 − 0.45)))  (1 = source trial);  T ~ Bernoulli(0.5)
L = 0.61·T + 0.5·X1 + N(0,1)
M = 0.73·T + 0.4·X1 + 0·U + 0.6·W + 0.5·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.92·U + 0.75·W + 0.46·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.58·L + 0.45·M + εy
effect_i = 1.06 + 0.65·X2 + 0.47·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.92 − 0)·U + 0·W + (0.46 − 0)·Rf + 0.67·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.35·C1
Y0part and Ypre += 0.6·C1
irrelevant covariates N1 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Survey and administrative records from a state lottery that offered public health insurance to low-income uninsured adults. The data contain 6,000 rows.

`age`, `female`, `income_fpl`, `bmi` and `sbp` were recorded at baseline, before `medicaid`. `income_gap` measures how far the adult's income was below the programme's eligibility line, which sits at 0.0. `lottery_win` records whether the adult was selected in the coverage lottery. It was determined by chance. The data combine two groups (`in_lottery`): a trial (`in_lottery` = 1), in which `medicaid` was assigned by lottery and `health_12m` was recorded, and a second population (`in_lottery` = 0) for which only baseline measurements are available. The question concerns the second population. `doctor_visits` also depended on the person's habits of seeking care, which was not recorded and which also shapes `health_12m`. `health_base` is the same outcome as `health_12m`, measured once earlier; adults learned their `medicaid` status before it was measured. `new_diagnoses` and `doctor_visits` were measured after `medicaid` began and before `health_12m`. `satisfaction` was recorded at the follow-up, at the same time as `health_12m`. Apart from its effect on `medicaid`, `lottery_win` has no effect on `health_12m`. Nothing else changes for adults at the cutoff of `income_gap`. Without `medicaid`, the change from `health_base` to `health_12m` would on average have been the same for adults that took `medicaid` as for comparable adults that did not.

The effect differs across adults (it varies with `female` and the person's underlying health), so the effect at the cutoff does not extend to adults away from it. `medicaid` changes `health_12m` through routes other than `doctor_visits`, including through `new_diagnoses`. The effect differs across adults (it varies with `female` and the person's underlying health), so the complier effect is not the population effect. The effect differs between the kinds of adults that take `medicaid` and those that do not, so the effect on the treated does not extend to the rest. `health_base` was measured after `medicaid` was known, and treated adults had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income_fpl` | household income, % of the poverty line |
| `bmi` | body-mass index |
| `sbp` | systolic blood pressure, mmHg |
| `income_gap` | income below the eligibility line, % of the poverty line |
| `lottery_win` | selected in the coverage lottery (1 = yes) |
| `medicaid` | enrolled in public insurance (1 = yes) |
| `new_diagnoses` | new chronic-condition diagnoses score |
| `doctor_visits` | outpatient visits in the past six months |
| `health_base` | self-rated health score at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_12m` | self-rated health score at 12 months |
| `in_lottery` | in the lottery sample (1) or the statewide survey (0) |

## Question

What is the average effect of enrolment in public insurance on self-rated health score at 12 months across all adults in the second population (the adults who were not in the trial)?

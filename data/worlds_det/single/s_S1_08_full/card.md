# s_S1_08_full: S1 for ATE

**PASSED** verification after 1 attempt(s). Domain: savings_poor. Archetype: xs. Generated deterministically by `idbench.det` (seed 448029397, replicate 8); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S1** Randomization |
| Question | What is the average effect of using a savings box on preventive health spending across all people? |
| Truth | 8.0635 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | S7 |
| Violated / absent | 4 / 32 |

## Target

- **S1 Randomization**: estimate 8.302 (SE 0.285), z = 0.84. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | **target** |  | 8.302 | 0.285 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 8.175 | 0.224 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | violated | S14.3, S14.5 | 3.830 | 0.161 | 8.74 |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 22.590 | 504.280 | — |
| S18 IV with homogeneity | violated | S18.1, S18.5 | 22.590 | 504.280 | 0.01 (imprecise) |
| S19 IV with full support | violated | S19.1, S19.2 | 22.590 | 504.280 | 0.01 (imprecise) |
| S20 IV with no always-takers | absent |  | 22.590 | 504.280 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 13.338 | 11.909 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 5.664 | 0.165 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | violated | S39.3, S39.4 | 5.664 | 0.165 | 4.85 |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 3.091 | 0.273 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 4.828 | 0.214 | — |
| S51 Imai et al. sequential ignorability | absent |  | 3.698 | 0.225 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | 1.814 | 0.135 | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S7**: Randomization implies conditional exchangeability, so backdoor adjustment (with any baseline set) holds too.

## How each strategy was violated

### S14 Front-door adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S14.1 Treatment affects the mediator | Testable | no | | | | |
| S14.2 Positivity for treatment and mediator | Testable | no | | | | |
| S14.3 Mediator fully carries the effect | Untestable | **yes** | `used_box` changes `health_spend` through routes other than `savings`, including through `earmarked`. | `Y += T·(0.87 + …) in addition to 0.49·M` | {"tau": 0.87, "l_t": 0.71, "l_y": 0.48} | description |
| S14.4 No unmeasured treatment-mediator confounding | Untestable | no | | | | |
| S14.5 No unmeasured mediator-outcome confounding, given treatment | Untestable | **yes** | The person's present bias, which was not recorded, moves both `savings` and `health_spend`. | `M += 0.61·W ;  Y += 0.66·W` | {"m_w": 0.61, "y_w": 0.66} | description |
| S14.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S14.7 No interference between units | Untestable | no | | | | |

### S18 IV with homogeneity

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S18.1 Instrument affects treatment | Testable | **yes** | `offered_box` does not change who gets `used_box`: treatment was assigned at random. | `no Z term in the treatment equation` | {"t_mode": "random", "t_z": 1.41} | data |
| S18.2 Instrument is as good as random | Untestable | no | | | | |
| S18.3 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S18.4 Monotonicity: no defiers | Untestable | no | | | | |
| S18.5 Effect homogeneity conditions hold | Untestable | **yes** | The effect differs across people (it varies with `female` and the person's self-control), so the complier effect is not the population effect. | `effect_i = 0.87 + 0.61·X2 + 0.4·U + 0.0·R + 0.0·(Y0_i − mean)` | {"tau_x2": 0.61, "tau_u": 0.4, "tau_r": 0.0, "tau_rank": 0.0} | description |
| S18.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S18.7 No interference between units | Untestable | no | | | | |

### S19 IV with full support

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S19.1 Instrument affects treatment | Testable | **yes** | `offered_box` does not change who gets `used_box`: treatment was assigned at random. | `no Z term in the treatment equation` | {"t_mode": "random", "t_z": 1.41} | data |
| S19.2 Treatment probability reaches 0 and 1 across instrument values | Testable | **yes** | At every value of `offered_box` some people take `used_box` and some do not; the treatment probability never reaches 0 or 1. | `0 < P(T=1 | Z=z) < 1 for all z` | {"z_kind": "binary", "t_z": 1.41} | data |
| S19.3 Instrument is as good as random | Untestable | no | | | | |
| S19.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S19.5 Monotonicity: no defiers | Untestable | no | | | | |
| S19.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S19.7 No interference between units | Untestable | no | | | | |

### S39 DiD with strong assumptions

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S39.1 Observed group composition is stable over time | Testable | no | | | | |
| S39.2 Parallel trends without treatment | Untestable | no | | | | |
| S39.3 No anticipation | Untestable | **yes** | `emerg_prev` was measured after `used_box` was known, and treated people had already responded. | `Ypre += 0.64·T` | {"ant": 0.64} | description |
| S39.4 An assumption extends effects from the treated to the untreated | Untestable | **yes** | The effect differs between the kinds of people that take `used_box` and those that do not, so the effect on the treated does not extend to the rest. | `effect_i = 0.87 + 0.61·X2 + 0.4·U` | {"tau_x2": 0.61, "tau_u": 0.4} | description |
| S39.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S39.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All people come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `health_spend` is recorded for the same people as `used_box`; there is no experimental sample with only short-term outcomes. |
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

- first_stage_F (Z on T): 1.4
- P(T=1 | Z off): 0.518
- P(T=1 | Z on): 0.503
- effect of T on M (difference in means): 1.095
- baseline outcome gap, treated minus untreated: 0.654

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T ~ Bernoulli(0.52)
L = 0.71·T + 0.5·X1 + N(0,1)
M = 0.75·T + 0.4·X1 + 0·U + 0.61·W + 0.47·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.85·U + 0.66·W + 0.54·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.48·L + 0.49·M + εy
effect_i = 0.87 + 0.61·X2 + 0.4·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.85 − 0)·U + 0·W + (0.54 − 0)·Rf + 0.64·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.47·C1 + -0.36·C2 + 0.4·C3 + -0.34·C4
Y0part and Ypre += 0.49·C1 + 0.52·C2 + 0.56·C3 + 0.52·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A rural savings experiment that offered simple boxes and locked boxes for health savings. The data contain 6,000 rows.

`age`, `female`, `income`, `livestock`, `land_acres`, `mobile_phone`, `hh_members`, `roof_metal`, `head_school` and `dist_market` were recorded at baseline, before `used_box`. `offered_box` records whether the person was offered a savings box. It was determined by chance. `used_box` was assigned by a computer-generated lottery. `savings` also depended on the person's present bias, which was not recorded and which also shapes `health_spend`. `emerg_prev` is the same outcome as `health_spend`, measured once earlier; people learned their `used_box` status before it was measured. `earmarked` and `savings` were measured after `used_box` began and before `health_spend`. `savings_followup` was recorded at the follow-up, at the same time as `health_spend`. Apart from its effect on `used_box`, `offered_box` has no effect on `health_spend`. Without `used_box`, the change from `emerg_prev` to `health_spend` would on average have been the same for people that took `used_box` as for comparable people that did not.

The effect differs across people (it varies with `female` and the person's self-control), so the complier effect is not the population effect. `emerg_prev` was measured after `used_box` was known, and treated people had already responded. `used_box` changes `health_spend` through routes other than `savings`, including through `earmarked`. The effect differs between the kinds of people that take `used_box` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income` | weekly income, $ |
| `livestock` | livestock units |
| `land_acres` | land owned, acres |
| `mobile_phone` | owns a mobile phone (1 = yes) |
| `hh_members` | household members |
| `roof_metal` | metal roof (1 = yes) |
| `head_school` | years of schooling of the household head |
| `dist_market` | km to the nearest market |
| `offered_box` | offered a savings box (1 = yes) |
| `used_box` | used the box (1 = yes) |
| `earmarked` | savings earmarked for health, % |
| `savings` | health savings, $ |
| `emerg_prev` | unaffordable emergencies before |
| `savings_followup` | savings at follow-up, $10s |
| `health_spend` | preventive health spending, $ |

## Question

What is the average effect of using a savings box on preventive health spending across all people?

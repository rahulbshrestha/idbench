# s_S20_07_full: S20 for ATT

**PASSED** verification after 1 attempt(s). Domain: savings_poor. Archetype: xs. Generated deterministically by `idbench.det` (seed 866861867, replicate 7); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S20** IV with no always-takers |
| Question | What is the average effect of using a savings box on preventive health spending among the people who actually received it? |
| Truth | 9.2636 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'nojump', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 33 |

## Target

- **S20 IV with no always-takers**: estimate 9.134 (SE 0.616), z = 0.21. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 13.727 | 0.381 | 3.91 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 12.812 | 0.376 | 3.14 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | violated | S14.3, S14.5 | 3.934 | 0.184 | 9.68 |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 9.134 | 0.616 | — |
| S18 IV with homogeneity | absent |  | 9.134 | 0.616 | — |
| S19 IV with full support | absent |  | 9.134 | 0.616 | — |
| S20 IV with no always-takers | **target** |  | 9.134 | 0.616 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 9.798 | 0.763 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | violated | S34.3 | 6.613 | 0.240 | 3.69 |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 6.613 | 0.240 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 7.832 | 0.306 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 5.949 | 0.242 | — |
| S51 Imai et al. sequential ignorability | absent |  | 6.169 | 0.231 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | 2.589 | 0.170 | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `used_box` was open only to people with `offered_box`, who chose whether to take it up. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "onesided", "t_u": 0.9} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The person's self-control, which was not recorded, raises both the chance of `used_box` and `health_spend`; {P1} and {P2} measure it only with error. | `T index += 0.9·U ;  Y += 1.1·U` | {"t_u": 0.9, "bu": 1.1} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S14 Front-door adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S14.1 Treatment affects the mediator | Testable | no | | | | |
| S14.2 Positivity for treatment and mediator | Testable | no | | | | |
| S14.3 Mediator fully carries the effect | Untestable | **yes** | `used_box` changes `health_spend` through routes other than `savings`, including through `earmarked`. | `Y += T·(1.03 + …) in addition to 0.45·M` | {"tau": 1.03, "l_t": 0.61, "l_y": 0.45} | description |
| S14.4 No unmeasured treatment-mediator confounding | Untestable | no | | | | |
| S14.5 No unmeasured mediator-outcome confounding, given treatment | Untestable | **yes** | The person's present bias, which was not recorded, moves both `savings` and `health_spend`. | `M += 0.64·W ;  Y += 0.68·W` | {"m_w": 0.64, "y_w": 0.68} | description |
| S14.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S14.7 No interference between units | Untestable | no | | | | |

### S34 DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S34.1 Observed group composition is stable over time | Testable | no | | | | |
| S34.2 Parallel trends without treatment | Untestable | no | | | | |
| S34.3 No anticipation | Untestable | **yes** | `emerg_prev` was measured after `used_box` was known, and treated people had already responded. | `Ypre += 0.71·T` | {"ant": 0.71} | description |
| S34.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S34.5 No interference between units | Untestable | no | | | | |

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
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S35 Staggered DiD | There are two outcome measurements per person and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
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

- first_stage_F (Z on T): 2483.4
- P(T=1 | Z off): 0.0
- P(T=1 | Z on): 0.455
- effect of T on M (difference in means): 1.299
- baseline outcome gap, treated minus untreated: 1.681

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = Z · 1{-0.22 + 0.8(0.6·X1 + X2 − 0.45) + 0.9·U + 0(E − 0.5) + logistic > 0}
L = 0.61·T + 0.5·X1 + N(0,1)
M = 0.83·T + 0.4·X1 + 0·U + 0.64·W + 0.55·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.1·U + 0.68·W + 0.48·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.45·L + 0.45·M + εy
effect_i = 1.03 + 0.57·X2 + 0.47·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.1 − 0)·U + 0·W + (0.48 − 0)·Rf + 0.71·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.4·C1
Y0part and Ypre += 0.48·C1
irrelevant covariates N1 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A rural savings experiment that offered simple boxes and locked boxes for health savings. The data contain 6,000 rows.

`age`, `female`, `income`, `livestock` and `roof_metal` were recorded at baseline, before `used_box`. `offered_box` records whether the person was offered a savings box. It was determined by chance. `used_box` was available only to people that received `offered_box`; those people chose whether to take it up, taking account of `age`, `female` and `livestock`. The choice also depended on the person's self-control, which was not recorded. `savings` also depended on the person's present bias, which was not recorded and which also shapes `health_spend`. `emerg_prev` is the same outcome as `health_spend`, measured once earlier; people learned their `used_box` status before it was measured. `earmarked` and `savings` were measured after `used_box` began and before `health_spend`. `savings_followup` was recorded at the follow-up, at the same time as `health_spend`. Apart from its effect on `used_box`, `offered_box` has no effect on `health_spend`. No person is less likely to take `used_box` because of `offered_box`. Without `used_box`, the change from `emerg_prev` to `health_spend` would on average have been the same for people that took `used_box` as for comparable people that did not.

`used_box` changes `health_spend` through routes other than `savings`, including through `earmarked`. `emerg_prev` was measured after `used_box` was known, and treated people had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income` | weekly income, $ |
| `livestock` | livestock units |
| `roof_metal` | metal roof (1 = yes) |
| `offered_box` | offered a savings box (1 = yes) |
| `used_box` | used the box (1 = yes) |
| `earmarked` | savings earmarked for health, % |
| `savings` | health savings, $ |
| `emerg_prev` | unaffordable emergencies before |
| `savings_followup` | savings at follow-up, $10s |
| `health_spend` | preventive health spending, $ |

## Question

What is the average effect of using a savings box on preventive health spending among the people who actually received it?

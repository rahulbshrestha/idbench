# s_S1_00_full: S1 for ATE

**PASSED** verification after 1 attempt(s). Domain: summer_jobs. Archetype: xs. Generated deterministically by `idbench.det` (seed 342878951, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S1** Randomization |
| Question | What is the average effect of working in the summer-jobs programme on violent-crime arrests per 100 across all youths? |
| Truth | 1.9966 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | S7 |
| Violated / absent | 3 / 33 |

## Target

- **S1 Randomization**: estimate 1.914 (SE 0.073), z = 1.14. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | **target** |  | 1.914 | 0.073 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 1.941 | 0.061 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | violated | S14.3, S14.5 | 1.090 | 0.041 | 7.43 |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | -6.231 | 53.127 | — |
| S18 IV with homogeneity | violated | S18.1, S18.5 | -6.231 | 53.127 | 0.05 (imprecise) |
| S19 IV with full support | violated | S19.1, S19.2 | -6.231 | 53.127 | 0.05 (imprecise) |
| S20 IV with no always-takers | absent |  | -6.231 | 53.127 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | -1.167 | 3.319 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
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
| S49 Randomized treatment and mediator | absent |  | 0.506 | 0.064 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 0.955 | 0.056 | — |
| S51 Imai et al. sequential ignorability | absent |  | 0.771 | 0.059 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | — | — | — |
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
| S14.3 Mediator fully carries the effect | Untestable | **yes** | `worked` changes `violent_arrests` through routes other than `work_hours`, including through `school_days`. | `Y += T·(0.89 + …) in addition to 0.55·M` | {"tau": 0.89, "l_t": 0.57, "l_y": 0.57} | description |
| S14.4 No unmeasured treatment-mediator confounding | Untestable | no | | | | |
| S14.5 No unmeasured mediator-outcome confounding, given treatment | Untestable | **yes** | The youth's peer network, which was not recorded, moves both `work_hours` and `violent_arrests`. | `M += 0.63·W ;  Y += 0.84·W` | {"m_w": 0.63, "y_w": 0.84} | description |
| S14.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S14.7 No interference between units | Untestable | no | | | | |

### S18 IV with homogeneity

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S18.1 Instrument affects treatment | Testable | **yes** | `lottery` does not change who gets `worked`: treatment was assigned at random. | `no Z term in the treatment equation` | {"t_mode": "random", "t_z": 1.4} | data |
| S18.2 Instrument is as good as random | Untestable | no | | | | |
| S18.3 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S18.4 Monotonicity: no defiers | Untestable | no | | | | |
| S18.5 Effect homogeneity conditions hold | Untestable | **yes** | The effect differs across youths (it varies with `male` and the youth's exposure to risk), so the complier effect is not the population effect. | `effect_i = 0.89 + 0.48·X2 + 0.5·U + 0.0·R + 0.0·(Y0_i − mean)` | {"tau_x2": 0.48, "tau_u": 0.5, "tau_r": 0.0, "tau_rank": 0.0} | description |
| S18.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S18.7 No interference between units | Untestable | no | | | | |

### S19 IV with full support

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S19.1 Instrument affects treatment | Testable | **yes** | `lottery` does not change who gets `worked`: treatment was assigned at random. | `no Z term in the treatment equation` | {"t_mode": "random", "t_z": 1.4} | data |
| S19.2 Treatment probability reaches 0 and 1 across instrument values | Testable | **yes** | At every value of `lottery` some youths take `worked` and some do not; the treatment probability never reaches 0 or 1. | `0 < P(T=1 | Z=z) < 1 for all z` | {"z_kind": "binary", "t_z": 1.4} | data |
| S19.3 Instrument is as good as random | Untestable | no | | | | |
| S19.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S19.5 Monotonicity: no defiers | Untestable | no | | | | |
| S19.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S19.7 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All youths come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `violent_arrests` is recorded for the same youths as `worked`; there is no experimental sample with only short-term outcomes. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `violent_arrests` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per youth and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `violent_arrests` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are youth-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are youth-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are youth-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S55 IV mediation | No separate instrument for a mediator is recorded. |
| S56 DiD mediation | `violent_arrests` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 0.3
- P(T=1 | Z off): 0.521
- P(T=1 | Z on): 0.527
- effect of T on M (difference in means): 1.024

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T ~ Bernoulli(0.52)
L = 0.57·T + 0.5·X1 + N(0,1)
M = 0.75·T + 0.4·X1 + 0·U + 0.63·W + 0.49·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.14·U + 0.84·W + 0.44·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.57·L + 0.55·M + εy
effect_i = 0.89 + 0.48·X2 + 0.5·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.14 − 0)·U + 0·W + (0.44 − 0)·Rf + 0.63·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.35·C1 + -0.45·C2 + 0.47·C3
Y0part and Ypre += 0.55·C1 + 0.58·C2 + 0.43·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A city summer-jobs programme that admitted applicants by lottery, followed with arrest records. The data contain 6,000 rows.

`age`, `male`, `gpa`, `age_first_arrest`, `employed_before`, `household_income`, `prior_arrests` and `neighbourhood_crime` were recorded at baseline, before `worked`. `lottery` records whether the youth won a programme slot. It was determined by chance. `worked` was assigned by a computer-generated lottery. `work_hours` also depended on the youth's peer network, which was not recorded and which also shapes `violent_arrests`. `school_days` and `work_hours` were measured after `worked` began and before `violent_arrests`. `police_contacts` was recorded at the follow-up, at the same time as `violent_arrests`. Apart from its effect on `worked`, `lottery` has no effect on `violent_arrests`.

`worked` changes `violent_arrests` through routes other than `work_hours`, including through `school_days`. The effect differs across youths (it varies with `male` and the youth's exposure to risk), so the complier effect is not the population effect.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `male` | male (1 = yes) |
| `gpa` | grade-point average |
| `age_first_arrest` | age at first arrest |
| `employed_before` | employed in the year before (1 = yes) |
| `household_income` | household income, $1000s |
| `prior_arrests` | prior arrests |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `lottery` | won a programme slot (1 = yes) |
| `worked` | worked in the programme (1 = yes) |
| `school_days` | school days attended next year |
| `work_hours` | hours worked in the following year |
| `police_contacts` | police contacts after baseline |
| `violent_arrests` | violent-crime arrests per 100 |

## Question

What is the average effect of working in the summer-jobs programme on violent-crime arrests per 100 across all youths?

# n_NDE_03_full:  for NDE

**PASSED** verification after 1 attempt(s). Domain: lentils. Archetype: xs. Generated deterministically by `idbench.det` (seed 1178859340, replicate 3); no language model was used.

| Field | Value |
|---|---|
| Estimand | **NDE**: Natural Direct Effect (NDE) |
| Target strategies |  |
| Question | What is the average effect of full immunisation on child health index at 24 months that does not run through camp visits attended, that is, with camp visits attended kept at the value it would take without the treatment? |
| Truth | 17.2498 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'manip', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 34 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 40.657 | 0.793 | 9.84 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 33.571 | 0.608 | 8.95 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 10.310 | 0.439 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | -61.445 | 653.862 | — |
| S18 IV with homogeneity | absent |  | -61.445 | 653.862 | — |
| S19 IV with full support | absent |  | -61.445 | 653.862 | — |
| S20 IV with no always-takers | absent |  | -61.445 | 653.862 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 10.906 | 33.117 | — |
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
| S49 Randomized treatment and mediator | absent |  | 24.836 | 0.587 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 23.836 | 0.488 | — |
| S51 Imai et al. sequential ignorability | violated | S51.2, S51.3, S51.5 | 22.570 | 0.589 | 3.01 |
| S55 IV mediation | violated | S55.1, S55.2 | -14.301 | 1422.532 | 0.01 (imprecise) |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `full_immun` was chosen by the people involved; it depends on `mother_school`, `girl`, `bmi`, `insured_before`, `sbp` and `smoker`, and on the family's health awareness. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 1.02} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The family's health awareness, which was not recorded, raises both the chance of `full_immun` and `health_24m`; {P1} and {P2} measure it only with error. | `T index += 1.02·U ;  Y += 0.84·U` | {"t_u": 1.02, "bu": 0.84} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S51 Imai et al. sequential ignorability

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S51.1 Positivity for treatment and mediator | Testable | no | | | | |
| S51.2 Treatment is unconfounded given X | Untestable | **yes** | The family's health awareness, which was not recorded, raises both the chance of `full_immun` and `health_24m`; {P1} and {P2} measure it only with error. | `T index += 1.02·U ;  Y += 0.84·U` | {"t_u": 1.02, "bu": 0.84} | description |
| S51.3 Mediator is unconfounded given treatment and X | Untestable | **yes** | The family's trust in health workers, which was not recorded, moves both `camp_visits` and `health_24m`. | `M += 0.77·W ;  Y += 0.83·W` | {"m_w": 0.77, "y_w": 0.83} | description |
| S51.4 Cross-world independence: Y(t, m) ⫫ M(t′) | X | Untestable | no | | | | |
| S51.5 No mediator-outcome confounder is affected by treatment | Untestable | **yes** | `worker_contacts` is changed by `full_immun` and then affects both `camp_visits` and `health_24m`: a mediator-outcome confounder that treatment itself moves. | `L = 0.55·T + … ;  M += 0.42·L ;  Y += 0.47·L` | {"l_t": 0.55, "l_m": 0.42, "l_y": 0.47} | description |
| S51.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S51.7 No interference between units | Untestable | no | | | | |

### S55 IV mediation

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S55.1 Instrument affects treatment | Testable | **yes** | `incentive_village` does not change who gets `full_immun`: `full_immun` was chosen by the people involved; it depends on `mother_school`, `girl`, `bmi`, `insured_before`, `sbp` and `smoker`, and on the family's health awareness. | `no Z term in the treatment equation` | {"t_mode": "index", "t_z": 0.0} | data |
| S55.2 A second instrument affects the mediator | Testable | **yes** | `reminder_card` does not move `camp_visits`. | `no Z2 term in the mediator equation` | {"m_z2": 0.0} | data |
| S55.3 Instrument is as good as random | Untestable | no | | | | |
| S55.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S55.5 The mediator's instrument is as good as random and affects the outcome only through the mediator | Untestable | no | | | | |
| S55.6 Monotonicity: no defiers | Untestable | no | | | | |
| S55.7 The mediator responds to its instrument in the same direction for everyone | Untestable | no | | | | |
| S55.8 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S55.9 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All children come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `health_24m` is recorded for the same children as `full_immun`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `health_24m` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per child and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `health_24m` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are child-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are child-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are child-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S56 DiD mediation | `health_24m` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 0.2
- P(T=1 | Z off): 0.412
- P(T=1 | Z on): 0.417
- effect of T on M (difference in means): 1.204
- first_stage_F (Z2 on M): 0.1

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.16 + 0.7(0.6·X1 + X2 − 0.45) + 1.02·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.55·T + 0.5·X1 + N(0,1)
M = 0.75·T + 0.4·X1 + 0·U + 0.77·W + 0.42·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.84·U + 0.83·W + 0.5·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.47·L + 0.54·M + εy
effect_i = 1.17 + 0.66·X2 + 0.59·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.84 − 0.53)·U + 0·W + (0.5 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.41·C1 + -0.35·C2 + 0.48·C3 + -0.39·C4
Y0part and Ypre += 0.57·C1 + 0.55·C2 + 0.4·C3 + 0.44·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Village immunisation camps in a rural district, some of which gave families a bag of lentils for each completed vaccine. The data contain 6,000 rows.

`mother_school`, `girl`, `camp_km`, `bmi`, `insured_before`, `sbp`, `smoker`, `n_meds`, `household_size` and `distance_km` were recorded at baseline, before `full_immun`. `incentive_village` records whether the camp in the child's village offered lentils. It was determined by chance. `reminder_card` records whether the child received a separate reminder aimed at `camp_visits`, assigned by a separate lottery. `full_immun` was chosen by the children and the staff working with them; the choice took account of `mother_school`, `girl`, `bmi`, `insured_before`, `sbp` and `smoker`. The choice also depended on the family's health awareness, which was not recorded. `camp_visits` also depended on the family's trust in health workers, which was not recorded and which also shapes `health_24m`. `worker_contacts` and `camp_visits` were measured after `full_immun` began and before `health_24m`. `satisfaction` was recorded at the follow-up, at the same time as `health_24m`. Apart from its effect on `full_immun`, `incentive_village` has no effect on `health_24m`. No child is less likely to take `full_immun` because of `incentive_village`. Apart from its effect on `camp_visits`, `reminder_card` has no effect on `health_24m`.

`worker_contacts` is changed by `full_immun` and then affects both `camp_visits` and `health_24m`: a mediator-outcome confounder that treatment itself moves.

## Variables

| Column | Meaning |
|---|---|
| `mother_school` | mother's years of schooling |
| `girl` | girl (1 = yes) |
| `camp_km` | km to the immunisation camp |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `smoker` | current smoker (1 = yes) |
| `n_meds` | regular medications |
| `household_size` | household members |
| `distance_km` | km to the nearest clinic |
| `incentive_village` | village camp offered lentils (1 = yes) |
| `reminder_card` | family got a card with camp dates (1 = yes) |
| `full_immun` | fully immunised (1 = yes) |
| `worker_contacts` | health-worker contacts |
| `camp_visits` | camp visits attended |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_24m` | child health index at 24 months |

## Question

What is the average effect of full immunisation on child health index at 24 months that does not run through camp visits attended, that is, with camp visits attended kept at the value it would take without the treatment?

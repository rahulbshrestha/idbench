# hm_CDE_01_full: S50 + S55 for CDE

**PASSED** verification after 1 attempt(s). Domain: lentils. Archetype: xs. Generated deterministically by `idbench.det` (seed 4274809382, replicate 1); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CDE**: Controlled Direct Effect (CDE) |
| Target strategies | **S50** No unmeasured treatment or mediator confounding, **S55** IV mediation |
| Question | If camp visits attended were held at 5.3 for everyone, what would be the average effect of full immunisation on child health index at 24 months? |
| Truth | 15.2080 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'other', 'did': 'ant'} |
| Also hold (logically implied) | S7 |
| Violated / absent | 2 / 33 |

## Target

- **S50 No unmeasured treatment or mediator confounding**: estimate 15.106 (SE 1.276), z = 0.08. Every assumption holds.
- **S55 IV mediation**: estimate 16.313 (SE 3.415), z = 0.32. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 30.745 | 1.605 | 3.23 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 21.668 | 1.193 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 8.395 | 0.596 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 18.566 | 5.324 | — |
| S18 IV with homogeneity | absent |  | 18.566 | 5.324 | — |
| S19 IV with full support | absent |  | 18.566 | 5.324 | — |
| S20 IV with no always-takers | absent |  | 18.566 | 5.324 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 13.896 | 7.082 | — |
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
| S49 Randomized treatment and mediator | violated | S49.2 | 15.253 | 1.782 | 0.01 ⚠ close to truth |
| S50 No unmeasured treatment or mediator confounding | **target** |  | 15.106 | 1.276 | — |
| S51 Imai et al. sequential ignorability | absent |  | 11.159 | 1.237 | — |
| S55 IV mediation | **target** |  | 16.313 | 3.415 | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S7**: Treatment is unconfounded given the covariates; this identifies the total effect only.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `full_immun` was chosen by the people involved; it depends on `mother_school`, `girl`, `distance_km`, `sbp`, `household_size`, `n_meds` and `incentive_village`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S49 Randomized treatment and mediator

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S49.1 Each treatment and mediator combination occurs | Testable | no | | | | |
| S49.2 Treatment and mediator were randomly assigned | By design | **yes** | `camp_visits` was not assigned at random; it follows from `full_immun`, `mother_school`, `worker_contacts` and unrecorded factors. Treatment was not randomized: `full_immun` was chosen by the people involved; it depends on `mother_school`, `girl`, `distance_km`, `sbp`, `household_size`, `n_meds` and `incentive_village`. | `M = m_t·T + 0.4·X1 + m_w·W + l_m·L + noise` | {"m_mode": "natural", "t_mode": "index"} | description |
| S49.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S49.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S49.5 No interference between units | Untestable | no | | | | |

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
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S56 DiD mediation | `health_24m` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 181.4
- P(T=1 | Z off): 0.286
- P(T=1 | Z on): 0.613
- effect of T on M (difference in means): 1.406
- first_stage_F (Z2 on M): 130.9

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.23 + 0.67(0.6·X1 + X2 − 0.45) + 0·U + 1.61·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.68·T + 0.5·X1 + N(0,1)
M = 0.91·T + 0.4·X1 + 0·U + 0·W + 0.47·L + 0.84·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.18·U + 0.65·W + 0.47·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.56·L + 0.58·M + εy
effect_i = 1.14 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.18 − 0)·U + 0·W + (0.47 − 0)·Rf + 0.305·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.45·C1 + -0.35·C2 + 0.36·C3 + -0.39·C4
Y0part and Ypre += 0.46·C1 + 0.59·C2 + 0.42·C3 + 0.43·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.5·(X1² − 1);  Y0part and Ypre += 0.92·(X1² − 1) + 0.92·X3·(X2 − 0.45)
```

## Description the tested model sees

Village immunisation camps in a rural district, some of which gave families a bag of lentils for each completed vaccine. The data contain 1,500 rows.

`mother_school`, `girl`, `camp_km`, `distance_km`, `sbp`, `household_size`, `n_meds`, `smoker`, `insured_before` and `bmi` were recorded at baseline, before `full_immun`. `incentive_village` records whether the camp in the child's village offered lentils. It was determined by chance. `reminder_card` records whether the child received a separate reminder aimed at `camp_visits`, assigned by a separate lottery. `full_immun` was chosen by the children and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `worker_contacts` and `camp_visits` were measured after `full_immun` began and before `health_24m`. `satisfaction` comes from the follow-up survey. Apart from its effect on `full_immun`, `incentive_village` has no effect on `health_24m`. No child is less likely to take `full_immun` because of `incentive_village`. `full_immun` has the same effect on `health_24m` for every child. Nothing unrecorded affects both `camp_visits` and `health_24m`. Apart from its effect on `camp_visits`, `reminder_card` has no effect on `health_24m`.

Treatment was not randomized: `full_immun` was chosen by the people involved; it depends on `mother_school`, `girl`, `distance_km`, `sbp`, `household_size`, `n_meds` and `incentive_village`. `camp_visits` was not assigned at random; it follows from `full_immun`, `mother_school`, `worker_contacts` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `mother_school` | mother's years of schooling |
| `girl` | girl (1 = yes) |
| `camp_km` | km to the immunisation camp |
| `distance_km` | km to the nearest clinic |
| `sbp` | systolic blood pressure, mmHg |
| `household_size` | household members |
| `n_meds` | regular medications |
| `smoker` | current smoker (1 = yes) |
| `insured_before` | insured in the year before (1 = yes) |
| `bmi` | body-mass index |
| `incentive_village` | village camp offered lentils (1 = yes) |
| `reminder_card` | family got a card with camp dates (1 = yes) |
| `full_immun` | fully immunised (1 = yes) |
| `worker_contacts` | health-worker contacts |
| `camp_visits` | camp visits attended |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `health_24m` | child health index at 24 months |

## Question

If camp visits attended were held at 5.3 for everyone, what would be the average effect of full immunisation on child health index at 24 months?

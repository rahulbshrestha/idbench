# m_CDE_05_full: S50 + S55 for CDE

**PASSED** verification after 1 attempt(s). Domain: deep_canvass. Archetype: xs. Generated deterministically by `idbench.det` (seed 2637252164, replicate 5); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CDE**: Controlled Direct Effect (CDE) |
| Target strategies | **S50** No unmeasured treatment or mediator confounding, **S55** IV mediation |
| Question | If perspective-taking score were held at 5.7 for everyone, what would be the average effect of having the full canvassing conversation on feeling thermometer at 3 months? |
| Truth | 22.5000 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'other', 'did': 'ant'} |
| Also hold (logically implied) | S7 |
| Violated / absent | 2 / 33 |

## Target

- **S50 No unmeasured treatment or mediator confounding**: estimate 22.830 (SE 1.197), z = 0.28. Every assumption holds.
- **S55 IV mediation**: estimate 18.572 (SE 2.661), z = 1.48. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 46.585 | 1.352 | 5.94 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 32.839 | 1.233 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 13.618 | 0.652 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 34.769 | 3.868 | — |
| S18 IV with homogeneity | absent |  | 34.769 | 3.868 | — |
| S19 IV with full support | absent |  | 34.769 | 3.868 | — |
| S20 IV with no always-takers | absent |  | 34.769 | 3.868 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 31.314 | 5.301 | — |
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
| S49 Randomized treatment and mediator | violated | S49.2 | 21.478 | 1.311 | 0.26 ⚠ close to truth |
| S50 No unmeasured treatment or mediator confounding | **target** |  | 22.830 | 1.197 | — |
| S51 Imai et al. sequential ignorability | absent |  | 17.849 | 1.064 | — |
| S55 IV mediation | **target** |  | 18.572 | 2.661 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `conversation` was chosen by the people involved; it depends on `age`, `woman`, `news_trust`, `ideology`, `religious` and `assigned`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S49 Randomized treatment and mediator

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S49.1 Each treatment and mediator combination occurs | Testable | no | | | | |
| S49.2 Treatment and mediator were randomly assigned | By design | **yes** | `perspective` was not assigned at random; it follows from `conversation`, `age`, `recall` and unrecorded factors. Treatment was not randomized: `conversation` was chosen by the people involved; it depends on `age`, `woman`, `news_trust`, `ideology`, `religious` and `assigned`. | `M = m_t·T + 0.4·X1 + m_w·W + l_m·L + noise` | {"m_mode": "natural", "t_mode": "index"} | description |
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
| S12 Transportability | All voters come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `therm` is recorded for the same voters as `conversation`; there is no experimental sample with only short-term outcomes. |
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
| S34 DiD | `therm` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per voter and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `therm` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are voter-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are voter-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are voter-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S56 DiD mediation | `therm` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 715.9
- P(T=1 | Z off): 0.325
- P(T=1 | Z on): 0.651
- effect of T on M (difference in means): 1.299
- first_stage_F (Z2 on M): 931.3

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.2 + 0.72(0.6·X1 + X2 − 0.45) + 0·U + 1.54·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.51·T + 0.5·X1 + N(0,1)
M = 0.86·T + 0.4·X1 + 0·U + 0·W + 0.49·L + 1.09·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.82·U + 0.82·W + 0.43·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.5·L + 0.47·M + εy
effect_i = 0.87 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.82 − 0)·U + 0·W + (0.43 − 0)·Rf + 0.63·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.44·C1 + -0.46·C2 + 0.37·C3
Y0part and Ypre += 0.55·C1 + 0.49·C2 + 0.6·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A door-to-door canvassing experiment about transgender rights with follow-up opinion surveys. The data contain 6,000 rows.

`age`, `woman`, `religiosity`, `news_trust`, `ideology`, `religious`, `foreign_born_share` and `income_band` were recorded at baseline, before `conversation`. `assigned` records whether the voter's household was assigned the canvassing script. It was determined by chance. `mailer` records whether the voter received a separate reminder aimed at `perspective`, assigned by a separate lottery. `conversation` was chosen by the voters and the staff working with them; the choice took account of `age`, `woman`, `news_trust`, `ideology`, `religious` and `assigned`. Nothing else entered the choice. `recall` and `perspective` were measured after `conversation` began and before `therm`. `followup_mood` was recorded at the follow-up, at the same time as `therm`. Apart from its effect on `conversation`, `assigned` has no effect on `therm`. No voter is less likely to take `conversation` because of `assigned`. `conversation` has the same effect on `therm` for every voter. Nothing unrecorded affects both `perspective` and `therm`. Apart from its effect on `perspective`, `mailer` has no effect on `therm`.

Treatment was not randomized: `conversation` was chosen by the people involved; it depends on `age`, `woman`, `news_trust`, `ideology`, `religious` and `assigned`. `perspective` was not assigned at random; it follows from `conversation`, `age`, `recall` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `woman` | woman (1 = yes) |
| `religiosity` | religiosity score |
| `news_trust` | trust in news media, 1–5 |
| `ideology` | self-placed ideology, 1–7 |
| `religious` | religious (1 = yes) |
| `foreign_born_share` | foreign-born share of the area, % |
| `income_band` | household income band, 1–10 |
| `assigned` | assigned the canvassing script (1 = yes) |
| `mailer` | received a follow-up mailer (1 = yes) |
| `conversation` | had the full conversation (1 = yes) |
| `recall` | recalled the conversation, 1–5 |
| `perspective` | perspective-taking score |
| `followup_mood` | mood at follow-up, 1–5 |
| `therm` | feeling thermometer at 3 months |

## Question

If perspective-taking score were held at 5.7 for everyone, what would be the average effect of having the full canvassing conversation on feeling thermometer at 3 months?

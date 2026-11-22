# hm_NDE_04_full: S51 + S55 for NDE

**PASSED** verification after 1 attempt(s). Domain: tax_code. Archetype: xs. Generated deterministically by `idbench.det` (seed 842567031, replicate 4); no language model was used.

| Field | Value |
|---|---|
| Estimand | **NDE**: Natural Direct Effect (NDE) |
| Target strategies | **S51** Imai et al. sequential ignorability, **S55** IV mediation |
| Question | What is the average effect of understanding the credit schedule on annual earnings that does not run through knowledge score, that is, with knowledge score kept at the value it would take without the treatment? |
| Truth | 6.7200 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'nojump', 'did': 'ant'} |
| Also hold (logically implied) | S7 |
| Violated / absent | 2 / 33 |

## Target

- **S51 Imai et al. sequential ignorability**: estimate 6.737 (SE 0.742), z = 0.02. Every assumption holds.
- **S55 IV mediation**: estimate 7.110 (SE 1.921), z = 0.20. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 14.200 | 0.905 | 2.75 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 8.480 | 0.702 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 1.552 | 0.212 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 4.288 | 3.745 | — |
| S18 IV with homogeneity | absent |  | 4.288 | 3.745 | — |
| S19 IV with full support | absent |  | 4.288 | 3.745 | — |
| S20 IV with no always-takers | absent |  | 4.288 | 3.745 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 2.215 | 4.049 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | 6.033 | 0.513 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 6.033 | 0.513 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 10.252 | 0.822 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 6.697 | 0.710 | — |
| S51 Imai et al. sequential ignorability | **target** |  | 6.737 | 0.742 | — |
| S55 IV mediation | **target** |  | 7.110 | 1.921 | — |
| S56 DiD mediation | violated | S56.2, S56.4 | 4.365 | 0.439 | 1.79 |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S7**: Treatment is unconfounded given the covariates; this identifies the total effect only.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `understood` was chosen by the people involved; it depends on `age`, `female`, `tenure_months`, `email_opens`, `app_user`, `credit_score` and `info_session`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S56 DiD mediation

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S56.1 Treatment affects the mediator | Testable | no | | | | |
| S56.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `understood` was chosen by the people involved; it depends on `age`, `female`, `tenure_months`, `email_opens`, `app_user`, `credit_score` and `info_session`. | `` | {"t_mode": "index"} | description |
| S56.3 Treatment moves the mediator in the same direction for everyone | Untestable | no | | | | |
| S56.4 Without treatment, outcome trends would be parallel across groups defined by how the mediator responds | Untestable | **yes** | `earn_prev` was measured after `understood` was known, and treated recipients had already responded. | `Ypre += 0.35·T` | {"ant": 0.35} | description |
| S56.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S56.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All recipients come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `earnings` is recorded for the same recipients as `understood`; there is no experimental sample with only short-term outcomes. |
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
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per recipient and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are recipient-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are recipient-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are recipient-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 102.7
- P(T=1 | Z off): 0.346
- P(T=1 | Z on): 0.599
- effect of T on M (difference in means): 0.867
- baseline outcome gap, treated minus untreated: 1.219
- first_stage_F (Z2 on M): 207.7

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.23 + 0.85(0.6·X1 + X2 − 0.45) + 0·U + 1.49·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0·T + 0.5·X1 + N(0,1)
M = 0.72·T + 0.4·X1 + 0·U + 0·W + 0.45·L + 0.95·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.08·U + 0.59·W + 0.42·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.48·L + 0.41·M + εy
effect_i = 1.12 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.08 − 0)·U + 0·W + (0.42 − 0)·Rf + 0.35·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.33·C1 + -0.36·C2 + 0.39·C3 + -0.47·C4
Y0part and Ypre += 0.48·C1 + 0.43·C2 + 0.53·C3 + 0.44·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.55·(X1² − 1);  Y0part and Ypre += 0.87·(X1² − 1) + 0.87·X3·(X2 − 0.45)
```

## Description the tested model sees

Tax-credit recipients at tax-preparation offices, some of whom were taught how the credit schedule works. The data contain 1,500 rows.

`age`, `female`, `kids`, `tenure_months`, `email_opens`, `app_user`, `credit_score`, `age_band`, `past_purchases` and `urban` were recorded at baseline, before `understood`. `info_session` records whether the recipient got the information session. It was determined by chance. `followup` records whether the recipient received a separate reminder aimed at `knowledge`, assigned by a separate lottery. `understood` was chosen by the recipients and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `earn_prev` is the same outcome as `earnings`, measured once earlier; recipients learned their `understood` status before it was measured. `planner_use` and `knowledge` were measured after `understood` began and before `earnings`. `complaints` comes from the follow-up survey. Apart from its effect on `understood`, `info_session` has no effect on `earnings`. No recipient is less likely to take `understood` because of `info_session`. `understood` has the same effect on `earnings` for every recipient. Without `understood`, the change from `earn_prev` to `earnings` would on average have been the same for recipients that took `understood` as for comparable recipients that did not. Nothing unrecorded affects both `knowledge` and `earnings`. Apart from its effect on `knowledge`, `followup` has no effect on `earnings`.

`earn_prev` was measured after `understood` was known, and treated recipients had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `kids` | number of children |
| `tenure_months` | months as a customer |
| `email_opens` | share of emails opened before baseline, % |
| `app_user` | uses the mobile app (1 = yes) |
| `credit_score` | credit score |
| `age_band` | age band, 1–6 |
| `past_purchases` | purchases in the prior year |
| `urban` | lives in a city (1 = yes) |
| `info_session` | got the information session (1 = yes) |
| `followup` | got a follow-up letter (1 = yes) |
| `understood` | passed the schedule quiz (1 = yes) |
| `planner_use` | used the earnings planner, times |
| `knowledge` | knowledge score |
| `earn_prev` | earnings the year before |
| `complaints` | complaints after baseline |
| `earnings` | annual earnings, $1000s |

## Question

What is the average effect of understanding the credit schedule on annual earnings that does not run through knowledge score, that is, with knowledge score kept at the value it would take without the treatment?

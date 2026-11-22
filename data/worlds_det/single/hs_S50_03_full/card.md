# hs_S50_03_full: S50 for CDE

**PASSED** verification after 1 attempt(s). Domain: liberia_order. Archetype: xs. Generated deterministically by `idbench.det` (seed 3799429977, replicate 3); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CDE**: Controlled Direct Effect (CDE) |
| Target strategies | **S50** No unmeasured treatment or mediator confounding |
| Question | If share of disputes resolved were held at 78.0 for everyone, what would be the average effect of completing the dispute-resolution training on violent incidents per 1000? |
| Truth | 3.5760 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'other', 'did': 'ant'} |
| Also hold (logically implied) | S7 |
| Violated / absent | 2 / 34 |

## Target

- **S50 No unmeasured treatment or mediator confounding**: estimate 3.813 (SE 0.273), z = 0.87. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 6.969 | 0.361 | 3.14 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 4.846 | 0.264 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 1.750 | 0.137 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | — | — | — |
| S18 IV with homogeneity | absent |  | — | — | — |
| S19 IV with full support | absent |  | — | — | — |
| S20 IV with no always-takers | absent |  | — | — | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | — | — | — |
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
| S49 Randomized treatment and mediator | violated | S49.2 | 4.581 | 0.317 | 1.06 |
| S50 No unmeasured treatment or mediator confounding | **target** |  | 3.813 | 0.273 | — |
| S51 Imai et al. sequential ignorability | absent |  | 2.612 | 0.265 | — |
| S55 IV mediation | absent |  | — | — | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `trained` was chosen by the people involved; it depends on `pop_k`, `plantation`, `church`, `party_id`, `union_hh` and `news_days`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S49 Randomized treatment and mediator

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S49.1 Each treatment and mediator combination occurs | Testable | no | | | | |
| S49.2 Treatment and mediator were randomly assigned | By design | **yes** | `resolved` was not assigned at random; it follows from `trained`, `pop_k`, `meetings` and unrecorded factors. Treatment was not randomized: `trained` was chosen by the people involved; it depends on `pop_k`, `plantation`, `church`, `party_id`, `union_hh` and `news_days`. | `M = m_t·T + 0.4·X1 + m_w·W + l_m·L + noise` | {"m_mode": "natural", "t_mode": "index"} | description |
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
| S12 Transportability | All communities come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `violence` is recorded for the same communities as `trained`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `violence` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per community and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `violence` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are community-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are community-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are community-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S55 IV mediation | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S56 DiD mediation | `violence` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- effect of T on M (difference in means): 1.212

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.24 + 0.83(0.6·X1 + X2 − 0.45) + 0·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.55·T + 0.5·X1 + N(0,1)
M = 0.77·T + 0.4·X1 + 0·U + 0·W + 0.46·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.99·U + 0.67·W + 0.59·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.51·L + 0.56·M + εy
effect_i = 0.88 + 0.64·X2 + 0.55·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0.34·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.99 − 0)·U + 0·W + (0.59 − 0)·Rf + 0.295·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.4·C1 + -0.33·C2 + 0.33·C3 + -0.34·C4
Y0part and Ypre += 0.54·C1 + 0.59·C2 + 0.46·C3 + 0.51·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.53·(X1² − 1);  Y0part and Ypre += 0.81·(X1² − 1) + 0.81·X3·(X2 − 0.45)
```

## Description the tested model sees

Rural communities in which local leaders were offered training in alternative dispute resolution. The data contain 1,500 rows.

`pop_k`, `plantation`, `road_km`, `church`, `party_id`, `union_hh`, `news_days`, `registered_years`, `precinct_density` and `homeowner` were recorded at baseline, before `trained`. `trained` was chosen by the communities and the staff working with them; the choice took account of information recorded at baseline. Nothing else entered the choice. `meetings` and `resolved` were measured after `trained` began and before `violence`. `interest_followup` comes from the follow-up survey. Nothing unrecorded affects both `resolved` and `violence`.

Treatment was not randomized: `trained` was chosen by the people involved; it depends on `pop_k`, `plantation`, `church`, `party_id`, `union_hh` and `news_days`. `resolved` was not assigned at random; it follows from `trained`, `pop_k`, `meetings` and unrecorded factors.

## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, hundreds |
| `plantation` | near a plantation (1 = yes) |
| `road_km` | km to a road |
| `church` | attends religious services weekly (1 = yes) |
| `party_id` | party identification, 1–7 |
| `union_hh` | union household (1 = yes) |
| `news_days` | days a week following the news |
| `registered_years` | years registered to vote |
| `precinct_density` | precinct population density, log |
| `homeowner` | owns a home (1 = yes) |
| `trained` | leaders completed the training (1 = yes) |
| `meetings` | community meetings held |
| `resolved` | share of disputes resolved, % |
| `interest_followup` | political interest at follow-up, 1–4 |
| `violence` | violent incidents per 1000 |

## Question

If share of disputes resolved were held at 78.0 for everyone, what would be the average effect of completing the dispute-resolution training on violent incidents per 1000?

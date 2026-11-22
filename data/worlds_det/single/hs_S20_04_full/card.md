# hs_S20_04_full: S20 for ATT

**PASSED** verification after 1 attempt(s). Domain: minimal_persuasion. Archetype: xs. Generated deterministically by `idbench.det` (seed 3459447530, replicate 4); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S20** IV with no always-takers |
| Question | What is the average effect of being contacted by a canvasser on support for the candidate among the voters who actually received it? |
| Truth | 42.2132 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'rd': 'nojump', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 34 |

## Target

- **S20 IV with no always-takers**: estimate 41.969 (SE 7.283), z = 0.03. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 67.200 | 3.998 | 2.08 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 53.108 | 2.827 | 1.28 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 41.969 | 7.283 | — |
| S18 IV with homogeneity | absent |  | 41.969 | 7.283 | — |
| S19 IV with full support | absent |  | 41.969 | 7.283 | — |
| S20 IV with no always-takers | **target** |  | 41.969 | 7.283 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 43.145 | 7.363 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | violated | S34.2 | 46.771 | 2.498 | 0.61 (imprecise) |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 46.771 | 2.498 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | — | — | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | — | — | — |
| S51 Imai et al. sequential ignorability | absent |  | — | — | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `contacted` was open only to voters with `assigned`, who chose whether to take it up. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "onesided", "t_u": 0.495} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The voter's political interest, which was not recorded, raises both the chance of `contacted` and `support`; {P1} and {P2} measure it only with error. | `T index += 0.495·U ;  Y += 0.83·U` | {"t_u": 0.495, "bu": 0.83} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S34 DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S34.1 Observed group composition is stable over time | Testable | no | | | | |
| S34.2 Parallel trends without treatment | Untestable | **yes** | The voter's political interest, which was not recorded, matters more for `support` than it did for `support_base`, and voters where the voter's political interest is higher take `contacted` more often: treated voters were on a steeper path anyway. | `Ypre uses (0.83 − 0.335)·U ;  Y uses 0.83·U` | {"utrend": 0.335, "t_u": 0.495} | description |
| S34.3 No anticipation | Untestable | no | | | | |
| S34.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S34.5 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All voters come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `support` is recorded for the same voters as `contacted`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `contacted` to `support` is recorded. |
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
| S35 Staggered DiD | There are two outcome measurements per voter and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are voter-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are voter-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are voter-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `contacted` to `support` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `contacted` to `support` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `contacted` to `support` is recorded. |
| S55 IV mediation | No variable on the path from `contacted` to `support` is recorded. |
| S56 DiD mediation | No variable on the path from `contacted` to `support` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 638.8
- P(T=1 | Z off): 0.0
- P(T=1 | Z on): 0.446
- baseline outcome gap, treated minus untreated: 1.009

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = Z · 1{-0.2 + 0.79(0.6·X1 + X2 − 0.45) + 0.495·U + 0(E − 0.5) + logistic > 0}
L = 0.63·T + 0.5·X1 + N(0,1)
M = 0.77·T + 0.4·X1 + 0·U + 0.385·W + 0.5·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.83·U + 0.64·W + 0.4·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.48·L + 0.42·M + εy
effect_i = 0.87 + 0.69·X2 + 0.51·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.83 − 0.335)·U + 0·W + (0.4 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.39·C1 + -0.39·C2 + 0.38·C3 + -0.34·C4
Y0part and Ypre += 0.48·C1 + 0.46·C2 + 0.49·C3 + 0.46·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.58·(X1² − 1);  Y0part and Ypre += 0.94·(X1² − 1) + 0.94·X3·(X2 − 0.45)
```

## Description the tested model sees

A field experiment in which campaign volunteers knocked on doors before a general election. The data contain 1,500 rows.

`age`, `woman`, `past_turnout`, `precinct_density`, `party_id`, `news_days`, `union_hh`, `registered_years`, `church` and `homeowner` were recorded at baseline, before `contacted`. `assigned` records whether the voter's household was assigned a canvassing visit. It was determined by chance. `contacted` was available only to voters that received `assigned`; those voters chose whether to take it up, taking account of information recorded at baseline. The choice also depended on the voter's political interest, which was not recorded. `support_base` is the same outcome as `support`, measured once earlier; it was measured before `contacted` began. `interest_followup` comes from the follow-up survey. Apart from its effect on `contacted`, `assigned` has no effect on `support`. No voter is less likely to take `contacted` because of `assigned`.

The voter's political interest, which was not recorded, matters more for `support` than it did for `support_base`, and voters where the voter's political interest is higher take `contacted` more often: treated voters were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `woman` | woman (1 = yes) |
| `past_turnout` | elections voted in out of four |
| `precinct_density` | precinct population density, log |
| `party_id` | party identification, 1–7 |
| `news_days` | days a week following the news |
| `union_hh` | union household (1 = yes) |
| `registered_years` | years registered to vote |
| `church` | attends religious services weekly (1 = yes) |
| `homeowner` | owns a home (1 = yes) |
| `assigned` | assigned a canvassing visit (1 = yes) |
| `contacted` | spoke with a canvasser (1 = yes) |
| `support_base` | support at the baseline survey |
| `interest_followup` | political interest at follow-up, 1–4 |
| `support` | support for the candidate, 0–100 |

## Question

What is the average effect of being contacted by a canvasser on support for the candidate among the voters who actually received it?

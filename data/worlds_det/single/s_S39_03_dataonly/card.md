# s_S39_03_dataonly: S39 for ATE

**PASSED** verification after 1 attempt(s). Domain: altruism. Archetype: xs. Generated deterministically by `idbench.det` (seed 1957617928, replicate 3); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S39** DiD with strong assumptions |
| Question | What is the average effect of a flyer announcing the visit on dollars given across all households? |
| Truth | 2.0680 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'manip', 'did': 'protected'} |
| Also hold (logically implied) | S7, S14 |
| Violated / absent | 1 / 34 |

## Target

- **S39 DiD with strong assumptions**: estimate 2.049 (SE 0.157), z = 0.12. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 4.612 | 0.277 | 3.06 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 2.118 | 0.186 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | also holds |  | 2.162 | 0.106 | — |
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
| S34 DiD | absent |  | 2.049 | 0.157 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | **target** |  | 2.049 | 0.157 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | -0.647 | 0.234 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | -0.056 | 0.210 | — |
| S51 Imai et al. sequential ignorability | absent |  | -0.016 | 0.211 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | 0.007 | 0.134 | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S7**: No violation shows in the data, and none was left hidden in the SCM (dataonly mode).
- **S14**: No violation shows in the data, and none was left hidden in the SCM (dataonly mode).

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `flyer` was chosen by the people involved; it depends on `income_k`, `owner`, `past_purchases`, `tenure_months` and `app_user`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All households come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `giving` is recorded for the same households as `flyer`; there is no experimental sample with only short-term outcomes. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `flyer` from outside the household's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `flyer` from outside the household's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `flyer` from outside the household's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `flyer` from outside the household's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `flyer` from outside the household's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per household and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S41 Synthetic control | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are household-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S55 IV mediation | No instrument is recorded: no variable shifts `flyer` from outside the household's own choice. |
| S56 DiD mediation | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- effect of T on M (difference in means): 1.159
- baseline outcome gap, treated minus untreated: 0.456

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.17 + 0.67(0.6·X1 + X2 − 0.45) + 0·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0·T + 0.5·X1 + N(0,1)
M = 0.94·T + 0.4·X1 + 0·U + 0·W + 0.53·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.96·U + 0.73·W + 0.52·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.51·L + 0.55·M + εy
effect_i = 0 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.96 − 0)·U + 0·W + (0.52 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.37·C1 + -0.44·C2 + 0.42·C3
Y0part and Ypre += 0.51·C1 + 0.52·C2 + 0.52·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A door-to-door charity fundraising experiment that warned some households of the visit with a flyer. The data contain 6,000 rows.

`income_k`, `owner`, `past_gifts`, `past_purchases`, `tenure_months`, `app_user`, `email_opens` and `age_band` were recorded at baseline, before `flyer`. `flyer` was chosen by the households and the staff working with them; the choice took account of `income_k`, `owner`, `past_purchases`, `tenure_months` and `app_user`. Nothing else entered the choice. `giving_prev` is the same outcome as `giving`, measured once earlier; it was measured before `flyer` began. `talked` and `opened` were measured after `flyer` began and before `giving`. `complaints` was recorded at the follow-up, at the same time as `giving`. `flyer` has the same effect on `giving` for every household. Without `flyer`, the change from `giving_prev` to `giving` would on average have been the same for households that took `flyer` as for comparable households that did not. `flyer` affects `giving` only through `opened`. Nothing unrecorded affects both `opened` and `giving`.



## Variables

| Column | Meaning |
|---|---|
| `income_k` | area median income, $1000s |
| `owner` | owns the home (1 = yes) |
| `past_gifts` | gifts in the prior year |
| `past_purchases` | purchases in the prior year |
| `tenure_months` | months as a customer |
| `app_user` | uses the mobile app (1 = yes) |
| `email_opens` | share of emails opened before baseline, % |
| `age_band` | age band, 1–6 |
| `flyer` | got a flyer announcing the visit (1 = yes) |
| `talked` | talked to the solicitor, 1–5 |
| `opened` | minutes at the door |
| `giving_prev` | giving in the prior campaign |
| `complaints` | complaints after baseline |
| `giving` | dollars given |

## Question

What is the average effect of a flyer announcing the visit on dollars given across all households?

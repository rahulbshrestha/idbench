# s_S49_05_dataonly: S49 for CDE

**PASSED** verification after 1 attempt(s). Domain: reminders. Archetype: xs. Generated deterministically by `idbench.det` (seed 804100141, replicate 5); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CDE**: Controlled Direct Effect (CDE) |
| Target strategies | **S49** Randomized treatment and mediator |
| Question | If deposits made were held at 10.0 for everyone, what would be the average effect of monthly reminders on account balance? |
| Truth | 254.5608 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | S1, S7, S50 |
| Violated / absent | 0 / 34 |

## Target

- **S49 Randomized treatment and mediator**: estimate 250.965 (SE 10.959), z = 0.33. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | also holds |  | 212.787 | 7.937 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 207.730 | 6.196 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 0.006 | 2.465 | — |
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
| S49 Randomized treatment and mediator | **target** |  | 250.965 | 10.959 | — |
| S50 No unmeasured treatment or mediator confounding | also holds |  | 249.396 | 8.386 | — |
| S51 Imai et al. sequential ignorability | absent |  | 167.190 | 5.440 | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S1**: Treatment is randomized; this identifies the total effect only.
- **S7**: Randomization implies conditional exchangeability, so backdoor adjustment (with any baseline set) holds too.
- **S50**: Randomizing treatment and mediator removes all confounding of both.

## How each strategy was violated

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All savers come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `balance` is recorded for the same savers as `reminded`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `reminded` from outside the saver's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `reminded` from outside the saver's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `reminded` from outside the saver's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `reminded` from outside the saver's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `reminded` from outside the saver's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `balance` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per saver and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `balance` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are saver-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are saver-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are saver-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S55 IV mediation | No instrument is recorded: no variable shifts `reminded` from outside the saver's own choice. |
| S56 DiD mediation | `balance` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- effect of T on M (difference in means): 0.001

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T ~ Bernoulli(0.5)
L = 0.62·T + 0.5·X1 + N(0,1)
M ~ N(0,1)  (assigned at random)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.9·U + 0.62·W + 0.59·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.54·L + 0.56·M + εy
effect_i = 1.09 + 0.66·X2 + 0.4·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0.4·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.9 − 0)·U + 0·W + (0.59 − 0)·Rf + 0.64·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.39·C1 + -0.35·C2 + 0.4·C3
Y0part and Ypre += 0.49·C1 + 0.58·C2 + 0.58·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Bank customers who opened commitment savings accounts and received text-message reminders. The data contain 6,000 rows.

`age`, `female`, `income`, `age_band`, `email_opens`, `credit_score`, `app_user` and `past_purchases` were recorded at baseline, before `reminded`. `reminded` was assigned by a computer-generated lottery. `deposits` was set by the study team at random for each saver, independently of `reminded`. `logins` and `deposits` were measured after `reminded` began and before `balance`. `complaints` was recorded at the follow-up, at the same time as `balance`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `income` | monthly income, $100s |
| `age_band` | age band, 1–6 |
| `email_opens` | share of emails opened before baseline, % |
| `credit_score` | credit score |
| `app_user` | uses the mobile app (1 = yes) |
| `past_purchases` | purchases in the prior year |
| `reminded` | received monthly reminders (1 = yes) |
| `logins` | account logins |
| `deposits` | deposits made |
| `complaints` | complaints after baseline |
| `balance` | account balance, $ |

## Question

If deposits made were held at 10.0 for everyone, what would be the average effect of monthly reminders on account balance?

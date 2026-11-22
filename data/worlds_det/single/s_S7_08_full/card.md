# s_S7_08_full: S7 for ATE

**PASSED** verification after 1 attempt(s). Domain: immig_opposition. Archetype: xs. Generated deterministically by `idbench.det` (seed 1071594761, replicate 8); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATE**: Average Treatment Effect (ATE) |
| Target strategies | **S7** Backdoor adjustment |
| Question | What is the average effect of losing a job on opposition to unauthorised immigration across all respondents? |
| Truth | 47.4719 |
| Decoy violations picked (rotation) | {'iv': 'excl', 'rd': 'nojump', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 34 |

## Target

- **S7 Backdoor adjustment**: estimate 47.055 (SE 1.025), z = 0.41. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 61.868 | 1.565 | 3.07 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | **target** |  | 47.055 | 1.025 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | violated | S15.1, S15.2 | 46.251 | 1.181 | 0.34 ⚠ close to truth |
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
| S34 DiD | absent |  | 33.927 | 0.960 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | violated | S39.3, S39.4 | 33.927 | 0.960 | 4.71 |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `job_loss` was chosen by the people involved; it depends on `age`, `female`, `foreign_born_share`, `contact_score` and `income_band`. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.0} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S15 Proximal inference

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S15.1 Proxies are related to treatment and outcome | Testable | **yes** | Given the recorded covariates, `insecurity_w1` is unrelated to `job_loss`: the hidden factor it measures plays no part in who is treated. | `no U term in the treatment equation` | {"t_u": 0.0, "t_mode": "index"} | data |
| S15.2 Proxy independence conditions hold | Untestable | **yes** | `insecurity_w1`, the proxy meant to stand in for treatment selection, changes `oppose` directly. | `Y += 0.47·P1` | {"y_p1": 0.47} | description |
| S15.3 Completeness conditions hold | Untestable | no | | | | |
| S15.4 A confounding bridge function exists | Untestable | no | | | | |
| S15.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S15.6 No interference between units | Untestable | no | | | | |

### S39 DiD with strong assumptions

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S39.1 Observed group composition is stable over time | Testable | no | | | | |
| S39.2 Parallel trends without treatment | Untestable | no | | | | |
| S39.3 No anticipation | Untestable | **yes** | `oppose_prev` was measured after `job_loss` was known, and treated respondents had already responded. | `Ypre += 0.72·T` | {"ant": 0.72} | description |
| S39.4 An assumption extends effects from the treated to the untreated | Untestable | **yes** | The effect differs between the kinds of respondents that take `job_loss` and those that do not, so the effect on the treated does not extend to the rest. | `effect_i = 1.14 + 0.63·X2 + 0.44·U` | {"tau_x2": 0.63, "tau_u": 0.44} | description |
| S39.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S39.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All respondents come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `oppose` is recorded for the same respondents as `job_loss`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `job_loss` to `oppose` is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `job_loss` from outside the respondent's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `job_loss` from outside the respondent's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `job_loss` from outside the respondent's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `job_loss` from outside the respondent's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `job_loss` from outside the respondent's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per respondent and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S41 Synthetic control | The data are respondent-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are respondent-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are respondent-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `job_loss` to `oppose` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `job_loss` to `oppose` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `job_loss` to `oppose` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `job_loss` from outside the respondent's own choice. |
| S56 DiD mediation | No variable on the path from `job_loss` to `oppose` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- corr(P1, T): -0.009
- baseline outcome gap, treated minus untreated: 1.266

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.17 + 0.67(0.6·X1 + X2 − 0.45) + 0·U + 1.63·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.72·T + 0.5·X1 + N(0,1)
M = 0.89·T + 0.4·X1 + 0·U + 0.72·W + 0.46·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.94·U + 0.64·W + 0.4·Rf + 0·Zc + 0·E + 0.47·P1 + 0·Z2 + 0.54·L + 0.46·M + εy
effect_i = 1.14 + 0.63·X2 + 0.44·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.94 − 0)·U + 0·W + (0.4 − 0)·Rf + 0.72·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.34·C1 + -0.34·C2 + 0.42·C3
Y0part and Ypre += 0.54·C1 + 0.46·C2 + 0.44·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A national panel survey of attitudes to immigration and personal economic shocks. The data contain 6,000 rows.

`age`, `female`, `school_years`, `foreign_born_share`, `contact_score`, `income_band`, `news_trust`, `rural` and `ideology` were recorded at baseline, before `job_loss`. `insecurity_w1` and `insecurity_w2` are two separate, imperfect measurements of the respondent's economic anxiety, which itself is not recorded. `job_loss` was chosen by the respondents and the staff working with them; the choice took account of `age`, `female`, `foreign_born_share`, `contact_score` and `income_band`. Nothing else entered the choice. `oppose_prev` is the same outcome as `oppose`, measured once earlier; respondents learned their `job_loss` status before it was measured. `followup_mood` was recorded at the follow-up, at the same time as `oppose`. Without `job_loss`, the change from `oppose_prev` to `oppose` would on average have been the same for respondents that took `job_loss` as for comparable respondents that did not.

`oppose_prev` was measured after `job_loss` was known, and treated respondents had already responded. `insecurity_w1`, the proxy meant to stand in for treatment selection, changes `oppose` directly. The effect differs between the kinds of respondents that take `job_loss` and those that do not, so the effect on the treated does not extend to the rest.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `foreign_born_share` | foreign-born share of the area, % |
| `contact_score` | contact with outgroups, 1–5 |
| `income_band` | household income band, 1–10 |
| `news_trust` | trust in news media, 1–5 |
| `rural` | lives in a rural area (1 = yes) |
| `ideology` | self-placed ideology, 1–7 |
| `insecurity_w1` | economic insecurity, wave 1 |
| `insecurity_w2` | economic insecurity, wave 2 |
| `job_loss` | lost a job in the past year (1 = yes) |
| `oppose_prev` | opposition at the previous wave |
| `followup_mood` | mood at follow-up, 1–5 |
| `oppose` | opposition to unauthorised immigration, 0–100 |

## Question

What is the average effect of losing a job on opposition to unauthorised immigration across all respondents?

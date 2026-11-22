# hm_CATE_02_full: S1 + S7 for CATE

**PASSED** verification after 1 attempt(s). Domain: bail. Archetype: xs. Generated deterministically by `idbench.det` (seed 2690634428, replicate 2); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CATE**: Conditional Average Treatment Effect (CATE) |
| Target strategies | **S1** Randomization, **S7** Backdoor adjustment |
| Question | What is the average effect of pretrial release on share of court dates attended among black defendants? |
| Truth | 38.8606 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 1 / 35 |

## Target

- **S1 Randomization**: estimate 38.240 (SE 3.221), z = 0.19. Every assumption holds.
- **S7 Backdoor adjustment**: estimate 37.935 (SE 1.898), z = 0.49. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | **target** |  | 38.240 | 3.221 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | **target** |  | 37.935 | 1.898 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | violated | S15.1, S15.2 | 38.703 | 2.460 | 0.02 ⚠ close to truth |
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
| S49 Randomized treatment and mediator | absent |  | — | — | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | — | — | — |
| S51 Imai et al. sequential ignorability | absent |  | — | — | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S15 Proximal inference

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S15.1 Proxies are related to treatment and outcome | Testable | **yes** | Given the recorded covariates, `risk_tool` is unrelated to `released`: the hidden factor it measures plays no part in who is treated. | `no U term in the treatment equation` | {"t_u": 0.0, "t_mode": "random"} | data |
| S15.2 Proxy independence conditions hold | Untestable | **yes** | `risk_tool`, the proxy meant to stand in for treatment selection, changes `appear` directly. | `Y += 0.165·P1` | {"y_p1": 0.165} | description |
| S15.3 Completeness conditions hold | Untestable | no | | | | |
| S15.4 A confounding bridge function exists | Untestable | no | | | | |
| S15.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S15.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All defendants come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `appear` is recorded for the same defendants as `released`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `released` to `appear` is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `released` from outside the defendant's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `released` from outside the defendant's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `released` from outside the defendant's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `released` from outside the defendant's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `released` from outside the defendant's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `appear` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per defendant and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `appear` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are defendant-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are defendant-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are defendant-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `released` to `appear` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `released` to `appear` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `released` to `appear` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `released` from outside the defendant's own choice. |
| S56 DiD mediation | No variable on the path from `released` to `appear` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- corr(P1, T): 0.007

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T ~ Bernoulli(0.52)
L = 0.59·T + 0.5·X1 + N(0,1)
M = 0.72·T + 0.4·X1 + 0·U + 0.33·W + 0.42·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.18·U + 0.79·W + 0.42·Rf + 0·Zc + 0·E + 0.165·P1 + 0·Z2 + 0.42·L + 0.5·M + εy
effect_i = 1.16 + 0.7·X2 + 0.56·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.18 − 0)·U + 0·W + (0.42 − 0)·Rf + 0.285·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.38·C1 + -0.35·C2 + 0.33·C3 + -0.37·C4
Y0part and Ypre += 0.55·C1 + 0.46·C2 + 0.41·C3 + 0.54·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.55·(X1² − 1);  Y0part and Ypre += 0.8·(X1² − 1) + 0.8·X3·(X2 − 0.45)
```

## Description the tested model sees

Court records from jurisdictions where bail judges are assigned by rotation. The data contain 1,500 rows.

`age`, `black`, `charge_sev`, `household_income`, `gang_area`, `neighbourhood_crime`, `prior_arrests`, `age_first_arrest`, `school_years` and `employed_before` were recorded at baseline, before `released`. `risk_tool` and `officer_risk` are two separate, imperfect measurements of the defendant's flight risk, which itself is not recorded. `released` was assigned by a computer-generated lottery. `police_contacts` comes from the follow-up survey.

`risk_tool`, the proxy meant to stand in for treatment selection, changes `appear` directly.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `black` | black (1 = yes) |
| `charge_sev` | charge severity score |
| `household_income` | household income, $1000s |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `prior_arrests` | prior arrests |
| `age_first_arrest` | age at first arrest |
| `school_years` | years of schooling |
| `employed_before` | employed in the year before (1 = yes) |
| `risk_tool` | pretrial risk-tool score |
| `officer_risk` | officer's risk rating |
| `released` | released before trial (1 = yes) |
| `police_contacts` | police contacts after baseline |
| `appear` | share of court dates attended, % |

## Question

What is the average effect of pretrial release on share of court dates attended among black defendants?

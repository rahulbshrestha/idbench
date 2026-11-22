# hs_S34_02_full: S34 for ATT

**PASSED** verification after 1 attempt(s). Domain: voter_gratitude. Archetype: xs. Generated deterministically by `idbench.det` (seed 2505302328, replicate 2); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S34** DiD |
| Question | What is the average effect of federal flood relief on governing party's share among the districts who actually received it? |
| Truth | 14.1485 |
| Decoy violations picked (rotation) | {'iv': 'conf', 'rd': 'other', 'did': 'protected'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 35 |

## Target

- **S34 DiD**: estimate 14.947 (SE 0.591), z = 1.35. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 25.277 | 0.931 | 3.98 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 17.366 | 0.709 | 1.51 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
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
| S34 DiD | **target** |  | 14.947 | 0.591 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 14.947 | 0.591 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `aid` was chosen by the people involved; it depends on `density`, `east`, `party_id`, `precinct_density`, `news_days` and `homeowner`, and on the district's loyalty to the governing party. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.405} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The district's loyalty to the governing party, which was not recorded, raises both the chance of `aid` and `share`; {P1} and {P2} measure it only with error. | `T index += 0.405·U ;  Y += 1.04·U` | {"t_u": 0.405, "bu": 1.04} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All districts come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `share` is recorded for the same districts as `aid`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `aid` to `share` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `aid` from outside the district's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `aid` from outside the district's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `aid` from outside the district's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `aid` from outside the district's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `aid` from outside the district's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S35 Staggered DiD | There are two outcome measurements per district and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are district-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are district-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are district-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `aid` to `share` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `aid` to `share` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `aid` to `share` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `aid` from outside the district's own choice. |
| S56 DiD mediation | No variable on the path from `aid` to `share` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- baseline outcome gap, treated minus untreated: 1.608

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.2 + 0.9(0.6·X1 + X2 − 0.45) + 0.405·U + 1.3·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.56·T + 0.5·X1 + N(0,1)
M = 0.84·T + 0.4·X1 + 0·U + 0.31·W + 0.5·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.04·U + 0.67·W + 0.49·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.6·L + 0.43·M + εy
effect_i = 1.11 + 0.67·X2 + 0.4·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.04 − 0)·U + 0·W + (0.49 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.37·C1 + -0.34·C2 + 0.47·C3 + -0.36·C4
Y0part and Ypre += 0.41·C1 + 0.44·C2 + 0.51·C3 + 0.42·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.52·(X1² − 1);  Y0part and Ypre += 0.83·(X1² − 1) + 0.83·X3·(X2 − 0.45)
```

## Description the tested model sees

Electoral returns from districts struck or spared by a major river flood shortly before a national election. The data contain 1,500 rows.

`density`, `east`, `unemp`, `party_id`, `precinct_density`, `news_days`, `homeowner`, `union_hh`, `registered_years` and `church` were recorded at baseline, before `aid`. `aid` was chosen by the districts and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the district's loyalty to the governing party, which was not recorded. `share_prev` is the same outcome as `share`, measured once earlier; it was measured before `aid` began. `interest_followup` comes from the follow-up survey. Without `aid`, the change from `share_prev` to `share` would on average have been the same for districts that took `aid` as for comparable districts that did not.



## Variables

| Column | Meaning |
|---|---|
| `density` | population density, log |
| `east` | eastern district (1 = yes) |
| `unemp` | unemployment rate, % |
| `party_id` | party identification, 1–7 |
| `precinct_density` | precinct population density, log |
| `news_days` | days a week following the news |
| `homeowner` | owns a home (1 = yes) |
| `union_hh` | union household (1 = yes) |
| `registered_years` | years registered to vote |
| `church` | attends religious services weekly (1 = yes) |
| `aid` | received federal flood relief (1 = yes) |
| `share_prev` | governing party's share at the previous election |
| `interest_followup` | political interest at follow-up, 1–4 |
| `share` | governing party's share, % |

## Question

What is the average effect of federal flood relief on governing party's share among the districts who actually received it?

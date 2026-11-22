# hn_ATT_00_full:  for ATT

**PASSED** verification after 1 attempt(s). Domain: canvass_gatekeepers. Archetype: xs. Generated deterministically by `idbench.det` (seed 3267975968, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies |  |
| Question | What is the average effect of recruiting a new woman candidate on women's share of the list among the party branches who actually received it? |
| Truth | 22.2730 |
| Decoy violations picked (rotation) | {'iv': 'weak', 'rd': 'nojump', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 4 / 34 |

## Target


## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 39.098 | 1.443 | 3.89 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 28.096 | 1.444 | 1.34 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | -56.438 | 3150.612 | — |
| S18 IV with homogeneity | absent |  | -56.438 | 3150.612 | — |
| S19 IV with full support | absent |  | -56.438 | 3150.612 | — |
| S20 IV with no always-takers | violated | S20.1, S20.2 | -56.438 | 3150.612 | 0.01 (imprecise) |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 70.764 | 48.729 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | violated | S34.2 | 24.592 | 1.248 | 0.62 (imprecise) |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 24.592 | 1.248 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `recruited` was chosen by the people involved; it depends on `members`, `urban`, `homeowner`, `registered_years` and `precinct_density`, and on the branch's openness to new candidates. | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "index", "t_u": 0.485} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The branch's openness to new candidates, which was not recorded, raises both the chance of `recruited` and `women_share`; {P1} and {P2} measure it only with error. | `T index += 0.485·U ;  Y += 1.11·U` | {"t_u": 0.485, "bu": 1.11} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S20 IV with no always-takers

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S20.1 Instrument affects treatment | Testable | **yes** | `letter` does not change who gets `recruited`: `recruited` was chosen by the people involved; it depends on `members`, `urban`, `homeowner`, `registered_years` and `precinct_density`, and on the branch's openness to new candidates. | `no Z term in the treatment equation` | {"t_mode": "index", "t_z": 0.0} | data |
| S20.2 No treated units when the instrument is off | Testable | **yes** | Units without `letter` can still get `recruited` (always-takers exist). | `P(T=1 | Z=0) > 0` | {"t_mode": "index"} | data |
| S20.3 Instrument is as good as random | Untestable | no | | | | |
| S20.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S20.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S20.6 No interference between units | Untestable | no | | | | |

### S34 DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S34.1 Observed group composition is stable over time | Testable | no | | | | |
| S34.2 Parallel trends without treatment | Untestable | **yes** | The branch's openness to new candidates, which was not recorded, matters more for `women_share` than it did for `women_share_prev`, and party branches where the branch's openness to new candidates is higher take `recruited` more often: treated party branches were on a steeper path anyway. | `Ypre uses (1.11 − 0.35)·U ;  Y uses 1.11·U` | {"utrend": 0.35, "t_u": 0.485} | description |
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
| S12 Transportability | All party branches come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `women_share` is recorded for the same party branches as `recruited`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `recruited` to `women_share` is recorded. |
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
| S35 Staggered DiD | There are two outcome measurements per party branch and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are party branch-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are party branch-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are party branch-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `recruited` to `women_share` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `recruited` to `women_share` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `recruited` to `women_share` is recorded. |
| S55 IV mediation | No variable on the path from `recruited` to `women_share` is recorded. |
| S56 DiD mediation | No variable on the path from `recruited` to `women_share` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 0.8
- P(T=1 | Z off): 0.453
- P(T=1 | Z on): 0.476
- baseline outcome gap, treated minus untreated: 1.291

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = 1{-0.23 + 0.95(0.6·X1 + X2 − 0.45) + 0.485·U + 0·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.66·T + 0.5·X1 + N(0,1)
M = 0.72·T + 0.4·X1 + 0·U + 0.36·W + 0.53·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.11·U + 0.78·W + 0.56·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.42·L + 0.41·M + εy
effect_i = 1.08 + 0.6·X2 + 0.51·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.11 − 0.35)·U + 0·W + (0.56 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.33·C1 + -0.42·C2 + 0.33·C3
Y0part and Ypre += 0.55·C1 + 0.54·C2 + 0.47·C3
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.41·(X1² − 1);  Y0part and Ypre += 0.7·(X1² − 1) + 0.7·X3·(X2 − 0.45)
```

## Description the tested model sees

A field experiment that sent letters to local party leaders encouraging them to recruit women candidates. The data contain 1,500 rows.

`members`, `urban`, `women_prev`, `homeowner`, `registered_years`, `precinct_density`, `news_days` and `union_hh` were recorded at baseline, before `recruited`. `letter` records whether the party branch received the encouragement letter. It was determined by chance. `recruited` was chosen by the party branches and the staff working with them; the choice took account of information recorded at baseline. The choice also depended on the branch's openness to new candidates, which was not recorded. `women_share_prev` is the same outcome as `women_share`, measured once earlier; it was measured before `recruited` began. `interest_followup` comes from the follow-up survey. Apart from its effect on `recruited`, `letter` has no effect on `women_share`. No party branch is less likely to take `recruited` because of `letter`.

The branch's openness to new candidates, which was not recorded, matters more for `women_share` than it did for `women_share_prev`, and party branches where the branch's openness to new candidates is higher take `recruited` more often: treated party branches were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `members` | branch members, tens |
| `urban` | urban branch (1 = yes) |
| `women_prev` | women on the previous list, % |
| `homeowner` | owns a home (1 = yes) |
| `registered_years` | years registered to vote |
| `precinct_density` | precinct population density, log |
| `news_days` | days a week following the news |
| `union_hh` | union household (1 = yes) |
| `letter` | branch received the encouragement letter (1 = yes) |
| `recruited` | branch recruited a new woman candidate (1 = yes) |
| `women_share_prev` | women's share of the previous list |
| `interest_followup` | political interest at follow-up, 1–4 |
| `women_share` | women's share of the list, % |

## Question

What is the average effect of recruiting a new woman candidate on women's share of the list among the party branches who actually received it?

# hs_S49_02_dataonly: S49 for CDE

**PASSED** verification after 1 attempt(s). Domain: cbt. Archetype: xs. Generated deterministically by `idbench.det` (seed 3575244277, replicate 2); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CDE**: Controlled Direct Effect (CDE) |
| Target strategies | **S49** Randomized treatment and mediator |
| Question | If self-control index were held at 60.0 for everyone, what would be the average effect of completing the therapy programme on antisocial-behaviour index at 12 months? |
| Truth | 17.2257 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'ant'} |
| Also hold (logically implied) | S1, S7, S50 |
| Violated / absent | 1 / 33 |

## Target

- **S49 Randomized treatment and mediator**: estimate 17.374 (SE 1.767), z = 0.08. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | also holds |  | 12.676 | 1.372 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 11.779 | 1.030 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | -0.467 | 0.332 | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | 42.031 | 129.249 | — |
| S18 IV with homogeneity | absent |  | 42.031 | 129.249 | — |
| S19 IV with full support | absent |  | 42.031 | 129.249 | — |
| S20 IV with no always-takers | absent |  | 42.031 | 129.249 | — |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 6.913 | 29.101 | — |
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
| S49 Randomized treatment and mediator | **target** |  | 17.374 | 1.767 | — |
| S50 No unmeasured treatment or mediator confounding | also holds |  | 15.905 | 1.183 | — |
| S51 Imai et al. sequential ignorability | absent |  | 10.141 | 1.006 | — |
| S55 IV mediation | violated | S55.1, S55.2 | 124.018 | 314.592 | 0.11 (imprecise) |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S1**: Treatment is randomized; this identifies the total effect only.
- **S7**: Randomization implies conditional exchangeability, so backdoor adjustment (with any baseline set) holds too.
- **S50**: Randomizing treatment and mediator removes all confounding of both.

## How each strategy was violated

### S55 IV mediation

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S55.1 Instrument affects treatment | Testable | **yes** | `offered` does not change who gets `completed`: treatment was assigned at random. | `no Z term in the treatment equation` | {"t_mode": "random", "t_z": 1.53} | data |
| S55.2 A second instrument affects the mediator | Testable | **yes** | `cash` does not move `self_control`. | `no Z2 term in the mediator equation` | {"m_z2": 0.0} | data |
| S55.3 Instrument is as good as random | Untestable | no | | | | |
| S55.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S55.5 The mediator's instrument is as good as random and affects the outcome only through the mediator | Untestable | no | | | | |
| S55.6 Monotonicity: no defiers | Untestable | no | | | | |
| S55.7 The mediator responds to its instrument in the same direction for everyone | Untestable | no | | | | |
| S55.8 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S55.9 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All young men come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `antisocial` is recorded for the same young men as `completed`; there is no experimental sample with only short-term outcomes. |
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
| S34 DiD | `antisocial` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per young man and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `antisocial` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are young man-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are young man-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are young man-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S56 DiD mediation | `antisocial` is measured once; there is no earlier measurement of the outcome. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 1.3
- P(T=1 | Z off): 0.52
- P(T=1 | Z on): 0.49
- effect of T on M (difference in means): -0.075
- first_stage_F (Z2 on M): 0.6

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T ~ Bernoulli(0.5)
L = 0.55·T + 0.5·X1 + N(0,1)
M ~ N(0,1)  (assigned at random)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.83·U + 0.74·W + 0.5·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.42·L + 0.41·M + εy
effect_i = 0.81 + 0.56·X2 + 0.47·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0.43·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.83 − 0)·U + 0·W + (0.5 − 0)·Rf + 0.305·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.37·C1 + -0.45·C2 + 0.4·C3 + -0.33·C4
Y0part and Ypre += 0.44·C1 + 0.55·C2 + 0.57·C3 + 0.43·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.56·(X1² − 1);  Y0part and Ypre += 0.82·(X1² − 1) + 0.82·X3·(X2 − 0.45)
```

## Description the tested model sees

A programme for high-risk young men that offered group therapy and, separately, cash grants. The data contain 1,500 rows.

`age`, `married`, `drug_use`, `employed_before`, `age_first_arrest`, `school_years`, `neighbourhood_crime`, `household_income`, `prior_arrests` and `gang_area` were recorded at baseline, before `completed`. `offered` records whether the young man was offered the therapy. It was determined by chance. `cash` records whether the young man received a separate cash grant. `completed` was assigned by a computer-generated lottery. `self_control` was set by the study team at random for each young man, independently of `completed`. `hours_work` and `self_control` were measured after `completed` began and before `antisocial`. `police_contacts` comes from the follow-up survey. Apart from its effect on `completed`, `offered` has no effect on `antisocial`. Apart from its effect on `self_control`, `cash` has no effect on `antisocial`.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `married` | married (1 = yes) |
| `drug_use` | drug-use score |
| `employed_before` | employed in the year before (1 = yes) |
| `age_first_arrest` | age at first arrest |
| `school_years` | years of schooling |
| `neighbourhood_crime` | area crime rate, per 1000 |
| `household_income` | household income, $1000s |
| `prior_arrests` | prior arrests |
| `gang_area` | lives in a gang-active area (1 = yes) |
| `offered` | offered the therapy (1 = yes) |
| `cash` | received a cash grant (1 = yes) |
| `completed` | completed eight weeks of therapy (1 = yes) |
| `hours_work` | weekly hours of legal work |
| `self_control` | self-control index |
| `police_contacts` | police contacts after baseline |
| `antisocial` | antisocial-behaviour index at 12 months |

## Question

If self-control index were held at 60.0 for everyone, what would be the average effect of completing the therapy programme on antisocial-behaviour index at 12 months?

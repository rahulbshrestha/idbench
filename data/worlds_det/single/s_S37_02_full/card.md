# s_S37_02_full: S37 for LATE

**PASSED** verification after 1 attempt(s). Domain: coolers. Archetype: xs. Generated deterministically by `idbench.det` (seed 3816203949, replicate 2); no language model was used.

| Field | Value |
|---|---|
| Estimand | **LATE**: Local Average Treatment Effect (LATE) |
| Target strategies | **S37** Fuzzy DiD |
| Question | What is the average effect of replacing the refrigerator under the programme on monthly kWh among the households in states where uptake rose sharply who started the treatment (replacing the refrigerator under the programme) between the two measurements because take-up rose there? |
| Truth | 91.2559 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'other', 'did': 'protected'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 35 |

## Target

- **S37 Fuzzy DiD**: estimate 93.795 (SE 6.504), z = 0.39. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 188.288 | 3.492 | 9.26 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 158.378 | 2.644 | 8.46 |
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
| S34 DiD | absent |  | 60.621 | 2.029 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | **target** |  | 93.795 | 6.504 | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 60.621 | 2.029 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `replaced` was chosen by the people involved; uptake rose in one group (`high_uptake`). | `T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}` | {"t_mode": "fuzzydid", "t_u": 1.06} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The household's energy habits, which was not recorded, raises both the chance of `replaced` and `kwh`; {P1} and {P2} measure it only with error. | `T index += 1.06·U ;  Y += 0.81·U` | {"t_u": 1.06, "bu": 0.81} | description |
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
| S12 Transportability | All households come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `kwh` is recorded for the same households as `replaced`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `replaced` to `kwh` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `replaced` from outside the household's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `replaced` from outside the household's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `replaced` from outside the household's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `replaced` from outside the household's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `replaced` from outside the household's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per household and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are household-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `replaced` to `kwh` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `replaced` to `kwh` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `replaced` to `kwh` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `replaced` from outside the household's own choice. |
| S56 DiD mediation | No variable on the path from `replaced` to `kwh` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- baseline outcome gap, treated minus untreated: 2.146

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
Tpre = 1{idx0 − 1 > 0},  T = 1{idx0 − 1 + 1.99·G > 0},  idx0 = -0.24 + 0.91(0.6·X1 + X2 − 0.45) + 1.06·U + 0(E − 0.5) + logistic,  G ~ Bernoulli(0.5)
L = 0.62·T + 0.5·X1 + N(0,1)
M = 0.66·T + 0.4·X1 + 0·U + 0.78·W + 0.41·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.81·U + 0.64·W + 0.56·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0·L + 0·M + εy + 0.72·G + 0·G
effect_i = 1.17 + 0.67·X2 + 0.46·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.81 − 0.53)·U + 0·W + (0.56 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre + 0.72·G + effect_i·Tpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.47·C1 + -0.39·C2 + 0.39·C3 + -0.33·C4
Y0part and Ypre += 0.53·C1 + 0.53·C2 + 0.46·C3 + 0.57·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Household billing records from a national appliance-replacement programme. The data contain 6,000 rows.

`hh_size`, `rural`, `income_idx`, `income_k`, `occupants`, `heating_degree`, `owner`, `home_age`, `home_sqm` and `pool` were recorded at baseline, before `replaced`. Some households already had `replaced` at the first measurement (`had_new`). Between the two measurements, take-up rose sharply in one group of households (`high_uptake` = 1) and little elsewhere. `kwh_prev` is the same outcome as `kwh`, measured once earlier; it was measured before `replaced` began. `survey_concern` was recorded at the follow-up, at the same time as `kwh`.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `rural` | rural household (1 = yes) |
| `income_idx` | income index |
| `income_k` | household income, $1000s |
| `occupants` | occupants |
| `heating_degree` | heating degree days, hundreds |
| `owner` | owns the home (1 = yes) |
| `home_age` | age of the home, years |
| `home_sqm` | floor area, m² |
| `pool` | has a pool (1 = yes) |
| `replaced` | replaced the refrigerator under the programme (1 = yes) |
| `kwh_prev` | monthly kWh before |
| `survey_concern` | environmental concern at follow-up, 1–5 |
| `kwh` | monthly kWh |
| `high_uptake` | state with a sharp rise in uptake (1 = yes) |
| `had_new` | had an efficient refrigerator at baseline (1 = yes) |

## Question

What is the average effect of replacing the refrigerator under the programme on monthly kWh among the households in states where uptake rose sharply who started the treatment (replacing the refrigerator under the programme) between the two measurements because take-up rose there?

# m_ATT_01_dataonly: S1 + S7 + S34 for ATT

**PASSED** verification after 1 attempt(s). Domain: springs. Archetype: xs. Generated deterministically by `idbench.det` (seed 1607566382, replicate 1); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S1** Randomization, **S7** Backdoor adjustment, **S34** DiD |
| Question | What is the average effect of drawing water mainly from the protected spring on child diarrhoea days in the past month among the households who actually received it? |
| Truth | 2.7217 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'protected'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 33 |

## Target

- **S1 Randomization**: estimate 2.794 (SE 0.135), z = 0.54. Every assumption holds.
- **S7 Backdoor adjustment**: estimate 2.703 (SE 0.087), z = 0.22. Every assumption holds.
- **S34 DiD**: estimate 2.675 (SE 0.082), z = 0.56. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | **target** |  | 2.794 | 0.135 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | **target** |  | 2.703 | 0.087 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | violated | S15.1 | 2.692 | 0.086 | 0.12 ⚠ close to truth |
| S16 IV | absent |  | -20.959 | 101.716 | — |
| S18 IV with homogeneity | absent |  | -20.959 | 101.716 | — |
| S19 IV with full support | absent |  | -20.959 | 101.716 | — |
| S20 IV with no always-takers | violated | S20.1, S20.2 | -20.959 | 101.716 | 0.08 (imprecise) |
| S23 Nonparametric IV | absent |  | — | — | — |
| S24 IV quantile regression | absent |  | 9.810 | 6.712 | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | **target** |  | 2.675 | 0.082 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 2.675 | 0.082 | — |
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
| S15.1 Proxies are related to treatment and outcome | Testable | **yes** | Given the recorded covariates, `hygiene_v1` is unrelated to `uses_spring`: the hidden factor it measures plays no part in who is treated. | `no U term in the treatment equation` | {"t_u": 0.0, "t_mode": "random"} | data |
| S15.2 Proxy independence conditions hold | Untestable | no | | | | |
| S15.3 Completeness conditions hold | Untestable | no | | | | |
| S15.4 A confounding bridge function exists | Untestable | no | | | | |
| S15.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S15.6 No interference between units | Untestable | no | | | | |

### S20 IV with no always-takers

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S20.1 Instrument affects treatment | Testable | **yes** | `area_protected` does not change who gets `uses_spring`: treatment was assigned at random. | `no Z term in the treatment equation` | {"t_mode": "random", "t_z": 1.26} | data |
| S20.2 No treated units when the instrument is off | Testable | **yes** | Units without `area_protected` can still get `uses_spring` (always-takers exist). | `P(T=1 | Z=0) > 0` | {"t_mode": "random"} | data |
| S20.3 Instrument is as good as random | Untestable | no | | | | |
| S20.4 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S20.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S20.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All households come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `diarrhea_days` is recorded for the same households as `uses_spring`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S35 Staggered DiD | There are two outcome measurements per household and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are household-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are household-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S55 IV mediation | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S56 DiD mediation | No variable on the path from `uses_spring` to `diarrhea_days` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- first_stage_F (Z on T): 0.3
- P(T=1 | Z off): 0.478
- P(T=1 | Z on): 0.485
- corr(P1, T): -0.021
- baseline outcome gap, treated minus untreated: 0.059

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T ~ Bernoulli(0.47)
L = 0.54·T + 0.5·X1 + N(0,1)
M = 0.72·T + 0.4·X1 + 0·U + 0.79·W + 0.49·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.99·U + 0.77·W + 0.4·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.58·L + 0.47·M + εy
effect_i = 0.81 + 0.51·X2 + 0.44·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.99 − 0)·U + 0·W + (0.4 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.46·C1 + -0.41·C2 + 0.46·C3 + -0.44·C4
Y0part and Ypre += 0.57·C1 + 0.48·C2 + 0.57·C3 + 0.56·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

A rural water programme that protected natural springs in some areas and tracked household water use and child health. The data contain 6,000 rows.

`hh_size`, `female_head`, `ecoli_base`, `household_size`, `n_meds`, `smoker`, `bmi`, `sbp`, `insured_before` and `distance_km` were recorded at baseline, before `uses_spring`. `hygiene_v1` and `hygiene_v2` are two separate, imperfect measurements of the household's hygiene practices, which itself is not recorded. `area_protected` records whether the spring nearest the household was among those protected. It was determined by chance. `uses_spring` was assigned by a computer-generated lottery. `diarrhea_base` is the same outcome as `diarrhea_days`, measured once earlier; it was measured before `uses_spring` began. `satisfaction` was recorded at the follow-up, at the same time as `diarrhea_days`. Apart from its effect on `uses_spring`, `area_protected` has no effect on `diarrhea_days`. Without `uses_spring`, the change from `diarrhea_base` to `diarrhea_days` would on average have been the same for households that took `uses_spring` as for comparable households that did not. `hygiene_v1` and `hygiene_v2` have no effect on `diarrhea_days` themselves.



## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed household (1 = yes) |
| `ecoli_base` | E. coli at the home water source, log |
| `household_size` | household members |
| `n_meds` | regular medications |
| `smoker` | current smoker (1 = yes) |
| `bmi` | body-mass index |
| `sbp` | systolic blood pressure, mmHg |
| `insured_before` | insured in the year before (1 = yes) |
| `distance_km` | km to the nearest clinic |
| `hygiene_v1` | enumerator hygiene rating, visit 1 |
| `hygiene_v2` | enumerator hygiene rating, visit 2 |
| `area_protected` | the spring in the household's area was protected (1 = yes) |
| `uses_spring` | collects water mainly from the protected spring (1 = yes) |
| `diarrhea_base` | child diarrhoea days at baseline |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `diarrhea_days` | child diarrhoea days in the past month |

## Question

What is the average effect of drawing water mainly from the protected spring on child diarrhoea days in the past month among the households who actually received it?

# s_S59_09_full: S59 for PN

**PASSED** verification after 1 attempt(s). Domain: lentils. Archetype: xs. Generated deterministically by `idbench.det` (seed 456916406, replicate 9); no language model was used.

| Field | Value |
|---|---|
| Estimand | **PN**: Probability of Necessity (PN) |
| Target strategies | **S59** Experimental and observational data plus monotonicity |
| Question | Among children in the observational sample who chose the treatment (full immunisation) and for whom "no hospitalisation by 24 months" was yes, what is the probability that it would have been no without the treatment? |
| Truth | 0.3271 |
| Decoy violations picked (rotation) | {'iv': 'excl', 'rd': 'manip', 'did': 'ant'} |
| Also hold (logically implied) | S1 |
| Violated / absent | 1 / 35 |

## Target

- **S59 Experimental and observational data plus monotonicity**: estimate 0.348 (SE 0.052), z = 0.40. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | also holds |  | — | — | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | — | — | — |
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
| S59 Experimental and observational data plus monotonicity | **target** |  | 0.348 | 0.052 | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S1**: Holds in the experimental sample; it identifies the average effect there, which is one input to the probability of necessity.

## How each strategy was violated

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The family's health awareness, which was not recorded, raises both the chance of `full_immun` and `no_hosp`; {P1} and {P2} measure it only with error. | `T index += 0.91·U ;  Y += 1.04·U` | {"t_u": 0.91, "bu": 1.04} | description |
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
| S12 Transportability | All children come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `no_hosp` is recorded for the same children as `full_immun`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `full_immun` to `no_hosp` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `full_immun` from outside the child's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `full_immun` from outside the child's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `full_immun` from outside the child's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `full_immun` from outside the child's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `full_immun` from outside the child's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | `no_hosp` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per child and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `no_hosp` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are child-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are child-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are child-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `full_immun` to `no_hosp` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `full_immun` to `no_hosp` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `full_immun` to `no_hosp` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `full_immun` from outside the child's own choice. |
| S56 DiD mediation | No variable on the path from `full_immun` to `no_hosp` is recorded. |

## Data diagnostics


## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
S ~ Bernoulli(0.5)  (1 = trial);  T ~ Bernoulli(0.5) if S = 1, else T = 1{-0.17 + 0.73(0.6·X1 + X2 − 0.45) + 0.91·U + 1.3·s·Zc + 0(E − 0.5) + logistic > 0}
L = 0.63·T + 0.5·X1 + N(0,1)
M = 0.76·T + 0.4·X1 + 0·U + 0.58·W + 0.48·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.04·U + 0.68·W + 0.53·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.5·L + 0.58·M + εy
effect_i = 1.13 + 0·X2 + 0·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = 1{Ycont > 1.2}
Ypre = X1 + 0.6·X2 + (1.04 − 0)·U + 0·W + (0.53 − 0)·Rf + 0.54·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.41·C1 + -0.44·C2 + 0.37·C3 + -0.41·C4
Y0part and Ypre += 0.41·C1 + 0.45·C2 + 0.58·C3 + 0.46·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Village immunisation camps in a rural district, some of which gave families a bag of lentils for each completed vaccine. The data contain 6,000 rows.

`mother_school`, `girl`, `camp_km`, `bmi`, `insured_before`, `household_size`, `smoker`, `sbp`, `distance_km` and `n_meds` were recorded at baseline, before `full_immun`. The data combine a trial (`trial_village` = 1), in which `full_immun` was assigned by lottery, and an observational sample (`trial_village` = 0), in which children chose `full_immun` themselves. `no_hosp` is recorded as yes or no in both. `satisfaction` was recorded at the follow-up, at the same time as `no_hosp`. `full_immun` has the same effect on `no_hosp` for every child.



## Variables

| Column | Meaning |
|---|---|
| `mother_school` | mother's years of schooling |
| `girl` | girl (1 = yes) |
| `camp_km` | km to the immunisation camp |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `household_size` | household members |
| `smoker` | current smoker (1 = yes) |
| `sbp` | systolic blood pressure, mmHg |
| `distance_km` | km to the nearest clinic |
| `n_meds` | regular medications |
| `full_immun` | fully immunised (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `no_hosp` | no hospitalisation by 24 months (1 = yes) |
| `trial_village` | in the trial villages (1) or the neighbouring survey (0) |

## Question

Among children in the observational sample who chose the treatment (full immunisation) and for whom "no hospitalisation by 24 months" was yes, what is the probability that it would have been no without the treatment?

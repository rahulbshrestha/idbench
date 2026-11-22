# m_ATT_07_dataonly: S1 + S7 + S34 for ATT

**PASSED** verification after 1 attempt(s). Domain: eitc. Archetype: xs. Generated deterministically by `idbench.det` (seed 3065127195, replicate 7); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S1** Randomization, **S7** Backdoor adjustment, **S34** DiD |
| Question | What is the average effect of eligibility for the enlarged credit on hourly wage among the workers who actually received it? |
| Truth | 8.0287 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'protected'} |
| Also hold (logically implied) | none |
| Violated / absent | 0 / 35 |

## Target

- **S1 Randomization**: estimate 7.826 (SE 0.239), z = 0.85. Every assumption holds.
- **S7 Backdoor adjustment**: estimate 7.821 (SE 0.190), z = 1.09. Every assumption holds.
- **S34 DiD**: estimate 7.903 (SE 0.162), z = 0.78. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | **target** |  | 7.826 | 0.239 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | **target** |  | 7.821 | 0.190 | — |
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
| S34 DiD | **target** |  | 7.903 | 0.162 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 7.903 | 0.162 | — |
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

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All workers come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `wage` is recorded for the same workers as `credit_eligible`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `credit_eligible` to `wage` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `credit_eligible` from outside the worker's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `credit_eligible` from outside the worker's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `credit_eligible` from outside the worker's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `credit_eligible` from outside the worker's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `credit_eligible` from outside the worker's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S35 Staggered DiD | There are two outcome measurements per worker and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are worker-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are worker-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are worker-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `credit_eligible` to `wage` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `credit_eligible` to `wage` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `credit_eligible` to `wage` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `credit_eligible` from outside the worker's own choice. |
| S56 DiD mediation | No variable on the path from `credit_eligible` to `wage` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- baseline outcome gap, treated minus untreated: -0.033

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T ~ Bernoulli(0.48)
L = 0.62·T + 0.5·X1 + N(0,1)
M = 0.72·T + 0.4·X1 + 0·U + 0.81·W + 0.59·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.93·U + 0.7·W + 0.47·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.48·L + 0.41·M + εy
effect_i = 1 + 0.59·X2 + 0.5·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.93 − 0)·U + 0·W + (0.47 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.39·C1 + -0.35·C2 + 0.36·C3 + -0.44·C4
Y0part and Ypre += 0.5·C1 + 0.53·C2 + 0.49·C3 + 0.4·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
```

## Description the tested model sees

Payroll records across states with and without large state earned-income credits. The data contain 6,000 rows.

`age`, `female`, `school_years`, `disabled`, `moves`, `children`, `single_parent`, `rent_burden`, `benefit_months` and `hh_income` were recorded at baseline, before `credit_eligible`. `credit_eligible` was assigned by a computer-generated lottery. `wage_prev` is the same outcome as `wage`, measured once earlier; it was measured before `credit_eligible` began. `wellbeing` was recorded at the follow-up, at the same time as `wage`. Without `credit_eligible`, the change from `wage_prev` to `wage` would on average have been the same for workers that took `credit_eligible` as for comparable workers that did not.



## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `disabled` | household member with a disability (1 = yes) |
| `moves` | residential moves in the past 3 years |
| `children` | number of children |
| `single_parent` | single parent (1 = yes) |
| `rent_burden` | rent as share of income, % |
| `benefit_months` | months on benefits before baseline |
| `hh_income` | household income, $1000s |
| `credit_eligible` | eligible for the enlarged credit (1 = yes) |
| `wage_prev` | hourly wage before |
| `wellbeing` | well-being score at follow-up, 1–10 |
| `wage` | hourly wage, $ |

## Question

What is the average effect of eligibility for the enlarged credit on hourly wage among the workers who actually received it?

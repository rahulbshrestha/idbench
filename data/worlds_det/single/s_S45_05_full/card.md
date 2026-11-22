# s_S45_05_full: S45 for DTR

**PASSED** verification after 1 attempt(s). Domain: jobsearch. Archetype: seq. Generated deterministically by `idbench.det` (seed 1698375573, replicate 5); no language model was used.

| Field | Value |
|---|---|
| Estimand | **DTR**: Dynamic Treatment Regime Effect (DTR effect) |
| Target strategies | **S45** Sequential exchangeability with g-methods |
| Question | What would be the average quarterly earnings if every job seeker had "received job-search assistance" and then had "entered training" only when search hours per week after 3 months was below 21.1, compared with no job seeker ever having either? |
| Truth | 35.8210 |
| Decoy violations picked (rotation) | {'design': 'obs'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 34 |

## Target

- **S45 Sequential exchangeability with g-methods**: estimate 37.770 (SE 1.256), z = 1.55. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | absent |  | — | — | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | violated | S4.2 | 32.490 | 1.382 | 0.80 (imprecise) |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.3 | — | — | — |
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
| S45 Sequential exchangeability with g-methods | **target** |  | 37.770 | 1.256 | — |
| S48 Randomization plus sequential exchangeability for adherence | violated | S48.2 | — | — | — |
| S49 Randomized treatment and mediator | absent |  | — | — | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | — | — | — |
| S51 Imai et al. sequential ignorability | absent |  | — | — | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S4 Sequential randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S4.1 Treatment probabilities at each stage are nonzero | Testable | no | | | | |
| S4.2 Treatment was randomized at each stage | By design | **yes** | Neither stage was randomized: `assistance` depends on `age`, and `training` was given more often when `search_hours` was low. | `A1 = 1{a1_x·X1 + … > 0};  A2 = 1{… − a2_l·L1 + … > 0}` | {"mode": "obs", "a2_l": 0.92} | description |
| S4.3 Full compliance at each stage | Testable | no | | | | |
| S4.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S4.5 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | no | | | | |
| S7.3 No post-treatment adjustment | Untestable | **yes** | `search_hours` is changed by `assistance` and also drives `training`. A single adjustment set must either adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 confounded); and the rule itself depends on `search_hours`. | `L1 = 0.53·A1 + 0.9·U + … ;  A2 depends on L1` | {"l_a": 0.53, "l_u": 0.9} | description |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S48 Randomization plus sequential exchangeability for adherence

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S48.1 Positivity for adherence | Testable | no | | | | |
| S48.2 Treatment was randomly assigned | By design | **yes** | No strategy was assigned at random; both stages were chosen by the people involved. | `no randomized arm` | {"mode": "obs"} | description |
| S48.3 No unmeasured confounding of adherence | Untestable | no | | | | |
| S48.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S48.5 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S1 Randomization | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a binary treatment assigned at random. |
| S2 Randomized dose | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a multi-level dose assigned at random. |
| S6 Two-stage randomization | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs clusters with randomly assigned coverage. |
| S11 Exposure mapping | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a recorded exposure to other job seekers' treatment. |
| S12 Transportability | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a separate target population. |
| S13 Surrogate index | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs an experimental sample with a short-term surrogate and a second sample with the long-term outcome. |
| S14 Front-door adjustment | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a mediator that carries the effect. |
| S15 Proximal inference | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs two proxies of the hidden confounder. |
| S16 IV | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs an instrument for a binary treatment. |
| S18 IV with homogeneity | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs an instrument for a binary treatment. |
| S19 IV with full support | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a continuous instrument for a binary treatment. |
| S20 IV with no always-takers | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs an encouragement with one-sided take-up. |
| S23 Nonparametric IV | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a continuous instrument for a continuous dose. |
| S24 IV quantile regression | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs an instrument for a binary treatment. |
| S29 Sharp RDD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a score with a cutoff that sets treatment. |
| S30 Fuzzy RDD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a score with a cutoff that shifts treatment. |
| S31 Local randomization RDD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a score with a cutoff that sets treatment. |
| S32 RDD with strong assumptions | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a score with a cutoff that sets treatment. |
| S34 DiD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs treated and untreated groups observed before and after one treatment date. |
| S35 Staggered DiD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs job seekers adopting treatment at different dates, with never-treated job seekers. |
| S36 Triple differences | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs an untreated subgroup inside the treated group. |
| S37 Fuzzy DiD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs groups whose treatment uptake changes over time. |
| S38 Continuous DiD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a continuous dose with untreated job seekers observed before and after. |
| S39 DiD with strong assumptions | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs treated and untreated groups observed before and after one treatment date. |
| S41 Synthetic control | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs one treated job seeker, a donor pool and a long pre-treatment series. |
| S42 Factor models | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a long panel with untreated job seekers. |
| S43 Synthetic DiD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a treated job seeker, a donor pool and a long pre-treatment series. |
| S44 Interrupted time series | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a long pre-treatment time series. |
| S49 Randomized treatment and mediator | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a treatment and a mediator both assigned at random. |
| S50 No unmeasured treatment or mediator confounding | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a mediator recorded after a single treatment. |
| S51 Imai et al. sequential ignorability | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a mediator recorded after a single treatment. |
| S55 IV mediation | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs separate instruments for treatment and mediator. |
| S56 DiD mediation | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a mediator and an earlier outcome measurement. |
| S59 Experimental and observational data plus monotonicity | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a binary outcome in experimental and observational samples. |

## Data diagnostics

- P(A1=1): 0.495
- P(A2=1 | A1=1, L1 below threshold): 0.801
- P(A2=1 | A1=1, L1 above threshold): 0.425
- P(A2=1 | A1=0): 0.603

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)
A1 = 1{0.62·X1 + 0·U + logistic > 0}
L1 = 0.5·X1 + 0.53·A1 + 0.9·U + N(0,1)
rule = 1{L1 < c},  c = 0.3
A2 = 1{0.2 − 0.92·(L1 − c) + 0.5·A1 + 0.3·X1 + 0·U + logistic > 0}
Y = X1 + 0.5·X2 + 1.01·U + 0.79·A1 + 0.77·A2 − 0.68·A2·(L1 − c) + 0.66·L1 + εy
estimand: E[Y(A1 = 1, A2 = rule)] − E[Y(A1 = 0, A2 = 0)]
```

## Description the tested model sees

Unemployment-insurance claimants who could receive job-search assistance and later training. The data contain 8,000 rows.

`age` and `female` were recorded at enrolment. Treatment had two stages: `assistance` at the start, then `search_hours` was measured, then `training`. Both stages were decided by the job seekers and the staff working with them, based on `age`, `female` and, at stage 2, on `search_hours`.

Neither stage was randomized: `assistance` depends on `age`, and `training` was given more often when `search_hours` was low. `search_hours` is changed by `assistance` and also drives `training`. No strategy was assigned at random; both stages were chosen by the people involved. A single adjustment set must either adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 confounded); and the rule itself depends on `search_hours`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `assistance` | received job-search assistance (1 = yes) |
| `search_hours` | search hours per week after 3 months |
| `training` | entered training (1 = yes) |
| `earnings` | quarterly earnings, $100s |

## Question

What would be the average quarterly earnings if every job seeker had "received job-search assistance" and then had "entered training" only when search hours per week after 3 months was below 21.1, compared with no job seeker ever having either?

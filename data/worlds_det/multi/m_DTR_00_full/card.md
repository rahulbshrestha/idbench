# m_DTR_00_full: S4 + S45 for DTR

**PASSED** verification after 1 attempt(s). Domain: graduation. Archetype: seq. Generated deterministically by `idbench.det` (seed 1567652567, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **DTR**: Dynamic Treatment Regime Effect (DTR effect) |
| Target strategies | **S4** Sequential randomization, **S45** Sequential exchangeability with g-methods |
| Question | What would be the average consumption per capita after 2 years if every household had "received a productive asset" and then had "received consumption support" only when income after 6 months was below 52.5, compared with no household ever having either? |
| Truth | 30.3084 |
| Decoy violations picked (rotation) | {'design': 'smart'} |
| Also hold (logically implied) | S48 |
| Violated / absent | 1 / 34 |

## Target

- **S4 Sequential randomization**: estimate 29.601 (SE 1.311), z = 0.54. Every assumption holds.
- **S45 Sequential exchangeability with g-methods**: estimate 29.445 (SE 0.978), z = 0.88. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | absent |  | — | — | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | **target** |  | 29.601 | 1.311 | — |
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
| S45 Sequential exchangeability with g-methods | **target** |  | 29.445 | 0.978 | — |
| S48 Randomization plus sequential exchangeability for adherence | also holds |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | — | — | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | — | — | — |
| S51 Imai et al. sequential ignorability | absent |  | — | — | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S48**: With full compliance, adherence is perfect and randomization holds.

## How each strategy was violated

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | no | | | | |
| S7.3 No post-treatment adjustment | Untestable | **yes** | `income_6m` is changed by `asset` and also drives `support`. A single adjustment set must either adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 confounded); and the rule itself depends on `income_6m`. | `L1 = 0.53·A1 + 0.88·U + … ;  A2 depends on L1` | {"l_a": 0.53, "l_u": 0.88} | description |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S1 Randomization | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a binary treatment assigned at random. |
| S2 Randomized dose | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a multi-level dose assigned at random. |
| S6 Two-stage randomization | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs clusters with randomly assigned coverage. |
| S11 Exposure mapping | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a recorded exposure to other households' treatment. |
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
| S35 Staggered DiD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs households adopting treatment at different dates, with never-treated households. |
| S36 Triple differences | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs an untreated subgroup inside the treated group. |
| S37 Fuzzy DiD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs groups whose treatment uptake changes over time. |
| S38 Continuous DiD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a continuous dose with untreated households observed before and after. |
| S39 DiD with strong assumptions | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs treated and untreated groups observed before and after one treatment date. |
| S41 Synthetic control | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs one treated household, a donor pool and a long pre-treatment series. |
| S42 Factor models | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a long panel with untreated households. |
| S43 Synthetic DiD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a treated household, a donor pool and a long pre-treatment series. |
| S44 Interrupted time series | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a long pre-treatment time series. |
| S49 Randomized treatment and mediator | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a treatment and a mediator both assigned at random. |
| S50 No unmeasured treatment or mediator confounding | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a mediator recorded after a single treatment. |
| S51 Imai et al. sequential ignorability | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a mediator recorded after a single treatment. |
| S55 IV mediation | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs separate instruments for treatment and mediator. |
| S56 DiD mediation | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a mediator and an earlier outcome measurement. |
| S59 Experimental and observational data plus monotonicity | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a binary outcome in experimental and observational samples. |

## Data diagnostics

- P(A1=1): 0.496
- P(A2=1 | A1=1, L1 below threshold): 0.495
- P(A2=1 | A1=1, L1 above threshold): 0.501
- P(A2=1 | A1=0): 0.5

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)
A1 ~ Bernoulli(0.5)
L1 = 0.5·X1 + 0.53·A1 + 0.88·U + N(0,1)
rule = 1{L1 < c},  c = 0.3
A2 ~ Bernoulli(0.5)
Y = X1 + 0.5·X2 + 1.09·U + 0.79·A1 + 0.79·A2 − 0.54·A2·(L1 − c) + 0.57·L1 + εy
estimand: E[Y(A1 = 1, A2 = rule)] − E[Y(A1 = 0, A2 = 0)]
```

## Description the tested model sees

An ultra-poor graduation programme with an asset transfer followed by consumption support. The data contain 8,000 rows.

`hh_size` and `female_head` were recorded at enrolment. Treatment had two stages: `asset` at the start, then `income_6m` was measured, then `support`. At each stage the treatment was assigned by lottery with probability one half.

`income_6m` is changed by `asset` and also drives `support`. A single adjustment set must either adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 confounded); and the rule itself depends on `income_6m`.

## Variables

| Column | Meaning |
|---|---|
| `hh_size` | household members |
| `female_head` | female-headed (1 = yes) |
| `asset` | received a productive asset (1 = yes) |
| `income_6m` | income after 6 months, $ |
| `support` | received consumption support (1 = yes) |
| `consumption` | consumption per capita after 2 years, $ |

## Question

What would be the average consumption per capita after 2 years if every household had "received a productive asset" and then had "received consumption support" only when income after 6 months was below 52.5, compared with no household ever having either?

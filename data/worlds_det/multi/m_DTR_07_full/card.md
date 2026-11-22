# m_DTR_07_full: S45 + S48 for DTR

**PASSED** verification after 1 attempt(s). Domain: colombia_training. Archetype: seq. Generated deterministically by `idbench.det` (seed 3272929140, replicate 7); no language model was used.

| Field | Value |
|---|---|
| Estimand | **DTR**: Dynamic Treatment Regime Effect (DTR effect) |
| Target strategies | **S45** Sequential exchangeability with g-methods, **S48** Randomization plus sequential exchangeability for adherence |
| Question | What would be the average monthly wage if every young adult had "completed classroom training" and then had "completed an internship" only when skills test after classroom training was below 66.5, compared with no young adult ever having either? |
| Truth | 13.0518 |
| Decoy violations picked (rotation) | {'design': 'adhere'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 34 |

## Target

- **S45 Sequential exchangeability with g-methods**: estimate 13.153 (SE 0.332), z = 0.31. Every assumption holds.
- **S48 Randomization plus sequential exchangeability for adherence**: estimate 13.379 (SE 0.408), z = 0.80. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | absent |  | — | — | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | violated | S4.3 | 11.569 | 0.369 | 1.34 |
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
| S45 Sequential exchangeability with g-methods | **target** |  | 13.153 | 0.332 | — |
| S48 Randomization plus sequential exchangeability for adherence | **target** |  | 13.379 | 0.408 | — |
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
| S4.2 Treatment was randomized at each stage | By design | no | | | | |
| S4.3 Full compliance at each stage | Testable | **yes** | Units assigned to the strategy did not all follow it at stage 2; whether they did depends on `skills`. | `follows = 1{1 − 0.83·(L1 − c) + … > 0}` | {"c_l": 0.83} | data |
| S4.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S4.5 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | no | | | | |
| S7.3 No post-treatment adjustment | Untestable | **yes** | `skills` is changed by `classroom` and also drives `internship`. A single adjustment set must either adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 confounded); and the rule itself depends on `skills`. | `L1 = 0.56·A1 + 0.68·U + … ;  A2 depends on L1` | {"l_a": 0.56, "l_u": 0.68} | description |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S1 Randomization | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a binary treatment assigned at random. |
| S2 Randomized dose | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a multi-level dose assigned at random. |
| S6 Two-stage randomization | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs clusters with randomly assigned coverage. |
| S11 Exposure mapping | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a recorded exposure to other young adults' treatment. |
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
| S35 Staggered DiD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs young adults adopting treatment at different dates, with never-treated young adults. |
| S36 Triple differences | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs an untreated subgroup inside the treated group. |
| S37 Fuzzy DiD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs groups whose treatment uptake changes over time. |
| S38 Continuous DiD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a continuous dose with untreated young adults observed before and after. |
| S39 DiD with strong assumptions | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs treated and untreated groups observed before and after one treatment date. |
| S41 Synthetic control | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs one treated young adult, a donor pool and a long pre-treatment series. |
| S42 Factor models | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a long panel with untreated young adults. |
| S43 Synthetic DiD | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a treated young adult, a donor pool and a long pre-treatment series. |
| S44 Interrupted time series | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a long pre-treatment time series. |
| S49 Randomized treatment and mediator | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a treatment and a mediator both assigned at random. |
| S50 No unmeasured treatment or mediator confounding | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a mediator recorded after a single treatment. |
| S51 Imai et al. sequential ignorability | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a mediator recorded after a single treatment. |
| S55 IV mediation | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs separate instruments for treatment and mediator. |
| S56 DiD mediation | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a mediator and an earlier outcome measurement. |
| S59 Experimental and observational data plus monotonicity | Treatment is given in two stages, and the second stage responds to an intermediate measurement that the first stage changes. The strategy needs a binary outcome in experimental and observational samples. |

## Data diagnostics

- P(A1=1): 0.493
- P(A2=1 | A1=1, L1 below threshold): 0.825
- P(A2=1 | A1=1, L1 above threshold): 0.471
- P(A2=1 | A1=0): 0.0

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)
R ~ Bernoulli(0.5)  (assigned arm);  A1 = R
L1 = 0.5·X1 + 0.56·A1 + 0.68·U + N(0,1)
rule = 1{L1 < c},  c = 0.3
follows = 1{1 − 0.83·(L1 − c) + 0.4·X1 + 0·U + logistic > 0};  A2 = rule if R = 1 and follows;  1 − rule if R = 1 and not follows;  0 if R = 0
Y = X1 + 0.5·X2 + 1.13·U + 0.67·A1 + 0.91·A2 − 0.62·A2·(L1 − c) + 0.59·L1 + εy
estimand: E[Y(A1 = 1, A2 = rule)] − E[Y(A1 = 0, A2 = 0)]
```

## Description the tested model sees

A youth training programme with classroom training followed by an on-the-job internship. The data contain 8,000 rows.

`age` and `female` were recorded at enrolment. Treatment had two stages: `classroom` at the start, then `skills` was measured, then `internship`. Units were assigned by lottery (`arm`) either to a strategy (give `classroom`; then give `internship` only if `skills` is below 66.5) or to no treatment at either stage. Staff could depart from the strategy at stage 2 based on how the young adult was doing.

A single adjustment set must either adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 confounded); and the rule itself depends on `skills`. `skills` is changed by `classroom` and also drives `internship`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `arm` | randomized arm (1 = programme, 0 = control) |
| `classroom` | completed classroom training (1 = yes) |
| `skills` | skills test after classroom training |
| `internship` | completed an internship (1 = yes) |
| `wage` | monthly wage, $10s |

## Question

What would be the average monthly wage if every young adult had "completed classroom training" and then had "completed an internship" only when skills test after classroom training was below 66.5, compared with no young adult ever having either?

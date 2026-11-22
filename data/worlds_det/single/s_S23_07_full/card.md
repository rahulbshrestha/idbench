# s_S23_07_full: S23 for DOSE_RESPONSE

**PASSED** verification after 1 attempt(s). Domain: golden_dawn. Archetype: dose. Generated deterministically by `idbench.det` (seed 555674821, replicate 7); no language model was used.

| Field | Value |
|---|---|
| Estimand | **DOSE_RESPONSE**: Dose-Response Curve |
| Target strategies | **S23** Nonparametric IV |
| Question | Comparing two points on the dose-response curve of the refugee arrivals per capita: what is the average far-right vote share if the refugee arrivals per capita were set to 4.50 for every municipality, minus the average if it were set to 1.50? |
| Truth | 2.3200 |
| Decoy violations picked (rotation) | {'iv': 'protected', 'did': 'trend'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 34 |

## Target

- **S23 Nonparametric IV**: estimate 2.130 (SE 0.094), z = 2.01. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | absent |  | — | — | — |
| S2 Randomized dose | violated | S2.2 | 4.980 | 0.049 | 18.22 |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 5.400 | 0.044 | 23.10 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | — | — | — |
| S18 IV with homogeneity | absent |  | — | — | — |
| S19 IV with full support | absent |  | — | — | — |
| S20 IV with no always-takers | absent |  | — | — | — |
| S23 Nonparametric IV | **target** |  | 2.130 | 0.094 | — |
| S24 IV quantile regression | absent |  | — | — | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | — | — | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | violated | S38.1, S38.3 | 4.181 | 0.038 | 16.04 |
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
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## How each strategy was violated

### S2 Randomized dose

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S2.1 Each dose has a nonzero probability | Testable | no | | | | |
| S2.2 Dose was randomly assigned | By design | **yes** | The dose was not randomized: `arrivals` was chosen by the people involved; it depends on `pop_k`, `closeness_turkey` and the municipality's nationalist sentiment, which was not recorded. | `D = 2 + d_x·X1 + d_u·U + d_z·Z + noise` | {"d_mode": "index", "d_u": 0.94} | description |
| S2.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S2.4 Full compliance: dose received equals dose assigned | Testable | no | | | | |
| S2.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S2.6 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The municipality's nationalist sentiment, which was not recorded, raises both `arrivals` and `far_right`. | `D += 0.94·U ;  Y += 1.15·U` | {"d_u": 0.94, "bu": 1.15} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S38 Continuous DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S38.1 Some units stay untreated and doses vary among treated units | Testable | **yes** | Every municipality received a positive dose; no group stayed untreated. | `D > 0 for all units` | {"d_mode": "index"} | data |
| S38.2 Observed group composition is stable over time | Testable | no | | | | |
| S38.3 Without treatment, outcome trends would be parallel across dose groups | Untestable | **yes** | The municipality's nationalist sentiment, which was not recorded, matters more for `far_right` than it did for `far_right_prev`, and municipalities where the municipality's nationalist sentiment is higher take higher doses: high-dose municipalities were on a steeper path anyway. | `Ypre uses (1.15 − 0.7)·U ;  Y uses 1.15·U` | {"utrend": 0.7} | description |
| S38.4 Strong parallel trends: no selection into doses based on dose-specific effects, needed to compare doses | Untestable | no | | | | |
| S38.5 No anticipation | Untestable | no | | | | |
| S38.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S38.7 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S1 Randomization | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a binary treatment assigned at random. |
| S4 Sequential randomization | The treatment is a dose with many levels, recorded once per municipality. The strategy needs treatment randomized at two stages. |
| S6 Two-stage randomization | The treatment is a dose with many levels, recorded once per municipality. The strategy needs clusters with randomly assigned coverage. |
| S11 Exposure mapping | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a recorded exposure to other municipalities' treatment. |
| S12 Transportability | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a separate target population. |
| S13 Surrogate index | The treatment is a dose with many levels, recorded once per municipality. The strategy needs an experimental sample with a short-term surrogate and a second sample with the long-term outcome. |
| S14 Front-door adjustment | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a mediator that carries the effect. |
| S15 Proximal inference | The treatment is a dose with many levels, recorded once per municipality. The strategy needs two proxies of the hidden confounder. |
| S16 IV | The treatment is a dose with many levels, recorded once per municipality. The strategy needs an instrument for a binary treatment. |
| S18 IV with homogeneity | The treatment is a dose with many levels, recorded once per municipality. The strategy needs an instrument for a binary treatment. |
| S19 IV with full support | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a continuous instrument for a binary treatment. |
| S20 IV with no always-takers | The treatment is a dose with many levels, recorded once per municipality. The strategy needs an encouragement with one-sided take-up. |
| S24 IV quantile regression | The treatment is a dose with many levels, recorded once per municipality. The strategy needs an instrument for a binary treatment. |
| S29 Sharp RDD | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a score with a cutoff that sets treatment. |
| S30 Fuzzy RDD | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a score with a cutoff that shifts treatment. |
| S31 Local randomization RDD | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a score with a cutoff that sets treatment. |
| S32 RDD with strong assumptions | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a score with a cutoff that sets treatment. |
| S34 DiD | The treatment is a dose with many levels, recorded once per municipality. The strategy needs treated and untreated groups observed before and after one treatment date. |
| S35 Staggered DiD | The treatment is a dose with many levels, recorded once per municipality. The strategy needs municipalities adopting treatment at different dates, with never-treated municipalities. |
| S36 Triple differences | The treatment is a dose with many levels, recorded once per municipality. The strategy needs an untreated subgroup inside the treated group. |
| S37 Fuzzy DiD | The treatment is a dose with many levels, recorded once per municipality. The strategy needs groups whose treatment uptake changes over time. |
| S39 DiD with strong assumptions | The treatment is a dose with many levels, recorded once per municipality. The strategy needs treated and untreated groups observed before and after one treatment date. |
| S41 Synthetic control | The treatment is a dose with many levels, recorded once per municipality. The strategy needs one treated municipality, a donor pool and a long pre-treatment series. |
| S42 Factor models | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a long panel with untreated municipalities. |
| S43 Synthetic DiD | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a treated municipality, a donor pool and a long pre-treatment series. |
| S44 Interrupted time series | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a long pre-treatment time series. |
| S45 Sequential exchangeability with g-methods | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a treatment given at several times. |
| S48 Randomization plus sequential exchangeability for adherence | The treatment is a dose with many levels, recorded once per municipality. The strategy needs an assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a treatment and a mediator both assigned at random. |
| S50 No unmeasured treatment or mediator confounding | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a mediator recorded after a single treatment. |
| S51 Imai et al. sequential ignorability | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a mediator recorded after a single treatment. |
| S55 IV mediation | The treatment is a dose with many levels, recorded once per municipality. The strategy needs separate instruments for treatment and mediator. |
| S56 DiD mediation | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a mediator and an earlier outcome measurement. |
| S59 Experimental and observational data plus monotonicity | The treatment is a dose with many levels, recorded once per municipality. The strategy needs a binary outcome in experimental and observational samples. |

## Data diagnostics

- first_stage_F (Z on D): 3160.9
- share of units with zero dose: 0.001
- distinct dose values: 776

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
Z = Uniform(−1, 1) + 0·U
D = 2 + 0.41·X1 + 0.94·U + 1.4·Z + N(0, 0.7²)
Y = X1 + 0.6·X2 + 0.4·X3 + 1.15·U + 1.22·D + -0.16·D² + 0·U·D + 0·Z + εy
Ypre = X1 + 0.6·X2 + (1.15 − 0.7)·U + 0·D + 0.6·εy + √(1 − 0.6²)·εpre
estimand: E[Y(D = 3)] − E[Y(D = 1)]
```

## Description the tested model sees

Municipal election returns on islands that received different numbers of refugee arrivals. The data contain 8,000 rows.

`pop_k`, `tourism` and `unemp` were recorded at enrolment. `closeness_turkey` measures how easy it was for the municipality to obtain a high `arrivals`; it varies continuously across municipalities. `arrivals` was chosen by the municipalities and the staff working with them, taking account of `pop_k` and `closeness_turkey`. `far_right_prev` is the same outcome as `far_right`, measured once earlier; it was measured before any `arrivals`.

The municipality's nationalist sentiment, which was not recorded, raises both `arrivals` and `far_right`. The dose was not randomized: `arrivals` was chosen by the people involved; it depends on `pop_k`, `closeness_turkey` and the municipality's nationalist sentiment, which was not recorded. The municipality's nationalist sentiment, which was not recorded, matters more for `far_right` than it did for `far_right_prev`, and municipalities where the municipality's nationalist sentiment is higher take higher doses: high-dose municipalities were on a steeper path anyway.

## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `tourism` | tourism-dependent (1 = yes) |
| `unemp` | unemployment rate, % |
| `closeness_turkey` | closeness to the sea border (higher = closer) |
| `arrivals` | refugee arrivals per capita, ×10 |
| `far_right_prev` | far-right vote share at the previous election |
| `far_right` | far-right vote share, % |

## Question

Comparing two points on the dose-response curve of the refugee arrivals per capita: what is the average far-right vote share if the refugee arrivals per capita were set to 4.50 for every municipality, minus the average if it were set to 1.50?

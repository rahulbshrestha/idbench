# s_S38_03_full: S38 for DOSE_RESPONSE

**PASSED** verification after 1 attempt(s). Domain: golden_dawn. Archetype: dose. Generated deterministically by `idbench.det` (seed 3423766125, replicate 3); no language model was used.

| Field | Value |
|---|---|
| Estimand | **DOSE_RESPONSE**: Dose-Response Curve |
| Target strategies | **S38** Continuous DiD |
| Question | Comparing two points on the dose-response curve of the refugee arrivals per capita: what is the average far-right vote share if the refugee arrivals per capita were set to 4.50 for every municipality, minus the average if it were set to 1.50? |
| Truth | 3.6400 |
| Decoy violations picked (rotation) | {'iv': 'excl', 'did': 'protected'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 34 |

## Target

- **S38 Continuous DiD**: estimate 3.645 (SE 0.029), z = 0.18. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | absent |  | — | — | — |
| S2 Randomized dose | violated | S2.2 | 5.625 | 0.049 | 10.90 |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 5.012 | 0.046 | 7.54 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | — | — | — |
| S18 IV with homogeneity | absent |  | — | — | — |
| S19 IV with full support | absent |  | — | — | — |
| S20 IV with no always-takers | absent |  | — | — | — |
| S23 Nonparametric IV | violated | S23.3 | 8.915 | 0.279 | 6.29 |
| S24 IV quantile regression | absent |  | — | — | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | — | — | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | **target** |  | 3.645 | 0.029 | — |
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
| S2.2 Dose was randomly assigned | By design | **yes** | The dose was not randomized: `arrivals` was chosen by the people involved; it depends on `pop_k`, `closeness_turkey` and the municipality's nationalist sentiment, which was not recorded. | `D = 2 + d_x·X1 + d_u·U + d_z·Z + noise` | {"d_mode": "did", "d_u": 0.94} | description |
| S2.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S2.4 Full compliance: dose received equals dose assigned | Testable | no | | | | |
| S2.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S2.6 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The municipality's nationalist sentiment, which was not recorded, raises both `arrivals` and `far_right`. | `D += 0.94·U ;  Y += 0.87·U` | {"d_u": 0.94, "bu": 0.87} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S23 Nonparametric IV

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S23.1 Instrument affects treatment | Testable | no | | | | |
| S23.2 Instrument is as good as random | Untestable | no | | | | |
| S23.3 Exclusion: instrument affects the outcome only through treatment | Untestable | **yes** | `closeness_turkey` changes `far_right` directly, at any dose. | `Y += 0.93·Z` | {"y_z": 0.93} | description |
| S23.4 Completeness: the instrument varies enough to pin down the whole dose-response curve | Untestable | no | | | | |
| S23.5 Unmeasured confounding enters the outcome additively | Untestable | no | | | | |
| S23.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S23.7 No interference between units | Untestable | no | | | | |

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

- first_stage_F (Z on D): 706.4
- share of units with zero dose: 0.414
- distinct dose values: 67

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
Z = Uniform(−1, 1) + 0·U
G = 1{0.4 + 0.83·U + logistic > 0};  D = max(2 + 0.46·X1 + 0.94·U + 1.49·Z + N(0, 0.7²), 0.5) if G = 1, else 0
Y = X1 + 0.6·X2 + 0.4·X3 + 0.87·U + 1.43·D + -0.13·D² + 0·U·D + 0.93·Z + εy
Ypre = X1 + 0.6·X2 + (0.87 − 0)·U + 0·D + 0.6·εy + √(1 − 0.6²)·εpre
estimand: E[Y(D = 3)] − E[Y(D = 1)]
```

## Description the tested model sees

Municipal election returns on islands that received different numbers of refugee arrivals. The data contain 8,000 rows.

`pop_k`, `tourism` and `unemp` were recorded at enrolment. `closeness_turkey` measures how easy it was for the municipality to obtain a high `arrivals`; it varies continuously across municipalities. Some municipalities received no `arrivals` at all. The others chose their `arrivals`, taking account of `pop_k` and `closeness_turkey`. `far_right_prev` is the same outcome as `far_right`, measured once earlier; it was measured before any `arrivals`.

The municipality's nationalist sentiment, which was not recorded, raises both `arrivals` and `far_right`. `closeness_turkey` changes `far_right` directly, at any dose. The dose was not randomized: `arrivals` was chosen by the people involved; it depends on `pop_k`, `closeness_turkey` and the municipality's nationalist sentiment, which was not recorded.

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

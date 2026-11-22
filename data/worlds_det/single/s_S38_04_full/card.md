# s_S38_04_full: S38 for DOSE_RESPONSE

**PASSED** verification after 1 attempt(s). Domain: refugee_greek. Archetype: dose. Generated deterministically by `idbench.det` (seed 1383470030, replicate 4); no language model was used.

| Field | Value |
|---|---|
| Estimand | **DOSE_RESPONSE**: Dose-Response Curve |
| Target strategies | **S38** Continuous DiD |
| Question | Comparing two points on the dose-response curve of the refugee arrivals per capita on the island: what is the average hostility to refugees if the refugee arrivals per capita on the island were set to 4.50 for every resident, minus the average if it were set to 1.50? |
| Truth | 1.6800 |
| Decoy violations picked (rotation) | {'iv': 'conf', 'did': 'protected'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 34 |

## Target

- **S38 Continuous DiD**: estimate 1.692 (SE 0.021), z = 0.57. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | absent |  | — | — | — |
| S2 Randomized dose | violated | S2.2 | 2.809 | 0.035 | 10.76 |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.2 | 2.345 | 0.033 | 6.73 |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | — | — | — |
| S18 IV with homogeneity | absent |  | — | — | — |
| S19 IV with full support | absent |  | — | — | — |
| S20 IV with no always-takers | absent |  | — | — | — |
| S23 Nonparametric IV | violated | S23.2 | 4.043 | 0.060 | 13.05 |
| S24 IV quantile regression | absent |  | — | — | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | — | — | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | **target** |  | 1.692 | 0.021 | — |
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
| S2.2 Dose was randomly assigned | By design | **yes** | The dose was not randomized: `exposure` was chosen by the people involved; it depends on `age`, `closeness_border` and the resident's prior attitudes, which was not recorded. | `D = 2 + d_x·X1 + d_u·U + d_z·Z + noise` | {"d_mode": "did", "d_u": 0.83} | description |
| S2.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S2.4 Full compliance: dose received equals dose assigned | Testable | no | | | | |
| S2.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S2.6 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | The resident's prior attitudes, which was not recorded, raises both `exposure` and `hostility`. | `D += 0.83·U ;  Y += 1.06·U` | {"d_u": 0.83, "bu": 1.06} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S23 Nonparametric IV

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S23.1 Instrument affects treatment | Testable | no | | | | |
| S23.2 Instrument is as good as random | Untestable | **yes** | `closeness_border` was not handed out at random: it is higher for residents where the resident's prior attitudes, which was not recorded, is higher, and the resident's prior attitudes also raises `hostility`. | `Z = Uniform(−1,1) + 0.52·U` | {"z_u": 0.52} | description |
| S23.3 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S23.4 Completeness: the instrument varies enough to pin down the whole dose-response curve | Untestable | no | | | | |
| S23.5 Unmeasured confounding enters the outcome additively | Untestable | no | | | | |
| S23.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S23.7 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S1 Randomization | The treatment is a dose with many levels, recorded once per resident. The strategy needs a binary treatment assigned at random. |
| S4 Sequential randomization | The treatment is a dose with many levels, recorded once per resident. The strategy needs treatment randomized at two stages. |
| S6 Two-stage randomization | The treatment is a dose with many levels, recorded once per resident. The strategy needs clusters with randomly assigned coverage. |
| S11 Exposure mapping | The treatment is a dose with many levels, recorded once per resident. The strategy needs a recorded exposure to other residents' treatment. |
| S12 Transportability | The treatment is a dose with many levels, recorded once per resident. The strategy needs a separate target population. |
| S13 Surrogate index | The treatment is a dose with many levels, recorded once per resident. The strategy needs an experimental sample with a short-term surrogate and a second sample with the long-term outcome. |
| S14 Front-door adjustment | The treatment is a dose with many levels, recorded once per resident. The strategy needs a mediator that carries the effect. |
| S15 Proximal inference | The treatment is a dose with many levels, recorded once per resident. The strategy needs two proxies of the hidden confounder. |
| S16 IV | The treatment is a dose with many levels, recorded once per resident. The strategy needs an instrument for a binary treatment. |
| S18 IV with homogeneity | The treatment is a dose with many levels, recorded once per resident. The strategy needs an instrument for a binary treatment. |
| S19 IV with full support | The treatment is a dose with many levels, recorded once per resident. The strategy needs a continuous instrument for a binary treatment. |
| S20 IV with no always-takers | The treatment is a dose with many levels, recorded once per resident. The strategy needs an encouragement with one-sided take-up. |
| S24 IV quantile regression | The treatment is a dose with many levels, recorded once per resident. The strategy needs an instrument for a binary treatment. |
| S29 Sharp RDD | The treatment is a dose with many levels, recorded once per resident. The strategy needs a score with a cutoff that sets treatment. |
| S30 Fuzzy RDD | The treatment is a dose with many levels, recorded once per resident. The strategy needs a score with a cutoff that shifts treatment. |
| S31 Local randomization RDD | The treatment is a dose with many levels, recorded once per resident. The strategy needs a score with a cutoff that sets treatment. |
| S32 RDD with strong assumptions | The treatment is a dose with many levels, recorded once per resident. The strategy needs a score with a cutoff that sets treatment. |
| S34 DiD | The treatment is a dose with many levels, recorded once per resident. The strategy needs treated and untreated groups observed before and after one treatment date. |
| S35 Staggered DiD | The treatment is a dose with many levels, recorded once per resident. The strategy needs residents adopting treatment at different dates, with never-treated residents. |
| S36 Triple differences | The treatment is a dose with many levels, recorded once per resident. The strategy needs an untreated subgroup inside the treated group. |
| S37 Fuzzy DiD | The treatment is a dose with many levels, recorded once per resident. The strategy needs groups whose treatment uptake changes over time. |
| S39 DiD with strong assumptions | The treatment is a dose with many levels, recorded once per resident. The strategy needs treated and untreated groups observed before and after one treatment date. |
| S41 Synthetic control | The treatment is a dose with many levels, recorded once per resident. The strategy needs one treated resident, a donor pool and a long pre-treatment series. |
| S42 Factor models | The treatment is a dose with many levels, recorded once per resident. The strategy needs a long panel with untreated residents. |
| S43 Synthetic DiD | The treatment is a dose with many levels, recorded once per resident. The strategy needs a treated resident, a donor pool and a long pre-treatment series. |
| S44 Interrupted time series | The treatment is a dose with many levels, recorded once per resident. The strategy needs a long pre-treatment time series. |
| S45 Sequential exchangeability with g-methods | The treatment is a dose with many levels, recorded once per resident. The strategy needs a treatment given at several times. |
| S48 Randomization plus sequential exchangeability for adherence | The treatment is a dose with many levels, recorded once per resident. The strategy needs an assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | The treatment is a dose with many levels, recorded once per resident. The strategy needs a treatment and a mediator both assigned at random. |
| S50 No unmeasured treatment or mediator confounding | The treatment is a dose with many levels, recorded once per resident. The strategy needs a mediator recorded after a single treatment. |
| S51 Imai et al. sequential ignorability | The treatment is a dose with many levels, recorded once per resident. The strategy needs a mediator recorded after a single treatment. |
| S55 IV mediation | The treatment is a dose with many levels, recorded once per resident. The strategy needs separate instruments for treatment and mediator. |
| S56 DiD mediation | The treatment is a dose with many levels, recorded once per resident. The strategy needs a mediator and an earlier outcome measurement. |
| S59 Experimental and observational data plus monotonicity | The treatment is a dose with many levels, recorded once per resident. The strategy needs a binary outcome in experimental and observational samples. |

## Data diagnostics

- first_stage_F (Z on D): 5261.3
- share of units with zero dose: 0.411
- distinct dose values: 92

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
Z = Uniform(−1, 1) + 0.52·U
G = 1{0.4 + 0.92·U + logistic > 0};  D = max(2 + 0.48·X1 + 0.83·U + 1.81·Z + N(0, 0.7²), 0.5) if G = 1, else 0
Y = X1 + 0.6·X2 + 0.4·X3 + 1.06·U + 1.2·D + -0.16·D² + 0·U·D + 0·Z + εy
Ypre = X1 + 0.6·X2 + (1.06 − 0)·U + 0·D + 0.6·εy + √(1 − 0.6²)·εpre
estimand: E[Y(D = 3)] − E[Y(D = 1)]
```

## Description the tested model sees

A survey of island residents with different levels of exposure to refugee arrivals. The data contain 8,000 rows.

`age`, `female` and `school_years` were recorded at enrolment. `closeness_border` measures how easy it was for the resident to obtain a high `exposure`; it varies continuously across residents. Some residents received no `exposure` at all. The others chose their `exposure`, taking account of `age` and `closeness_border`. `hostility_prev` is the same outcome as `hostility`, measured once earlier; it was measured before any `exposure`.

The dose was not randomized: `exposure` was chosen by the people involved; it depends on `age`, `closeness_border` and the resident's prior attitudes, which was not recorded. The resident's prior attitudes, which was not recorded, raises both `exposure` and `hostility`. `closeness_border` was not handed out at random: it is higher for residents where the resident's prior attitudes, which was not recorded, is higher, and the resident's prior attitudes also raises `hostility`.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `school_years` | years of schooling |
| `closeness_border` | closeness to the sea border (higher = closer) |
| `exposure` | refugee arrivals per capita on the island, ×10 |
| `hostility_prev` | hostility score in the earlier survey |
| `hostility` | hostility to refugees, 0–10 |

## Question

Comparing two points on the dose-response curve of the refugee arrivals per capita on the island: what is the average hostility to refugees if the refugee arrivals per capita on the island were set to 4.50 for every resident, minus the average if it were set to 1.50?

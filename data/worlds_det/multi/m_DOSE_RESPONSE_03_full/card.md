# m_DOSE_RESPONSE_03_full: S2 + S7 for DOSE_RESPONSE

**PASSED** verification after 1 attempt(s). Domain: loan_ad. Archetype: dose. Generated deterministically by `idbench.det` (seed 995321648, replicate 3); no language model was used.

| Field | Value |
|---|---|
| Estimand | **DOSE_RESPONSE**: Dose-Response Curve |
| Target strategies | **S2** Randomized dose, **S7** Backdoor adjustment |
| Question | Comparing two points on the dose-response curve of the interest-rate discount: what is the average amount borrowed if the interest-rate discount were set to 4.5 for every client, minus the average if it were set to 1.5? |
| Truth | 11.2000 |
| Decoy violations picked (rotation) | {'iv': 'none', 'did': 'ant'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 34 |

## Target

- **S2 Randomized dose**: estimate 11.889 (SE 0.453), z = 1.52. Every assumption holds.
- **S7 Backdoor adjustment**: estimate 11.434 (SE 0.156), z = 1.50. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | absent |  | — | — | — |
| S2 Randomized dose | **target** |  | 11.889 | 0.453 | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | **target** |  | 11.434 | 0.156 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | — | — | — |
| S15 Proximal inference | absent |  | — | — | — |
| S16 IV | absent |  | — | — | — |
| S18 IV with homogeneity | absent |  | — | — | — |
| S19 IV with full support | absent |  | — | — | — |
| S20 IV with no always-takers | absent |  | — | — | — |
| S23 Nonparametric IV | violated | S23.1 | 8.465 | 24.624 | 0.04 (imprecise) |
| S24 IV quantile regression | absent |  | — | — | — |
| S29 Sharp RDD | absent |  | — | — | — |
| S30 Fuzzy RDD | absent |  | — | — | — |
| S31 Local randomization RDD | absent |  | — | — | — |
| S32 RDD with strong assumptions | absent |  | — | — | — |
| S34 DiD | absent |  | — | — | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | violated | S38.5 | 5.448 | 0.128 | 10.27 |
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

### S23 Nonparametric IV

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S23.1 Instrument affects treatment | Testable | **yes** | `branch_closeness` does not change `rate_cut`: the dose was assigned at random. | `no Z term in the dose equation` | {"d_z": 1.38, "d_mode": "random"} | data |
| S23.2 Instrument is as good as random | Untestable | no | | | | |
| S23.3 Exclusion: instrument affects the outcome only through treatment | Untestable | no | | | | |
| S23.4 Completeness: the instrument varies enough to pin down the whole dose-response curve | Untestable | no | | | | |
| S23.5 Unmeasured confounding enters the outcome additively | Untestable | no | | | | |
| S23.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S23.7 No interference between units | Untestable | no | | | | |

### S38 Continuous DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S38.1 Some units stay untreated and doses vary among treated units | Testable | no | | | | |
| S38.2 Observed group composition is stable over time | Testable | no | | | | |
| S38.3 Without treatment, outcome trends would be parallel across dose groups | Untestable | no | | | | |
| S38.4 Strong parallel trends: no selection into doses based on dose-specific effects, needed to compare doses | Untestable | no | | | | |
| S38.5 No anticipation | Untestable | **yes** | `borrow_prev` was measured after doses were known, and clients had already responded. | `Ypre += 0.36·D` | {"ant": 0.36} | description |
| S38.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S38.7 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S1 Randomization | The treatment is a dose with many levels, recorded once per client. The strategy needs a binary treatment assigned at random. |
| S4 Sequential randomization | The treatment is a dose with many levels, recorded once per client. The strategy needs treatment randomized at two stages. |
| S6 Two-stage randomization | The treatment is a dose with many levels, recorded once per client. The strategy needs clusters with randomly assigned coverage. |
| S11 Exposure mapping | The treatment is a dose with many levels, recorded once per client. The strategy needs a recorded exposure to other clients' treatment. |
| S12 Transportability | The treatment is a dose with many levels, recorded once per client. The strategy needs a separate target population. |
| S13 Surrogate index | The treatment is a dose with many levels, recorded once per client. The strategy needs an experimental sample with a short-term surrogate and a second sample with the long-term outcome. |
| S14 Front-door adjustment | The treatment is a dose with many levels, recorded once per client. The strategy needs a mediator that carries the effect. |
| S15 Proximal inference | The treatment is a dose with many levels, recorded once per client. The strategy needs two proxies of the hidden confounder. |
| S16 IV | The treatment is a dose with many levels, recorded once per client. The strategy needs an instrument for a binary treatment. |
| S18 IV with homogeneity | The treatment is a dose with many levels, recorded once per client. The strategy needs an instrument for a binary treatment. |
| S19 IV with full support | The treatment is a dose with many levels, recorded once per client. The strategy needs a continuous instrument for a binary treatment. |
| S20 IV with no always-takers | The treatment is a dose with many levels, recorded once per client. The strategy needs an encouragement with one-sided take-up. |
| S24 IV quantile regression | The treatment is a dose with many levels, recorded once per client. The strategy needs an instrument for a binary treatment. |
| S29 Sharp RDD | The treatment is a dose with many levels, recorded once per client. The strategy needs a score with a cutoff that sets treatment. |
| S30 Fuzzy RDD | The treatment is a dose with many levels, recorded once per client. The strategy needs a score with a cutoff that shifts treatment. |
| S31 Local randomization RDD | The treatment is a dose with many levels, recorded once per client. The strategy needs a score with a cutoff that sets treatment. |
| S32 RDD with strong assumptions | The treatment is a dose with many levels, recorded once per client. The strategy needs a score with a cutoff that sets treatment. |
| S34 DiD | The treatment is a dose with many levels, recorded once per client. The strategy needs treated and untreated groups observed before and after one treatment date. |
| S35 Staggered DiD | The treatment is a dose with many levels, recorded once per client. The strategy needs clients adopting treatment at different dates, with never-treated clients. |
| S36 Triple differences | The treatment is a dose with many levels, recorded once per client. The strategy needs an untreated subgroup inside the treated group. |
| S37 Fuzzy DiD | The treatment is a dose with many levels, recorded once per client. The strategy needs groups whose treatment uptake changes over time. |
| S39 DiD with strong assumptions | The treatment is a dose with many levels, recorded once per client. The strategy needs treated and untreated groups observed before and after one treatment date. |
| S41 Synthetic control | The treatment is a dose with many levels, recorded once per client. The strategy needs one treated client, a donor pool and a long pre-treatment series. |
| S42 Factor models | The treatment is a dose with many levels, recorded once per client. The strategy needs a long panel with untreated clients. |
| S43 Synthetic DiD | The treatment is a dose with many levels, recorded once per client. The strategy needs a treated client, a donor pool and a long pre-treatment series. |
| S44 Interrupted time series | The treatment is a dose with many levels, recorded once per client. The strategy needs a long pre-treatment time series. |
| S45 Sequential exchangeability with g-methods | The treatment is a dose with many levels, recorded once per client. The strategy needs a treatment given at several times. |
| S48 Randomization plus sequential exchangeability for adherence | The treatment is a dose with many levels, recorded once per client. The strategy needs an assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | The treatment is a dose with many levels, recorded once per client. The strategy needs a treatment and a mediator both assigned at random. |
| S50 No unmeasured treatment or mediator confounding | The treatment is a dose with many levels, recorded once per client. The strategy needs a mediator recorded after a single treatment. |
| S51 Imai et al. sequential ignorability | The treatment is a dose with many levels, recorded once per client. The strategy needs a mediator recorded after a single treatment. |
| S55 IV mediation | The treatment is a dose with many levels, recorded once per client. The strategy needs separate instruments for treatment and mediator. |
| S56 DiD mediation | The treatment is a dose with many levels, recorded once per client. The strategy needs a mediator and an earlier outcome measurement. |
| S59 Experimental and observational data plus monotonicity | The treatment is a dose with many levels, recorded once per client. The strategy needs a binary outcome in experimental and observational samples. |

## Data diagnostics

- first_stage_F (Z on D): 0.0
- share of units with zero dose: 0.195
- distinct dose values: 5

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
Z = Uniform(−1, 1) + 0·U
D ~ Uniform{0, 1, 2, 3, 4}  (assigned at random)
Y = X1 + 0.6·X2 + 0.4·X3 + 0.93·U + 1.38·D + -0.17·D² + 0·U·D + 0·Z + εy
Ypre = X1 + 0.6·X2 + (0.93 − 0)·U + 0.36·D + 0.6·εy + √(1 − 0.6²)·εpre
estimand: E[Y(D = 3)] − E[Y(D = 1)]
```

## Description the tested model sees

A consumer lender that mailed loan offers with randomly varied interest rates. The data contain 8,000 rows.

`age`, `female` and `prior_loans` were recorded at enrolment. `branch_closeness` measures how easy it was for the client to obtain a high `rate_cut`; it varies continuously across clients. `rate_cut` was assigned by lottery to one of five equally spaced levels from 0.0 to 6.0. `borrow_prev` is the same outcome as `borrowed`, measured once earlier; doses were already known when it was measured.

`borrow_prev` was measured after doses were known, and clients had already responded.

## Variables

| Column | Meaning |
|---|---|
| `age` | age in years |
| `female` | female (1 = yes) |
| `prior_loans` | prior loans |
| `branch_closeness` | closeness to a branch (higher = closer) |
| `rate_cut` | interest-rate discount, pp |
| `borrow_prev` | amount borrowed the year before |
| `borrowed` | amount borrowed, $100s |

## Question

Comparing two points on the dose-response curve of the interest-rate discount: what is the average amount borrowed if the interest-rate discount were set to 4.5 for every client, minus the average if it were set to 1.5?

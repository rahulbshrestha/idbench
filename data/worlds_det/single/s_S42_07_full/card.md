# s_S42_07_full: S42 for ATT

**PASSED** verification after 1 attempt(s). Domain: quebec_childcare. Archetype: panel. Generated deterministically by `idbench.det` (seed 383942144, replicate 7); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S42** Factor models |
| Question | What is the average effect of the universal childcare subsidy on employment rate of mothers of young children over the province-years in which it was in place? |
| Truth | 3.6119 |
| Decoy violations picked (rotation) | {'design': 'factor'} |
| Also hold (logically implied) | none |
| Violated / absent | 6 / 31 |

## Target

- **S42 Factor models**: estimate 3.621 (SE 0.211), z = 0.04. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | — | — | — |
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
| S34 DiD | violated | S34.2 | 5.560 | 0.454 | 1.43 |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | — | — | — |
| S41 Synthetic control | violated | S41.2, S41.1 | 5.078 | 0.503 | 0.97 (imprecise) |
| S42 Factor models | **target** |  | 3.621 | 0.211 | — |
| S43 Synthetic DiD | violated | S43.1 | 5.018 | 0.162 | 2.89 |
| S44 Interrupted time series | violated | S44.3, S44.2 | 3.966 | 0.200 | 0.59 (imprecise) |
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

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not assigned at random; the treated provinces were chosen. | `treatment follows unit characteristics` | {"mode": "factor"} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | What sets the treated provinces apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. | `Y(0) = a_i + delta_t + lam_i·F_t + e ;  a_i, lam_i unrecorded` | {"mode": "factor"} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S34 DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S34.1 Observed group composition is stable over time | Testable | no | | | | |
| S34.2 Parallel trends without treatment | Untestable | **yes** | The treated province responds more strongly than the average donor to a common factor that trends over time, so it would have pulled away from the donor average without treatment. | `lam_treated ≠ mean(lam_donors) ;  F_t trends` | {} | data |
| S34.3 No anticipation | Untestable | no | | | | |
| S34.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S34.5 No interference between units | Untestable | no | | | | |

### S41 Synthetic control

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S41.1 Donors reproduce the treated unit's pre-treatment outcomes | Testable | **yes** | The treated province's sensitivity to the common factor is larger than any donor's; no weighted average of donors grows as fast. | `lam_treated = max(lam_donors) + 0.64` | {} | data |
| S41.2 Treated unit lies within the donor range | Testable | **yes** | The treated province's sensitivity to the common factor is larger than any donor's; no weighted average of donors grows as fast. | `lam_treated = max(lam_donors) + 0.64` | {"lam_gap": 0.64} | data |
| S41.3 Pre-treatment relationship continues after treatment | Untestable | no | | | | |
| S41.4 No concurrent shock to the treated unit | Untestable | no | | | | |
| S41.5 No spillovers to donor units | Untestable | no | | | | |
| S41.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |

### S43 Synthetic DiD

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S43.1 Weighted units match pre-treatment trends | Testable | **yes** | The treated province's sensitivity to the common factor is larger than any donor's; no weighted average of donors grows as fast. | `lam_treated = max(lam_donors) + 0.64` | {} | data |
| S43.2 Weighted parallel trends continue | Untestable | no | | | | |
| S43.3 No concurrent shock to the treated unit | Untestable | no | | | | |
| S43.4 No spillovers to donor units | Untestable | no | | | | |
| S43.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |

### S44 Interrupted time series

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S44.1 Pre-treatment trend model fits the data | Testable | no | | | | |
| S44.2 Trend would have continued without treatment | Untestable | **yes** | Common conditions move irregularly from period to period, so a province's own past trend does not predict its path. | `delta_t and F_t are random walks` | {} | data |
| S44.3 No concurrent event at the interruption | Untestable | **yes** | Something else changed for every province at the date treatment began. | `delta_t += 0.97 from the first treated period on, for all units` | {"shock": 0.97} | description |
| S44.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S44.5 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a multi-level dose assigned at random. |
| S4 Sequential randomization | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs treatment randomized at two stages. |
| S6 Two-stage randomization | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs clusters with randomly assigned coverage. |
| S11 Exposure mapping | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a recorded exposure to other provinces' treatment. |
| S12 Transportability | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a separate target population. |
| S13 Surrogate index | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs an experimental sample with a short-term surrogate and a second sample with the long-term outcome. |
| S14 Front-door adjustment | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a mediator that carries the effect. |
| S15 Proximal inference | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs two proxies of the hidden confounder. |
| S16 IV | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs an instrument for a binary treatment. |
| S18 IV with homogeneity | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs an instrument for a binary treatment. |
| S19 IV with full support | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a continuous instrument for a binary treatment. |
| S20 IV with no always-takers | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs an encouragement with one-sided take-up. |
| S23 Nonparametric IV | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a continuous instrument for a continuous dose. |
| S24 IV quantile regression | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs an instrument for a binary treatment. |
| S29 Sharp RDD | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a score with a cutoff that sets treatment. |
| S30 Fuzzy RDD | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a score with a cutoff that shifts treatment. |
| S31 Local randomization RDD | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a score with a cutoff that sets treatment. |
| S32 RDD with strong assumptions | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a score with a cutoff that sets treatment. |
| S35 Staggered DiD | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs provinces adopting treatment at different dates, with never-treated provinces. |
| S36 Triple differences | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs an untreated subgroup inside the treated group. |
| S37 Fuzzy DiD | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs groups whose treatment uptake changes over time. |
| S38 Continuous DiD | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a continuous dose with untreated provinces observed before and after. |
| S39 DiD with strong assumptions | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs treated and untreated groups observed before and after one treatment date. |
| S45 Sequential exchangeability with g-methods | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a treatment given at several times. |
| S48 Randomization plus sequential exchangeability for adherence | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs an assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a treatment and a mediator both assigned at random. |
| S50 No unmeasured treatment or mediator confounding | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a mediator recorded after a single treatment. |
| S51 Imai et al. sequential ignorability | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a mediator recorded after a single treatment. |
| S55 IV mediation | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs separate instruments for treatment and mediator. |
| S56 DiD mediation | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a mediator and an earlier outcome measurement. |
| S59 Experimental and observational data plus monotonicity | One aggregate province is treated and the rest never are; each province is one time series. The strategy needs a binary outcome in experimental and observational samples. |

## Data diagnostics

- units: 41
- periods: 26
- treated units: 1
- synthetic control pre-period RMSE: 0.414
- treated pre-period mean vs donor range: [4.23, -1.23, 4.45]
- treated pre-period growth vs donor range: [3.47, 1.11, 2.57]

## SCM (raw scale; the released data are an affine rescaling)

```
1 treated unit and 40 donors, periods 1–26; treatment starts in period 21
donors: a_i ~ N(0,1), lam_i ~ Uniform(0.5, 1.5) [hidden]
treated unit: a_1 = 65th percentile of donors' a;  lam_1 = max(donors' lam) + 0.64
F_t = 0.12·t + random walk (sd 0.15);  delta_t = random walk (sd 0.2) + 0.97·1{t > 20}
Y_it(0) = a_i + delta_t + lam_i·F_t + N(0, 0.15²)
effect_1t = 1.99 · (1 + 0.06·(t − 20))
Y_it = Y_it(0) + D_it·effect_it
```

## Description the tested model sees

Province-year labour-force records across a large universal childcare subsidy introduced in one province. The data contain 1,066 rows.

The data follow 41 provinces over 26 years. One province adopted `subsidy` from year 21 on; none of the other 40 did.

Treatment was not assigned at random; the treated provinces were chosen. Something else changed for every province at the date treatment began. What sets the treated provinces apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate.

## Variables

| Column | Meaning |
|---|---|
| `province` | province |
| `year` | year |
| `subsidy` | universal childcare subsidy in place (1 = yes) |
| `mom_emp` | employment rate of mothers of young children, % |

## Question

What is the average effect of the universal childcare subsidy on employment rate of mothers of young children over the province-years in which it was in place?

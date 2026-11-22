# s_S35_09_full: S35 for ATT

**PASSED** verification after 1 attempt(s). Domain: minwage_border. Archetype: panel. Generated deterministically by `idbench.det` (seed 3735926702, replicate 9); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S35** Staggered DiD |
| Question | What is the average effect of the minimum-wage increase on restaurant employment over the county-quarters in which it was in place? |
| Truth | 5.7690 |
| Decoy violations picked (rotation) | {'design': 'staggered'} |
| Also hold (logically implied) | S34, S42, S43 |
| Violated / absent | 4 / 30 |

## Target

- **S35 Staggered DiD**: estimate 5.735 (SE 0.138), z = 0.24. Every assumption holds.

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
| S34 DiD | also holds |  | — | — | — |
| S35 Staggered DiD | **target** |  | 5.735 | 0.138 | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | — | — | — |
| S41 Synthetic control | violated | S41.2 | — | — | — |
| S42 Factor models | also holds |  | — | — | — |
| S43 Synthetic DiD | also holds |  | — | — | — |
| S44 Interrupted time series | violated | S44.3, S44.2 | 5.425 | 0.198 | 0.58 (imprecise) |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | — | — | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | — | — | — |
| S51 Imai et al. sequential ignorability | absent |  | — | — | — |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | absent |  | — | — | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S34**: Any single cohort against the never-treated units is a valid two-group DiD.
- **S42**: Untreated outcomes follow a low-rank factor model here, which is all the factor-model strategy needs.
- **S43**: Unit and time fixed effects are a special case of weighted parallel trends.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not assigned at random; the treated countys were chosen. | `treatment follows unit characteristics` | {"mode": "staggered"} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | What sets the treated countys apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. | `Y(0) = a_i + delta_t + lam_i·F_t + e ;  a_i, lam_i unrecorded` | {"mode": "staggered"} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

### S41 Synthetic control

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S41.1 Donors reproduce the treated unit's pre-treatment outcomes | Testable | no | | | | |
| S41.2 Treated unit lies within the donor range | Testable | **yes** | Adoption followed the county's level: every adopting county has a higher baseline `rest_emp` than every never-treated one, so the adopters lie outside the donor range. | `adopt if a_i > 0` | {} | data |
| S41.3 Pre-treatment relationship continues after treatment | Untestable | no | | | | |
| S41.4 No concurrent shock to the treated unit | Untestable | no | | | | |
| S41.5 No spillovers to donor units | Untestable | no | | | | |
| S41.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |

### S44 Interrupted time series

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S44.1 Pre-treatment trend model fits the data | Testable | no | | | | |
| S44.2 Trend would have continued without treatment | Untestable | **yes** | Common conditions move irregularly from period to period, so a county's own past trend does not predict its path. | `delta_t and F_t are random walks` | {} | data |
| S44.3 No concurrent event at the interruption | Untestable | **yes** | Something else changed for every county at the date treatment began. | `delta_t += 1.09 from the first treated period on, for all units` | {"shock": 1.09} | description |
| S44.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S44.5 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a multi-level dose assigned at random. |
| S4 Sequential randomization | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs treatment randomized at two stages. |
| S6 Two-stage randomization | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs clusters with randomly assigned coverage. |
| S11 Exposure mapping | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a recorded exposure to other counties' treatment. |
| S12 Transportability | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a separate target population. |
| S13 Surrogate index | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs an experimental sample with a short-term surrogate and a second sample with the long-term outcome. |
| S14 Front-door adjustment | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a mediator that carries the effect. |
| S15 Proximal inference | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs two proxies of the hidden confounder. |
| S16 IV | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs an instrument for a binary treatment. |
| S18 IV with homogeneity | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs an instrument for a binary treatment. |
| S19 IV with full support | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a continuous instrument for a binary treatment. |
| S20 IV with no always-takers | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs an encouragement with one-sided take-up. |
| S23 Nonparametric IV | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a continuous instrument for a continuous dose. |
| S24 IV quantile regression | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs an instrument for a binary treatment. |
| S29 Sharp RDD | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a score with a cutoff that sets treatment. |
| S30 Fuzzy RDD | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a score with a cutoff that shifts treatment. |
| S31 Local randomization RDD | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a score with a cutoff that sets treatment. |
| S32 RDD with strong assumptions | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a score with a cutoff that sets treatment. |
| S36 Triple differences | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs an untreated subgroup inside the treated group. |
| S37 Fuzzy DiD | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs groups whose treatment uptake changes over time. |
| S38 Continuous DiD | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a continuous dose with untreated counties observed before and after. |
| S39 DiD with strong assumptions | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs treated and untreated groups observed before and after one treatment date. |
| S45 Sequential exchangeability with g-methods | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a treatment given at several times. |
| S48 Randomization plus sequential exchangeability for adherence | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs an assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a treatment and a mediator both assigned at random. |
| S50 No unmeasured treatment or mediator confounding | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a mediator recorded after a single treatment. |
| S51 Imai et al. sequential ignorability | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a mediator recorded after a single treatment. |
| S55 IV mediation | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs separate instruments for treatment and mediator. |
| S56 DiD mediation | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a mediator and an earlier outcome measurement. |
| S59 Experimental and observational data plus monotonicity | Units adopt the treatment at different dates and are followed for 8 periods. The strategy needs a binary outcome in experimental and observational samples. |

## Data diagnostics

- units: 300
- periods: 8
- treated units: 158

## SCM (raw scale; the released data are an affine rescaling)

```
300 units, periods 1–8
a_i ~ N(0,1) [hidden];  adopt in period 4 if a_i > 0.6, in period 6 if 0 < a_i ≤ 0.6, never otherwise
delta_t = random walk (sd 0.4) + 1.09·1{t ≥ 4}
Y_it(0) = a_i + delta_t + 0·t·adopter_i + N(0, 0.5²)
effect_it = 1.96 · (1.5 if cohort 4 else 1) · (1 + 3·0.09·(t − adoption period))
Y_it = Y_it(0) + D_it·effect_it
```

## Description the tested model sees

County-quarter employment records along state borders as states raised minimum wages at different dates. The data contain 2,400 rows.

The data follow 300 countys over 8 quarters. Some countys adopted `min_wage_up` in quarter 4, some in quarter 6, and the rest never did; once adopted, `min_wage_up` stayed in place.

Treatment was not assigned at random; the treated countys were chosen. What sets the treated countys apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. Something else changed for every county at the date treatment began.

## Variables

| Column | Meaning |
|---|---|
| `county` | county |
| `quarter` | quarter |
| `min_wage_up` | state minimum wage raised (1 = yes) |
| `rest_emp` | restaurant employment, log ×100 |

## Question

What is the average effect of the minimum-wage increase on restaurant employment over the county-quarters in which it was in place?

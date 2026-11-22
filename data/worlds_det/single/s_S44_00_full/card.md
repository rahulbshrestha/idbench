# s_S44_00_full: S44 for ATT

**PASSED** verification after 2 attempt(s). Domain: nypd_memo. Archetype: panel. Generated deterministically by `idbench.det` (seed 2918036607, replicate 0); no language model was used.

| Field | Value |
|---|---|
| Estimand | **ATT**: Average Treatment Effect on the Treated (ATT) |
| Target strategies | **S44** Interrupted time series |
| Question | What is the average effect of the memo on stop practices on share of stops that found contraband over the precinct-months in which it was in place? |
| Truth | 4.0896 |
| Decoy violations picked (rotation) | {'design': 'its'} |
| Also hold (logically implied) | none |
| Violated / absent | 2 / 35 |

## Target

- **S44 Interrupted time series**: estimate 4.046 (SE 0.055), z = 0.80. Every assumption holds.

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
| S34 DiD | absent |  | — | — | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | — | — | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | **target** |  | 4.046 | 0.055 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not assigned at random; the treated precincts were chosen. | `treatment follows unit characteristics` | {"mode": "its"} | description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | **yes** | What sets the treated precincts apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate. | `Y(0) = a_i + delta_t + lam_i·F_t + e ;  a_i, lam_i unrecorded` | {"mode": "its"} | description |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a multi-level dose assigned at random. |
| S4 Sequential randomization | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs treatment randomized at two stages. |
| S6 Two-stage randomization | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs clusters with randomly assigned coverage. |
| S11 Exposure mapping | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a recorded exposure to other precincts' treatment. |
| S12 Transportability | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a separate target population. |
| S13 Surrogate index | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs an experimental sample with a short-term surrogate and a second sample with the long-term outcome. |
| S14 Front-door adjustment | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a mediator that carries the effect. |
| S15 Proximal inference | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs two proxies of the hidden confounder. |
| S16 IV | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs an instrument for a binary treatment. |
| S18 IV with homogeneity | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs an instrument for a binary treatment. |
| S19 IV with full support | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a continuous instrument for a binary treatment. |
| S20 IV with no always-takers | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs an encouragement with one-sided take-up. |
| S23 Nonparametric IV | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a continuous instrument for a continuous dose. |
| S24 IV quantile regression | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs an instrument for a binary treatment. |
| S29 Sharp RDD | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a score with a cutoff that sets treatment. |
| S30 Fuzzy RDD | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a score with a cutoff that shifts treatment. |
| S31 Local randomization RDD | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a score with a cutoff that sets treatment. |
| S32 RDD with strong assumptions | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a score with a cutoff that sets treatment. |
| S34 DiD | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs treated and untreated groups observed before and after one treatment date. |
| S35 Staggered DiD | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs precincts adopting treatment at different dates, with never-treated precincts. |
| S36 Triple differences | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs an untreated subgroup inside the treated group. |
| S37 Fuzzy DiD | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs groups whose treatment uptake changes over time. |
| S38 Continuous DiD | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a continuous dose with untreated precincts observed before and after. |
| S39 DiD with strong assumptions | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs treated and untreated groups observed before and after one treatment date. |
| S41 Synthetic control | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs one treated precinct, a donor pool and a long pre-treatment series. |
| S42 Factor models | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a long panel with untreated precincts. |
| S43 Synthetic DiD | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a treated precinct, a donor pool and a long pre-treatment series. |
| S45 Sequential exchangeability with g-methods | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a treatment given at several times. |
| S48 Randomization plus sequential exchangeability for adherence | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs an assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a treatment and a mediator both assigned at random. |
| S50 No unmeasured treatment or mediator confounding | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a mediator recorded after a single treatment. |
| S51 Imai et al. sequential ignorability | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a mediator recorded after a single treatment. |
| S55 IV mediation | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs separate instruments for treatment and mediator. |
| S56 DiD mediation | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a mediator and an earlier outcome measurement. |
| S59 Experimental and observational data plus monotonicity | Every precinct is treated on the same date; there are no untreated precincts. The strategy needs a binary outcome in experimental and observational samples. |

## Data diagnostics

- units: 41
- periods: 26
- treated units: 41

## SCM (raw scale; the released data are an affine rescaling)

```
41 units, periods 1–26; every unit is treated from period 21
a_i ~ N(0,1), b_i ~ Uniform(0.05, 0.25) [hidden]
Y_it(0) = a_i + b_i·t + N(0, 0.3²)
effect_it = 2.13 · (1 + 0.08·(t − 20))
Y_it = Y_it(0) + D_it·effect_it
```

## Description the tested model sees

Precinct-month records of police stops before and after a department memo on stop practices. The data contain 1,066 rows.

The data follow 41 precincts over 26 months. Every precinct adopted `memo` at the same time, from month 21 on; there is no precinct without it.

Treatment was not assigned at random; the treated precincts were chosen. What sets the treated precincts apart (their unrecorded level and their unrecorded sensitivity to common conditions) is not a recorded covariate.

## Variables

| Column | Meaning |
|---|---|
| `precinct` | precinct |
| `month` | month |
| `memo` | after the memo (1 = yes) |
| `hit_rate` | share of stops that found contraband, % |

## Question

What is the average effect of the memo on stop practices on share of stops that found contraband over the precinct-months in which it was in place?

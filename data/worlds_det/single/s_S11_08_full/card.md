# s_S11_08_full: S11 for SPILLOVER

**PASSED** verification after 1 attempt(s). Domain: microfinance_diffusion. Archetype: cluster. Generated deterministically by `idbench.det` (seed 1544045327, replicate 8); no language model was used.

| Field | Value |
|---|---|
| Estimand | **SPILLOVER**: Spillover Effect (Indirect Effect under Interference) |
| Target strategies | **S11** Exposure mapping |
| Question | For a household that does not itself get the treatment (being informed about the microfinance programme), what is the average change in participation score if the share of the other members of its village receiving it rises from 0.2 to 0.7? |
| Truth | 6.6000 |
| Decoy violations picked (rotation) | {'design': 'network'} |
| Also hold (logically implied) | none |
| Violated / absent | 3 / 34 |

## Target

- **S11 Exposure mapping**: estimate 4.839 (SE 1.367), z = 1.29. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.7 | 15.220 | 0.694 | 4.14 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | violated | S6.2 | 21.307 | 1.275 | 3.84 |
| S7 Backdoor adjustment | violated | S7.6 | — | — | — |
| S11 Exposure mapping | **target** |  | 4.839 | 1.367 | — |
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
| S1.2 Treatment was randomly assigned | By design | no | | | | |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | **yes** | An untreated household's `participation` rises with the share of the other members of its village who are treated, so one household's treatment changes other households' outcomes. | `Y += 1.32·EXPO for untreated units, 0.47·EXPO for treated units` | {"sp": 1.32, "sp_t": 0.47} | description |

### S6 Two-stage randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S6.1 Coverage varies across clusters | Testable | no | | | | |
| S6.2 Randomization held at both levels | By design | **yes** | Coverage was not randomized across clusters: clusters with higher `village_idx` treated more of their members, and `village_idx` also raises `participation`. | `P(T=1) = σ(−0.2 + 1.02·V) ;  Y += 0.71·V` | {"v_t": 1.02, "v_y": 0.71} | description |
| S6.3 No spillovers between clusters | Untestable | no | | | | |
| S6.4 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | no | | | | |
| S7.2 No unmeasured confounding given X | Untestable | no | | | | |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | **yes** | An untreated household's `participation` rises with the share of the other members of its village who are treated, so one household's treatment changes other households' outcomes. | `Y += 1.32·EXPO for untreated units, 0.47·EXPO for treated units` | {"sp": 1.32, "sp_t": 0.47} | description |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | Identifies a different estimand (DOSE_RESPONSE), not the one asked for. |
| S4 Sequential randomization | Identifies a different estimand (DTR), not the one asked for. |
| S12 Transportability | Identifies a different estimand (ATE, ATT, CATE), not the one asked for. |
| S13 Surrogate index | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S14 Front-door adjustment | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S15 Proximal inference | Identifies a different estimand (ATE, ATT, CATE), not the one asked for. |
| S16 IV | Identifies a different estimand (LATE), not the one asked for. |
| S18 IV with homogeneity | Identifies a different estimand (ATE), not the one asked for. |
| S19 IV with full support | Identifies a different estimand (ATE), not the one asked for. |
| S20 IV with no always-takers | Identifies a different estimand (ATT), not the one asked for. |
| S23 Nonparametric IV | Identifies a different estimand (DOSE_RESPONSE), not the one asked for. |
| S24 IV quantile regression | Identifies a different estimand (QTE), not the one asked for. |
| S29 Sharp RDD | Identifies a different estimand (CATE), not the one asked for. |
| S30 Fuzzy RDD | Identifies a different estimand (LATE), not the one asked for. |
| S31 Local randomization RDD | Identifies a different estimand (CATE), not the one asked for. |
| S32 RDD with strong assumptions | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | Identifies a different estimand (ATT), not the one asked for. |
| S36 Triple differences | Identifies a different estimand (ATT), not the one asked for. |
| S37 Fuzzy DiD | Identifies a different estimand (LATE), not the one asked for. |
| S38 Continuous DiD | Identifies a different estimand (DOSE_RESPONSE), not the one asked for. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | Identifies a different estimand (ATT), not the one asked for. |
| S42 Factor models | Identifies a different estimand (ATT), not the one asked for. |
| S43 Synthetic DiD | Identifies a different estimand (ATT), not the one asked for. |
| S44 Interrupted time series | Identifies a different estimand (ATT), not the one asked for. |
| S45 Sequential exchangeability with g-methods | Identifies a different estimand (DTR), not the one asked for. |
| S48 Randomization plus sequential exchangeability for adherence | Identifies a different estimand (DTR), not the one asked for. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S51 Imai et al. sequential ignorability | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S55 IV mediation | Identifies a different estimand (CDE, NDE, NIE), not the one asked for. |
| S56 DiD mediation | Identifies a different estimand (NDE, NIE), not the one asked for. |
| S59 Experimental and observational data plus monotonicity | Identifies a different estimand (PN), not the one asked for. |

## Data diagnostics

- cluster coverage: min / median / max: [0.0, 0.45, 1.0]
- corr(cluster coverage, V): 0.896
- slope of Y on EXPO among untreated units: 4.05

## SCM (raw scale; the released data are an affine rescaling)

```
300 clusters of 20 units
V ~ N(0,1) per cluster   c ~ N(0, 0.5²) per cluster [hidden]   X1 ~ N(0,1)
T ~ Bernoulli(clip(σ(−0.2 + 1.02·V), 0.08, 0.92))
EXPO = share of the other 19 members with T = 1
Y = X1 + 0.71·V + c + 1.04·T + (1.32 if T = 0 else 0.47)·EXPO + N(0,1)
estimand: E[Y(T = 0, EXPO = 0.7)] − E[Y(T = 0, EXPO = 0.2)] = 1.32·(0.7 − 0.2)
```

## Description the tested model sees

Village social networks surveyed before a microfinance institution entered the villages. The data contain 6,000 rows.

There are 300 villages with 20 households each. `village_idx` describes the village; `hh_size` describes the household. `share_informed_neighbours` is the share of the other members of the household's village who received `informed`. Each household received `informed` by lottery; the lottery odds were set village by village by the program.

An untreated household's `participation` rises with the share of the other members of its village who are treated, so one household's treatment changes other households' outcomes. Coverage was not randomized across clusters: clusters with higher `village_idx` treated more of their members, and `village_idx` also raises `participation`.

## Variables

| Column | Meaning |
|---|---|
| `village_id` | village |
| `village_idx` | village size index |
| `hh_size` | household members |
| `informed` | household leader informed (1 = yes) |
| `share_informed_neighbours` | share of network neighbours informed |
| `participation` | participation score |

## Question

For a household that does not itself get the treatment (being informed about the microfinance programme), what is the average change in participation score if the share of the other members of its village receiving it rises from 0.2 to 0.7?

# hs_S56_01_full: S56 for NIE

**PASSED** verification after 1 attempt(s). Domain: liberia_order. Archetype: xs. Generated deterministically by `idbench.det` (seed 689147305, replicate 1); no language model was used.

| Field | Value |
|---|---|
| Estimand | **NIE**: Natural Indirect Effect (NIE) |
| Target strategies | **S56** DiD mediation |
| Question | What is the average effect on violent incidents per 1000 of changing share of disputes resolved from its value without the treatment (completing the dispute-resolution training) to its value with it, for communities who receive the treatment? |
| Truth | 0.6968 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'none', 'did': 'protected'} |
| Also hold (logically implied) | S1, S7 |
| Violated / absent | 1 / 34 |

## Target

- **S56 DiD mediation**: estimate 0.687 (SE 0.059), z = 0.17. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | also holds |  | 2.422 | 0.334 | — |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | also holds |  | 2.680 | 0.211 | — |
| S11 Exposure mapping | absent |  | — | — | — |
| S12 Transportability | absent |  | — | — | — |
| S13 Surrogate index | absent |  | — | — | — |
| S14 Front-door adjustment | absent |  | 1.033 | 0.086 | — |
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
| S34 DiD | absent |  | 3.057 | 0.115 | — |
| S35 Staggered DiD | absent |  | — | — | — |
| S36 Triple differences | absent |  | — | — | — |
| S37 Fuzzy DiD | absent |  | — | — | — |
| S38 Continuous DiD | absent |  | — | — | — |
| S39 DiD with strong assumptions | absent |  | 3.057 | 0.115 | — |
| S41 Synthetic control | absent |  | — | — | — |
| S42 Factor models | absent |  | — | — | — |
| S43 Synthetic DiD | absent |  | — | — | — |
| S44 Interrupted time series | absent |  | — | — | — |
| S45 Sequential exchangeability with g-methods | absent |  | — | — | — |
| S48 Randomization plus sequential exchangeability for adherence | absent |  | — | — | — |
| S49 Randomized treatment and mediator | absent |  | 0.709 | 0.364 | — |
| S50 No unmeasured treatment or mediator confounding | absent |  | 1.535 | 0.250 | — |
| S51 Imai et al. sequential ignorability | violated | S51.3 | 1.007 | 0.109 | 0.94 (imprecise) |
| S55 IV mediation | absent |  | — | — | — |
| S56 DiD mediation | **target** |  | 0.687 | 0.059 | — |
| S59 Experimental and observational data plus monotonicity | absent |  | — | — | — |

Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. 'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.

## Strategies implied by the target

- **S1**: Treatment is randomized; this identifies the total effect only.
- **S7**: Randomization implies conditional exchangeability, so backdoor adjustment (with any baseline set) holds too.

## How each strategy was violated

### S51 Imai et al. sequential ignorability

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S51.1 Positivity for treatment and mediator | Testable | no | | | | |
| S51.2 Treatment is unconfounded given X | Untestable | no | | | | |
| S51.3 Mediator is unconfounded given treatment and X | Untestable | **yes** | The community's informal leadership, which was not recorded, moves both `resolved` and `violence`. | `M += 0.415·W ;  Y += 0.71·W` | {"m_w": 0.415, "y_w": 0.71} | description |
| S51.4 Cross-world independence: Y(t, m) ⫫ M(t′) | X | Untestable | no | | | | |
| S51.5 No mediator-outcome confounder is affected by treatment | Untestable | no | | | | |
| S51.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S51.7 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All communities come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `violence` is recorded for the same communities as `trained`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S29 Sharp RDD | No score with a cutoff is recorded. |
| S30 Fuzzy RDD | No score with a cutoff is recorded. |
| S31 Local randomization RDD | No score with a cutoff is recorded. |
| S32 RDD with strong assumptions | No score with a cutoff is recorded. |
| S34 DiD | Identifies a different estimand (ATT), not the one asked for. |
| S35 Staggered DiD | There are two outcome measurements per community and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | Identifies a different estimand (ATE), not the one asked for. |
| S41 Synthetic control | The data are community-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are community-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are community-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | Identifies a different estimand (CDE), not the one asked for. |
| S50 No unmeasured treatment or mediator confounding | Identifies a different estimand (CDE), not the one asked for. |
| S55 IV mediation | No instrument is recorded: no variable shifts `trained` from outside the community's own choice. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- effect of T on M (difference in means): 0.59
- baseline outcome gap, treated minus untreated: -0.262

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T ~ Bernoulli(0.5)
L = 0·T + 0.5·X1 + N(0,1)
M = 0.67·T + 0.4·X1 + 0·U + 0.415·W + 0.46·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.09·U + 0.71·W + 0.45·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.51·L + 0.52·M + εy
effect_i = 0.96 + 0.57·X2 + 0.43·U + 0·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.09 − 0)·U + 0.71·W + (0.45 − 0)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.44·C1 + -0.35·C2 + 0.36·C3 + -0.35·C4
Y0part and Ypre += 0.47·C1 + 0.51·C2 + 0.41·C3 + 0.48·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.6·(X1² − 1);  Y0part and Ypre += 0.87·(X1² − 1) + 0.87·X3·(X2 − 0.45)
```

## Description the tested model sees

Rural communities in which local leaders were offered training in alternative dispute resolution. The data contain 1,500 rows.

`pop_k`, `plantation`, `road_km`, `registered_years`, `church`, `union_hh`, `precinct_density`, `party_id`, `homeowner` and `news_days` were recorded at baseline, before `trained`. `trained` was assigned by a computer-generated lottery. `resolved` also depended on the community's informal leadership, which was not recorded and which also shapes `violence`. `violence_base` is the same outcome as `violence`, measured once earlier; it was measured before `trained` began. `meetings` and `resolved` were measured after `trained` began and before `violence`. `interest_followup` comes from the follow-up survey. Without `trained`, the change from `violence_base` to `violence` would on average have been the same for communities that took `trained` as for comparable communities that did not.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, hundreds |
| `plantation` | near a plantation (1 = yes) |
| `road_km` | km to a road |
| `registered_years` | years registered to vote |
| `church` | attends religious services weekly (1 = yes) |
| `union_hh` | union household (1 = yes) |
| `precinct_density` | precinct population density, log |
| `party_id` | party identification, 1–7 |
| `homeowner` | owns a home (1 = yes) |
| `news_days` | days a week following the news |
| `trained` | leaders completed the training (1 = yes) |
| `meetings` | community meetings held |
| `resolved` | share of disputes resolved, % |
| `violence_base` | violent incidents at baseline |
| `interest_followup` | political interest at follow-up, 1–4 |
| `violence` | violent incidents per 1000 |

## Question

What is the average effect on violent incidents per 1000 of changing share of disputes resolved from its value without the treatment (completing the dispute-resolution training) to its value with it, for communities who receive the treatment?

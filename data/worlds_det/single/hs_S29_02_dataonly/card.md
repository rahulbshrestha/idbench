# hs_S29_02_dataonly: S29 for CATE

**PASSED** verification after 1 attempt(s). Domain: incumbency_dis. Archetype: xs. Generated deterministically by `idbench.det` (seed 1515786325, replicate 2); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CATE**: Conditional Average Treatment Effect (CATE) |
| Target strategies | **S29** Sharp RDD |
| Question | What is the average effect of holding the mayor's office on party's vote share for all municipalities exactly at the threshold value 0.0 of the party's margin at the previous election (every such municipality, whatever its treatment would have been)? |
| Truth | 22.0092 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'protected', 'did': 'rtrend'} |
| Also hold (logically implied) | S31 |
| Violated / absent | 2 / 34 |

## Target

- **S29 Sharp RDD**: estimate 27.943 (SE 4.315), z = 1.38. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 35.382 | 1.588 | 2.81 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.1 | 23.172 | 1.842 | 0.21 (imprecise) |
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
| S29 Sharp RDD | **target** |  | 27.943 | 4.315 | — |
| S30 Fuzzy RDD | absent |  | 27.151 | 4.773 | — |
| S31 Local randomization RDD | also holds |  | 29.889 | 3.909 | — |
| S32 RDD with strong assumptions | absent |  | 27.943 | 4.315 | — |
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

## Strategies implied by the target

- **S31**: With no manipulation and no other change at the cutoff, units in a narrow window are as good as randomized.

## How each strategy was violated

### S1 Randomization

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S1.1 Each arm has a nonzero treatment probability | By design | no | | | | |
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `incumbent` was set by the rule `margin` >= cutoff, not at random. | `T mode = sharp` | {"t_mode": "sharp", "t_u": 0.415} | data + description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | **yes** | Treatment is a deterministic function of recorded variables, so no covariate profile contains both treated and untreated municipalities. | `T = 1{R >= 0}` | {"t_mode": "sharp"} | data |
| S7.2 No unmeasured confounding given X | Untestable | no | | | | |
| S7.3 No post-treatment adjustment | Untestable | no | | | | |
| S7.4 Outcome or propensity model is correct, if a model is used | Untestable | no | | | | |
| S7.5 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S7.6 No interference between units | Untestable | no | | | | |

## Strategies the data cannot support

| Strategy | Why |
|---|---|
| S2 Randomized dose | The treatment is binary; there is no multi-level dose. |
| S4 Sequential randomization | Treatment is given once; there is no second treatment stage. |
| S6 Two-stage randomization | Units are sampled independently; there are no clusters with assigned coverage. |
| S11 Exposure mapping | Units are sampled independently; no network or cluster exposure is recorded. |
| S12 Transportability | All municipalities come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `vote_share` is recorded for the same municipalities as `incumbent`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `incumbent` to `vote_share` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `incumbent` from outside the municipality's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `incumbent` from outside the municipality's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `incumbent` from outside the municipality's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `incumbent` from outside the municipality's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `incumbent` from outside the municipality's own choice. |
| S30 Fuzzy RDD | Identifies a different estimand (LATE), not the one asked for. |
| S32 RDD with strong assumptions | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S34 DiD | `vote_share` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per municipality and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `vote_share` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are municipality-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are municipality-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are municipality-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `incumbent` to `vote_share` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `incumbent` to `vote_share` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `incumbent` to `vote_share` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `incumbent` from outside the municipality's own choice. |
| S56 DiD mediation | No variable on the path from `incumbent` to `vote_share` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- jump in P(T) at the cutoff (|R| < 0.25): 1.0
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 0.95

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = E
L = 0.57·T + 0.5·X1 + N(0,1)
M = 0.93·T + 0.4·X1 + 0·U + 0.345·W + 0.54·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 0.99·U + 0.56·W + 0.44·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.56·L + 0.45·M + εy
effect_i = 1.11 + 0.49·X2 + 0.43·U + 0.54·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (0.99 − 0)·U + 0·W + (0.44 − 0.23)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.36·C1 + -0.38·C2 + 0.35·C3 + -0.41·C4
Y0part and Ypre += 0.48·C1 + 0.44·C2 + 0.46·C3 + 0.55·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.49·(X1² − 1);  Y0part and Ypre += 0.66·(X1² − 1) + 0.66·X3·(X2 − 0.45)
```

## Description the tested model sees

Municipal election returns in a country with frequent close mayoral races. The data contain 1,500 rows.

`pop_k`, `urban`, `income_idx`, `precinct_density`, `church`, `registered_years`, `party_id`, `union_hh`, `news_days` and `homeowner` were recorded at baseline, before `incumbent`. `margin` is the party's vote margin at the previous election; a margin of 0.0 separates winning from losing. `incumbent` was given to every municipality with `margin` at or above 0.0 and to no municipality below it. `interest_followup` comes from the follow-up survey. Nothing else changes for municipalities at the cutoff of `margin`.



## Variables

| Column | Meaning |
|---|---|
| `pop_k` | population, thousands |
| `urban` | urban municipality (1 = yes) |
| `income_idx` | income index |
| `precinct_density` | precinct population density, log |
| `church` | attends religious services weekly (1 = yes) |
| `registered_years` | years registered to vote |
| `party_id` | party identification, 1–7 |
| `union_hh` | union household (1 = yes) |
| `news_days` | days a week following the news |
| `homeowner` | owns a home (1 = yes) |
| `margin` | party's margin at the previous election, pp |
| `incumbent` | party held the mayor's office (1 = yes) |
| `interest_followup` | political interest at follow-up, 1–4 |
| `vote_share` | party's vote share, % |

## Question

What is the average effect of holding the mayor's office on party's vote share for all municipalities exactly at the threshold value 0.0 of the party's margin at the previous election (every such municipality, whatever its treatment would have been)?

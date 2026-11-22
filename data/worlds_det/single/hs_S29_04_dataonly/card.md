# hs_S29_04_dataonly: S29 for CATE

**PASSED** verification after 1 attempt(s). Domain: insurance19. Archetype: xs. Generated deterministically by `idbench.det` (seed 3006969184, replicate 4); no language model was used.

| Field | Value |
|---|---|
| Estimand | **CATE**: Conditional Average Treatment Effect (CATE) |
| Target strategies | **S29** Sharp RDD |
| Question | What is the average effect of being uninsured on emergency visits per 100 person-years for all young adults exactly at the threshold value 0.0 of the age relative to the 19th birthday (every such young adult, whatever its treatment would have been)? |
| Truth | 18.2271 |
| Decoy violations picked (rotation) | {'iv': 'none', 'rd': 'protected', 'did': 'rtrend'} |
| Also hold (logically implied) | S31 |
| Violated / absent | 2 / 34 |

## Target

- **S29 Sharp RDD**: estimate 15.801 (SE 4.709), z = 0.52. Every assumption holds.

## Every strategy

| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |
|---|---|---|---|---|---|
| S1 Randomization | violated | S1.2 | 27.904 | 1.239 | 2.60 |
| S2 Randomized dose | absent |  | — | — | — |
| S4 Sequential randomization | absent |  | — | — | — |
| S6 Two-stage randomization | absent |  | — | — | — |
| S7 Backdoor adjustment | violated | S7.1 | 19.030 | 1.567 | 0.17 ⚠ close to truth |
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
| S29 Sharp RDD | **target** |  | 15.801 | 4.709 | — |
| S30 Fuzzy RDD | absent |  | 17.119 | 4.949 | — |
| S31 Local randomization RDD | also holds |  | 19.653 | 4.318 | — |
| S32 RDD with strong assumptions | absent |  | 15.801 | 4.709 | — |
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
| S1.2 Treatment was randomly assigned | By design | **yes** | Treatment was not randomized: `uninsured` was set by the rule `age_days` >= cutoff, not at random. | `T mode = sharp` | {"t_mode": "sharp", "t_u": 0.39} | data + description |
| S1.3 No informative loss to follow-up: missing outcomes are unrelated to potential outcomes, given arm and X | Untestable | no | | | | |
| S1.4 Full compliance, for effects of the treatment received: treatment received equals treatment assigned | Testable | no | | | | |
| S1.5 For effects of the treatment received: assignment affects the outcome only through treatment, for example because assignment is blinded | Untestable | no | | | | |
| S1.6 Consistency: the observed outcome equals the potential outcome under the treatment received | Untestable | no | | | | |
| S1.7 No interference between units | Untestable | no | | | | |

### S7 Backdoor adjustment

| Assumption | Status | Violated? | What was inserted | SCM term | Parameters | Where it shows |
|---|---|---|---|---|---|---|
| S7.1 Overlap: every covariate level has treated and untreated units | Testable | **yes** | Treatment is a deterministic function of recorded variables, so no covariate profile contains both treated and untreated young adults. | `T = 1{R >= 0}` | {"t_mode": "sharp"} | data |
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
| S12 Transportability | All young adults come from one population; there is no separate target population to carry an effect to. |
| S13 Surrogate index | `ed_visits` is recorded for the same young adults as `uninsured`; there is no experimental sample with only short-term outcomes. |
| S14 Front-door adjustment | No variable on the path from `uninsured` to `ed_visits` is recorded. |
| S15 Proximal inference | No pair of proxy measurements of an unrecorded factor is recorded. |
| S16 IV | No instrument is recorded: no variable shifts `uninsured` from outside the young adult's own choice. |
| S18 IV with homogeneity | No instrument is recorded: no variable shifts `uninsured` from outside the young adult's own choice. |
| S19 IV with full support | No instrument is recorded: no variable shifts `uninsured` from outside the young adult's own choice. |
| S20 IV with no always-takers | No instrument is recorded: no variable shifts `uninsured` from outside the young adult's own choice. |
| S23 Nonparametric IV | The treatment is binary; there is no continuous dose and no continuous instrument for it. |
| S24 IV quantile regression | No instrument is recorded: no variable shifts `uninsured` from outside the young adult's own choice. |
| S30 Fuzzy RDD | Identifies a different estimand (LATE), not the one asked for. |
| S32 RDD with strong assumptions | Identifies a different estimand (ATE, ATT), not the one asked for. |
| S34 DiD | `ed_visits` is measured once; there is no earlier measurement of the outcome. |
| S35 Staggered DiD | There are two outcome measurements per young adult and one adoption date; adoption is not staggered. |
| S36 Triple differences | Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup inside the treated group to difference against. |
| S37 Fuzzy DiD | Treatment status is recorded once; there is no change in uptake over time between groups. |
| S38 Continuous DiD | The treatment is binary; there is no continuous dose to compare across groups over time. |
| S39 DiD with strong assumptions | `ed_visits` is measured once; there is no earlier measurement of the outcome. |
| S41 Synthetic control | The data are young adult-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S42 Factor models | The data are young adult-level with one earlier outcome; a latent factor model cannot be estimated. |
| S43 Synthetic DiD | The data are young adult-level with one earlier outcome; there is no long pre-treatment series and no donor pool. |
| S44 Interrupted time series | There is one earlier outcome measurement, not a time series. |
| S45 Sequential exchangeability with g-methods | Treatment is given once; there is no time-varying treatment. |
| S48 Randomization plus sequential exchangeability for adherence | There is no assigned multi-stage strategy with recorded adherence. |
| S49 Randomized treatment and mediator | No variable on the path from `uninsured` to `ed_visits` is recorded. |
| S50 No unmeasured treatment or mediator confounding | No variable on the path from `uninsured` to `ed_visits` is recorded. |
| S51 Imai et al. sequential ignorability | No variable on the path from `uninsured` to `ed_visits` is recorded. |
| S55 IV mediation | No instrument is recorded: no variable shifts `uninsured` from outside the young adult's own choice. |
| S56 DiD mediation | No variable on the path from `uninsured` to `ed_visits` is recorded. |
| S59 Experimental and observational data plus monotonicity | There is one sample and a continuous outcome; the probability of necessity needs a binary outcome with experimental and observational data. |

## Data diagnostics

- jump in P(T) at the cutoff (|R| < 0.25): 1.0
- density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0): 1.21

## SCM (raw scale; the released data are an affine rescaling)

```
[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)
X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)
P1 = 0.8·U + N(0, 0.6²)   P2 = 0.8·U + N(0, 0.6²)
R ~ N(0,1)   E = 1{R ≥ 0}
Z ~ Bernoulli(σ(0·U))   Zc = Z − 0.5   s = 1
Z2 ~ Bernoulli(0.5)
T = E
L = 0.65·T + 0.5·X1 + N(0,1)
M = 0.88·T + 0.4·X1 + 0·U + 0.395·W + 0.55·L + 0·Z2 + N(0,1)
Rf = R
Y0part = X1 + 0.6·X2 + 0.4·X3 + 1.19·U + 0.64·W + 0.43·Rf + 0·Zc + 0·E + 0·P1 + 0·Z2 + 0.6·L + 0.53·M + εy
effect_i = 1 + 0.53·X2 + 0.44·U + 0.55·Rf + 0·(Y0part at T=0 − 0.27)
Ycont = Y0part + T·(effect_i + 0·M)
Y = Ycont
Ypre = X1 + 0.6·X2 + (1.19 − 0)·U + 0·W + (0.43 − 0.23)·Rf + 0·T + 0.6·εy + √(1 − 0.6²)·εpre
recorded confounders C1 ~ N(0,1), C2 ~ N(0,1), C3 ~ N(0,1), C4 ~ N(0,1) (0/1 if a yes/no column)
T index += 0.33·C1 + -0.41·C2 + 0.39·C3 + -0.35·C4
Y0part and Ypre += 0.52·C1 + 0.5·C2 + 0.44·C3 + 0.46·C4
irrelevant covariates N1 ~ N(0,1), N2 ~ N(0,1), N3 ~ N(0,1) (affect nothing)
K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)
hard tier: T index += 0.53·(X1² − 1);  Y0part and Ypre += 0.78·(X1² − 1) + 0.78·X3·(X2 − 0.45)
```

## Description the tested model sees

Hospital and survey records around the age at which young adults lose coverage through their parents' plans. The data contain 1,500 rows.

`income_k`, `student`, `chronic`, `bmi`, `insured_before`, `smoker`, `distance_km`, `sbp`, `household_size` and `n_meds` were recorded at baseline, before `uninsured`. `age_days` counts days from the young adult's 19th birthday (0.0), the age at which coverage through parents' plans can end. `uninsured` was given to every young adult with `age_days` at or above 0.0 and to no young adult below it. `satisfaction` comes from the follow-up survey. Nothing else changes for young adults at the cutoff of `age_days`.



## Variables

| Column | Meaning |
|---|---|
| `income_k` | household income, $1000s |
| `student` | enrolled in school (1 = yes) |
| `chronic` | chronic-condition score |
| `bmi` | body-mass index |
| `insured_before` | insured in the year before (1 = yes) |
| `smoker` | current smoker (1 = yes) |
| `distance_km` | km to the nearest clinic |
| `sbp` | systolic blood pressure, mmHg |
| `household_size` | household members |
| `n_meds` | regular medications |
| `age_days` | age relative to the 19th birthday, days |
| `uninsured` | no health insurance (1 = yes) |
| `satisfaction` | satisfaction with care at follow-up, 0–10 |
| `ed_visits` | emergency visits per 100 person-years |

## Question

What is the average effect of being uninsured on emergency visits per 100 person-years for all young adults exactly at the threshold value 0.0 of the age relative to the 19th birthday (every such young adult, whatever its treatment would have been)?

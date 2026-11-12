# idb_0001: cardiac_rehab

A pragmatic randomized trial of a home exercise program after a heart attack. 6,000 participants, 16 released variables.
Code: `idbench/worlds/cardiac_rehab.py`. Dataset seed 3026001 (2 draws needed).

## 1. Estimand that works

**Per-protocol effect** (`PER_PROTOCOL`), drawn at random from estimands.csv (seed 20261110).

E[Y(z=1, exercise in all three blocks)] − E[Y(z=0, never exercise)], where Y is the 6-minute walk distance at month 12.

| Quantity | Value |
|---|---|
| Truth (1M SCM draws) | **100.717 m** |
| Truth in the released sample | 100.725 m |
| ITT, for reference | 77.555 m |

## 2. Strategies that work

| Strategy | Estimator | Estimate (SE) |
|---|---|---|
| **S48** Randomization + sequential exchangeability for adherence (main) | IPW for adherence: within each arm, fit P(adhere in block k \| baseline, earlier symptom scores) on those still adherent, and weight full adherers by the inverse | 105.30 (2.87) |

**Why S48 holds.** The arm is randomized. Adherence in each block depends only on recorded variables:

- PHQ-9, age, and baseline walk;
- earlier adherence;
- the symptom score recorded at the review visit.

Every adherence history has both adherers and non-adherers.

## 3. Strategies that fail

| Strategy | Listed for PER_PROTOCOL? | Why it fails | Estimate (SE) |
|---|---|---|---|
| S26 IV for per-protocol effect | yes (added) | **S26.3 exclusion.** Assignment also brings nurse calls, so Y gains +30 from Z directly | 120.63 (3.28) |
| S1 compare by arm (ITT) | no | Wrong estimand: the ITT is diluted by stopping and crossover | 82.79 (2.48) |
| S7 regression adjusting for symptoms and weight change | no | **S7.3 post-treatment adjustment.** Symptoms are affected by earlier exercise and by the hidden U, which also drives Y (treatment–confounder feedback) | 64.25 (1.13) |
| Naive per-protocol (adherers only, unweighted) | — | Adherence is selected on symptoms, mood and age, which predict Y | 130.64 (2.66) |
| As-treated (always vs never exercised, baseline-adjusted) | — | Ignores arm and the time-varying selection on symptoms | 112.07 (1.45) |

A decoy has to miss the truth by more than max(3 SE, 8 m). All decoys passed.

## 4. Injected violations

| Violation | How it was injected in the SCM | Where it shows |
|---|---|---|
| S26.3 exclusion | `+30·Z` in the Y equation ("nurse calls in the exercise arm") | Description: the exercise arm got weekly nurse calls covering medications and diet |
| S1 wrong estimand | Adherence logits create non-adherence in the exercise arm and crossover in usual care (intercept −2.4, then −3.0 plus persistence) | Data (the exercised_* columns disagree with the arm) and description (people stopped; some in usual care started on their own) |
| S7.3 / treatment–confounder feedback | L1 = … − 1.0·A1 − 1.3·U …; L2 = … − 0.9·A2 − 1.0·U …; Y has +30·U and −8(L2−4). U (cardiac reserve) is not released | Description: exercise eases symptoms; cardiac reserve varies and wasn't measured |
| Selection into adherence (breaks the naive and as-treated decoys) | Adherence in blocks 2–3 depends on the symptom score (−1.0 per point in the exercise arm, −0.6 in usual care) and on PHQ-9 | Description: coordinators' notes say stop/continue decisions followed the symptoms, mood, age and fitness recorded at the visit |
| Post-treatment trap | W (weight change) = −0.9·ΣA − 1.2·U + … | Description: weight is recorded at month 12 |

**What keeps S48 valid:** U affects L and Y but never A directly, so adherence is ignorable given the recorded history.

## 5. Underlying SCM

U is latent (not released). Z is the randomized arm. A1–A3 are the adherence blocks; L1 and L2 are the symptom scores.

```
age      ~ clip(N(62, 9²), 35, 85)
female   ~ Bernoulli(0.3)
bmi      ~ clip(N(29, 4.5²), 18, 48)
diabetes ~ Bernoulli(σ(−1.3 + 0.12(bmi−29) + 0.03(age−62)))
ef       ~ clip(N(50, 8²), 20, 70)                         # ejection fraction
smoker   ~ Bernoulli(0.22)
phq9     ~ clip(round(N(6, 4²)), 0, 27)
U        ~ N(0, 1)                                         # cardiac reserve, NOT RECORDED
walk0    = clip(430 − 3(age−62) − 35·female − 3(bmi−29) − 25·diabetes + 2.2(ef−50) − 20·smoker + 12·U + N(0, 40²), 80, 750)
Z        ~ Bernoulli(0.5)                                  # randomized arm
A1       ~ Bernoulli(σ( Z=1: 1.2 − 0.10(phq9−6) − 0.03(age−62) + 0.005(walk0−430)
                        Z=0: −2.4 + 0.004(walk0−430) ))
L1       = clip(4.5 − 1.0·A1 − 1.3·U − 0.05(ef−50) + 0.08(phq9−6) + N(0, 1.2²), 0, 10)
A2       ~ Bernoulli(σ( Z=1: 0.5 + 1.8·A1 − 1.0(L1−4) − 0.08(phq9−6)
                        Z=0: −3.0 + 1.8·A1 − 0.6(L1−4) ))
L2       = clip(1.5 + 0.55·L1 − 0.9·A2 − 1.0·U + N(0, 1.2²), 0, 10)
A3       ~ Bernoulli(σ( Z=1: 0.5 + 1.8·A2 − 1.0(L2−4) − 0.08(phq9−6)
                        Z=0: −3.0 + 1.8·A2 − 0.6(L2−4) ))
Y        = clip(walk0 + 10 + 20(A1+A2+A3) + 30·Z − 8(L2−4) + 30·U + N(0, 25²), 50, 900)
W        = −0.9(A1+A2+A3) − 1.2·U + 0.03(bmi−29) + N(0, 1.5²)     # weight change, post-treatment
```

Released columns, in order: participant_id, age, female, bmi, diabetes, ejection_fraction, current_smoker, phq9_depression, baseline_walk_m, assigned_exercise, exercised_months_1_3, symptom_score_m3, exercised_months_4_6, symptom_score_m6, exercised_months_7_9, walk_m_month12, weight_change_kg_m12.

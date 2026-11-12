# idb_0003: cgm_coverage

The North region starts covering continuous glucose monitors (CGMs) in 2024.

- 6,000 patients followed over 2022–2024; 20 released variables.
- Code: `idbench/worlds/cgm_coverage.py`.
- Dataset seed 2026003; the first draw verified.

**Constraint for this entry:** fuzzy DiD (S37) is the only strategy that works.

## 1. Estimand that works

**LATE among switchers.** The user chose the estimand (LATE); the variable count was drawn at random with seed 20261112.

The target is E[Y2024(1) − Y2024(0) | switcher]. A switcher is a North patient with T2024 = 1 who would have had T2024 = 0 without the coverage (de Chaisemartin & D'Haultfœuille 2018).

| Quantity | Value |
|---|---|
| Truth (from 1M SCM draws) | **−0.787 HbA1c points** |
| Truth in the released sample | −0.790 |
| Switchers as a share of the North | 42.4% |
| ATT for 2024 users (reference) | −0.670 |
| ATE (reference) | −0.664 |

## 2. Strategies that work

| Strategy | Estimator | Estimate (SE) |
|---|---|---|
| **S37** Fuzzy DiD (added for LATE, local) | Wald-DiD from 2023 to 2024: [ΔHbA1c North − ΔHbA1c South] / [ΔCGM North − ΔCGM South] | −0.716 (0.036) |

**Why S37 holds.** Each assumption checks out:

| Assumption | Data |
|---|---|
| S37.1: uptake jumps in the North | +0.436 |
| S37.6: South uptake is stable | change 0.000 |
| S37.2: region-level pre-trends are parallel | t = −2.47 |
| S37.3: no North patients stop because of the coverage | 0% stoppers |

The patient-level effect τ is also the same in every year.

## 3. Strategies that fail

| Strategy | Listed for LATE? | Why it fails | Estimate (SE) |
|---|---|---|---|
| S16 IV, region as instrument (2024 only) | yes (main) | **S16.2, instrument not as good as random.** The regions differ before the policy: the 2023 HbA1c gap is 0.375 (t = 28.8) | +0.154 (0.048) |
| S16 IV, year as instrument (North, 2023 vs 2024) | yes (main) | **S16.3, exclusion fails.** A 2024 drug rollout lowers HbA1c everywhere: South changes by −0.264 (t = −17.4) with no policy | −1.321 (0.027) |
| S34 sharp DiD of HbA1c | no | Wrong estimand: it measures the policy's effect on everyone, diluted by the 43% who switched | −0.312 (0.018) |
| S34 patient-level DiD (North: new 2024 users vs never users) | no | **S34.2, parallel trends fail.** Engaged patients (U) gained more from the 2024 rollout, and switchers are more engaged | −0.932 (0.026) |
| S7 users vs non-users in the North, adjusted for baseline | no | **S7.2, unmeasured confounding.** Hidden engagement U drives both CGM use and HbA1c. It also targets users rather than switchers | −0.971 (0.025) |
| S7, the same plus 2023 HbA1c | no | Same reasons | −0.892 (0.027) |
| S8 and the rest of the catalog | — | Not linked to LATE, or the data is missing (no running variable, no second instrument, no long panel, …) | — |

A decoy must miss the truth by more than max(3 SE, 0.08). All decoys passed.

## 4. Injected violations

| Violation | How it was injected in the SCM | Where it shows |
|---|---|---|
| S16.2: regions differ | `+0.35·north` in the HbA1c level; North is poorer and more rural (`lowinc` and `rural` depend on north), and `+0.3·lowinc` | Data: pre-policy gap. Description: "North… more rural and lower-income" |
| S16.3: year affects Y directly | `TREND = {0, −0.05, −0.30}`, the same in both regions | Data: South drops in 2024. Description: "a new class of diabetes medicines came into wide use in both regions" |
| S34 wrong estimand | Coverage moves uptake only for some North patients (shift (2.0 + 1.2·lowinc)·policy) | Description: coverage made CGMs cheaper but didn't require use |
| S34.2: patient-level trends not parallel | `DRIFT = {0, −0.03, −0.35}·U`; high-U patients gain more in 2024, and U raises CGM uptake (+0.6·U) | SCM only. **Weak:** neither data nor description hints at it |
| S7.2: unmeasured confounding | U (self-management) enters uptake (+0.6·U) and HbA1c (−0.12·U, plus drift); U not released | Description only weakly ("patients decided with their doctors") |
| Post-treatment traps | endo, hypo and visits all depend on T2024 | Columns dated 2024 |

**What keeps S37 valid:**
- U has the same distribution in both regions, so the drift cancels at the region level.
- Use is persistent: one uniform `u_cgm` per patient, and coverage only lowers the threshold, so nobody stops.
- The South has no policy.
- τ does not vary with the year.

**Suggested fix for the weak spots:** add to the description, "Patients who manage their diabetes actively — not recorded in the registry — were both quicker to try CGMs and quicker to adopt the new medicines."

## 5. Underlying SCM

U and u_cgm are latent (not released). `policy` is internal (= north).

```
north    ~ Bernoulli(0.5)
age      ~ clip(N(60, 10²), 25, 90)
female   ~ Bernoulli(0.45)
bmi      ~ clip(N(32, 6²), 18, 60)
yrs      ~ clip(round(N(9, 6²)), 0, 40)
insulin  ~ Bernoulli(σ(−1.5 + 0.08(yrs−9)))
smoker   ~ Bernoulli(0.15)
rural    ~ Bernoulli(σ(−0.6 + 0.5·north))
lowinc   ~ Bernoulli(σ(−1.0 + 0.6·north + 0.4·rural))
egfr     = clip(80 − 0.6(age−60) + N(0, 15²), 10, 130)
meds     = clip(round(1.5 + 0.06·yrs + 0.8·insulin + N(0, 0.7²)), 0, 5)
U        ~ N(0, 1)                                          # self-management engagement, NOT RECORDED
u_cgm    ~ Uniform(0, 1)                                    # persistent taste for CGM, NOT RECORDED
policy   = north                                            # coverage in force in 2024

uptake   = −1.6 + 0.9·insulin + 0.6·U − 1.8·lowinc + 0.03(yrs−9)
T2022    = T2023 = 1{u_cgm < σ(uptake)}
T2024    = 1{u_cgm < σ(uptake + (2.0 + 1.2·lowinc)·policy)}

level    = 7.6 + 0.35·north + 0.3·lowinc + 0.02(yrs−9) + 0.4·insulin + 0.01(bmi−32) − 0.12·U
τ        = −0.3 − 0.6·lowinc − 0.3(level − 7.6) − 0.15·insulin           # same every year
Y_t      = clip(level + TREND_t + DRIFT_t·U + τ·T_t + N(0, 0.35²), 4.5, 14),   t = 2022, 2023, 2024
           TREND = {0, −0.05, −0.30}   DRIFT = {0, −0.03, −0.35}

endo     ~ Bernoulli(σ(−1.0 + 0.8·T2024 + 0.5·insulin))      # post-treatment
hypo     ~ Poisson(exp(−2.5 + 0.6·insulin − 0.3·T2024))      # post-treatment
visits   ~ Poisson(exp(1.2 + 0.1·meds + 0.2·T2024))          # post-treatment
```

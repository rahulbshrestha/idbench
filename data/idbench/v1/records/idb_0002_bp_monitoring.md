# idb_0002: bp_monitoring

A health system's remote blood-pressure monitoring program. 6,000 patients, 20 released variables. Code: `idbench/worlds/bp_monitoring.py`. Dataset seed 2026002 (first draw verified).

**Constraint for this entry:** every violation must show in the data alone. The description stays neutral and hints at nothing.

## 1. Estimand that works

The estimand is the **ATE**. It was chosen as a popular estimand at the user's request; the variable count was drawn at random (seed 20261111).

E[Y(1) − Y(0)] over all registry patients, where Y is the 6-month change in clinic systolic BP (mmHg) and T is enrollment.

| Quantity | Value |
|---|---|
| Truth (from 1M SCM draws) | **−8.009 mmHg** |
| Truth in the released sample | −8.032 |
| ATT (reference) | −11.138 |

## 2. Strategies that work

| Strategy | Estimator | Estimate (SE) |
|---|---|---|
| **S7** Backdoor adjustment (main) | AIPW: one outcome regression per arm (all covariates, clinic dummies, SBP²) plus a logistic propensity | −7.53 (0.32) |
| S7 with a linear additive regression | Coefficient on enrollment | −8.54 (0.30). Informational only: it happens to land near the truth (see weak spots) |

**Why S7 holds:**
- Enrollment depends only on recorded factors, and all of them are released: baseline SBP, smartphone, missed visits, diabetes, CKD, age, clinic, and the mailer.
- Overlap holds: 99.5% of estimated propensities fall in (0.02, 0.98).

## 3. Strategies that fail

Every failure below is visible in the data.

| Strategy | Assumption | Why it fails | Data check |
|---|---|---|---|
| S1 randomized comparison (by mailer) | S1.4 full compliance | The mailer is not enrollment. ITT = −0.54 (0.39) | 48.5% of patients have enrollment ≠ mailer |
| S18 IV | S18.1 relevance | The mailer barely moves enrollment | First-stage F = 5.02 |
| S19 IV with extreme probabilities | S19.1, S19.2 | Weak first stage; P(enroll) stays near 0.4 at both mailer values | P(T=1\|Z) = 0.415 / 0.444 |
| S14 mediation (home readings) | S14.2 positivity for the mediator | Readings > 0 occur only among enrolled patients | 0% of non-enrolled have readings |
| S63 worst-case bounds | S63.1 known outcome limits | The outcome is a change in mmHg with no stated limits | Range −86.4 to 33.3 |
| S12, S13, S15, S32, S39, S64 | data missing | No second population, surrogate experiment, proxies, running variable, or panel. S64 needs a binary outcome | — |
| Naive difference in means | — | Confounded by baseline SBP and the other enrollment factors | −15.36 (0.35) |

## 4. Injected violations

| Violation | How it was injected in the SCM | Where it shows |
|---|---|---|
| S1.4 non-compliance | Z enters the enrollment logit with only +0.12. Enrollment is driven by other factors | Data |
| S18.1 / S19.1 weak instrument | Same +0.12 coefficient, giving F ≈ 5 | Data |
| S19.2 no extreme probabilities | Enrollment probability ≈ 0.4 regardless of Z | Data |
| S14.2 mediator positivity | `readings = T · Poisson(...)`, so readings are exactly 0 when T = 0 | Data |
| S63.1 unbounded outcome | Y is a continuous change score with no natural limits | Data |
| S7.4 trap (functional form) | Effect heterogeneity τ = −7 − 0.5(sbp0−152) − 2·dm, plus a quadratic −0.02(sbp0−152)² in Y | Data: the T × SBP interaction has t = −41.7 |
| Confounding (breaks the naive difference) | sbp0 raises enrollment (+0.09 per mmHg) and lowers Y | Data and description (physicians enrolled based on BP) |

### Weak spots

- The S7.4 trap ended up weak. Linear OLS gives −8.54, close enough to pass, so it is recorded as informational rather than as a decoy.
- The default analysis (adjust for everything) is correct. That makes the entry easy: both baselines passed all four checks with gpt-4.1-mini.

## 5. Underlying SCM

```
age      ~ clip(N(63, 11²), 30, 90)
female   ~ Bernoulli(0.48)
bmi      ~ clip(N(30, 5.5²), 17, 55)
dm       ~ Bernoulli(σ(−1.4 + 0.09(bmi−30) + 0.03(age−63)))
ckd      ~ Bernoulli(σ(−2.2 + 0.05(age−63) + 0.8·dm))
yrs      ~ clip(round(N(8, 5²)), 0, 40)
smoker   ~ Bernoulli(0.18)
sbp0     = clip(152 + 0.25(age−63) + 4·ckd + 3·dm + N(0, 12²), 120, 220)
dbp0     = clip(0.45·sbp0 + 18 − 0.1(age−63) + N(0, 7²), 50, 130)
meds     = clip(round(1 + 0.04(sbp0−150) + 0.5·ckd + 0.04·yrs + N(0, 0.8²)), 0, 4)
missed   ~ Poisson(exp(0.2 + 0.3·smoker − 0.01(age−63)))
phone    ~ Bernoulli(σ(2.5 − 0.06(age−63)))
dist     = clip(exp(N(2.2, 0.7²)), 0.5, 80)
clinic   ~ Uniform{1..6}
medicaid ~ Bernoulli(0.22)
Z        ~ Bernoulli(0.5)                                  # randomized mailer
T        ~ Bernoulli(σ(−1.9 + 0.09(sbp0−152) + 1.6·phone − 0.25·missed + 0.5·dm + 0.4·ckd
                       − 0.02(age−63) + clinic_k + 0.12·Z)),   clinic_k = −0.6, −0.3, 0, 0.2, 0.4, 0.6
readings = T · Poisson(exp(1.2 + 0.3·phone − 0.01(age−63)))        # post-treatment
medchg   ~ Poisson(exp(−0.4 + 0.6·T + 0.01(sbp0−152)))             # post-treatment
τ        = −7 − 0.5(sbp0−152) − 2·dm
Y        = −2 − 0.35(sbp0−152) − 0.02(sbp0−152)² + 0.05(age−63) + 1.5·ckd + τ·T + N(0, 9²)
```

No latent variables: every cause of T is released. `dist`, `medicaid`, `bmi`, `yrs` and `dbp0` do not affect T directly (they are noise covariates).

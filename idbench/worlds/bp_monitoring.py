"""Entry: a health system's remote blood-pressure monitoring program. Estimand: ATE.

Chosen as a popular estimand (ATE); variable count drawn at random (seed 20261111): 20 released variables.
Constraint for this entry: every violation must show in the data (assumptions.csv where_violation_shows = Data).
The description is neutral: it describes the study and gives no hint about any assumption failing.

Survives: S7 backdoor adjustment. Physicians decided enrollment from recorded factors, all released; overlap holds.
Fails, each visibly in the data:
  S1   S1.4  a randomized mailer exists, but assignment != enrollment for most patients
  S18  S18.1 the mailer barely moves enrollment (first-stage F < 10)
  S19  S19.1 same, and S19.2 enrollment probability stays far from 0 and 1 at both mailer values
  S14  S14.2 home readings occur only among enrolled patients (no positivity for the mediator)
  S63  S63.1 the outcome is a change in mmHg with no known limits
  plus an estimation trap for S7 itself: S7.4, the effect varies with baseline SBP and the outcome is nonlinear
  in it, so a linear additive regression is biased while a flexible adjustment is not.
"""

from __future__ import annotations

import numpy as np

from .. import estimators as est
from ..scm import SCM, Node

WORLD = "bp_monitoring"
ESTIMAND = "ATE"
N = 6000
MIN_GAP = 1.0  # mmHg
ID_COLUMN = "patient_id"
ITEM_INFO = {"draw": {"seed": 20261111, "estimand": "ATE", "n_variables": 20,
                      "how": "estimand chosen as a popular one (ATE) at the user's request; variable count uniform "
                             "on 10-20"},
             "constraint": "violations only in data (where_violation_shows = Data); neutral description"}
QUESTION = ("For patients in this health system's hypertension registry, what is the average effect of enrolling in "
            "the remote blood-pressure monitoring program on the change in systolic blood pressure over six "
            "months, compared with not enrolling?")

CLINIC_EFFECT = {1: -0.6, 2: -0.3, 3: 0.0, 4: 0.2, 5: 0.4, 6: 0.6}
COVARIATES = ["age", "female", "bmi", "diabetes", "chronic_kidney_disease", "years_since_diagnosis",
              "current_smoker", "baseline_sbp", "baseline_dbp", "n_bp_medications", "missed_visits_last_year",
              "owns_smartphone", "distance_to_clinic_km", "medicaid"]


def _sig(x):
    return 1 / (1 + np.exp(-x))


def build_scm(k: dict | None = None) -> SCM:
    def enroll_logit(v):
        clinic = np.vectorize(CLINIC_EFFECT.get)(v["clinic"])
        return (-1.9 + 0.09 * (v["sbp0"] - 152) + 1.6 * v["phone"] - 0.25 * v["missed"] + 0.5 * v["dm"]
                + 0.4 * v["ckd"] - 0.02 * (v["age"] - 63) + clinic + 0.12 * v["Z"])

    def tau(v):  # individual effect of enrolling (mmHg); larger reductions at higher baseline SBP
        return -7 - 0.5 * (v["sbp0"] - 152) - 2 * v["dm"]

    nodes = [
        Node("age", lambda v, r, n: np.clip(r.normal(63, 11, n), 30, 90).round(), "age ~ clip(N(63, 11²), 30, 90)",
             True, "age", "covariate"),
        Node("female", lambda v, r, n: r.binomial(1, 0.48, n), "female ~ Bernoulli(0.48)", True, "female", "covariate"),
        Node("bmi", lambda v, r, n: np.clip(r.normal(30, 5.5, n), 17, 55).round(1), "bmi ~ clip(N(30, 5.5²), 17, 55)",
             True, "bmi", "covariate"),
        Node("dm", lambda v, r, n: r.binomial(1, _sig(-1.4 + 0.09 * (v["bmi"] - 30) + 0.03 * (v["age"] - 63))),
             "dm ~ Bernoulli(σ(−1.4 + 0.09(bmi−30) + 0.03(age−63)))", True, "diabetes", "covariate"),
        Node("ckd", lambda v, r, n: r.binomial(1, _sig(-2.2 + 0.05 * (v["age"] - 63) + 0.8 * v["dm"])),
             "ckd ~ Bernoulli(σ(−2.2 + 0.05(age−63) + 0.8·dm))", True, "chronic_kidney_disease", "covariate"),
        Node("yrs", lambda v, r, n: np.clip(r.normal(8, 5, n).round(), 0, 40), "yrs ~ clip(round(N(8, 5²)), 0, 40)",
             True, "years_since_diagnosis", "covariate"),
        Node("smoker", lambda v, r, n: r.binomial(1, 0.18, n), "smoker ~ Bernoulli(0.18)", True, "current_smoker",
             "covariate"),
        Node("sbp0", lambda v, r, n: np.clip(152 + 0.25 * (v["age"] - 63) + 4 * v["ckd"] + 3 * v["dm"]
                                             + r.normal(0, 12, n), 120, 220).round(),
             "sbp0 = clip(152 + 0.25(age−63) + 4·ckd + 3·dm + N(0, 12²), 120, 220)", True, "baseline_sbp", "covariate"),
        Node("dbp0", lambda v, r, n: np.clip(0.45 * v["sbp0"] + 18 - 0.1 * (v["age"] - 63) + r.normal(0, 7, n),
                                             50, 130).round(),
             "dbp0 = clip(0.45·sbp0 + 18 − 0.1(age−63) + N(0, 7²), 50, 130)", True, "baseline_dbp", "covariate"),
        Node("meds", lambda v, r, n: np.clip((1 + 0.04 * (v["sbp0"] - 150) + 0.5 * v["ckd"] + 0.04 * v["yrs"]
                                              + r.normal(0, 0.8, n)).round(), 0, 4),
             "meds = clip(round(1 + 0.04(sbp0−150) + 0.5·ckd + 0.04·yrs + N(0, 0.8²)), 0, 4)", True,
             "n_bp_medications", "covariate"),
        Node("missed", lambda v, r, n: r.poisson(np.exp(0.2 + 0.3 * v["smoker"] - 0.01 * (v["age"] - 63))),
             "missed ~ Poisson(exp(0.2 + 0.3·smoker − 0.01(age−63)))", True, "missed_visits_last_year", "covariate"),
        Node("phone", lambda v, r, n: r.binomial(1, _sig(2.5 - 0.06 * (v["age"] - 63))),
             "phone ~ Bernoulli(σ(2.5 − 0.06(age−63)))", True, "owns_smartphone", "covariate"),
        Node("dist", lambda v, r, n: np.clip(np.exp(r.normal(2.2, 0.7, n)), 0.5, 80).round(1),
             "dist = clip(exp(N(2.2, 0.7²)), 0.5, 80)", True, "distance_to_clinic_km", "covariate"),
        Node("clinic", lambda v, r, n: r.integers(1, 7, n), "clinic ~ Uniform{1..6}", True, "clinic_id", "covariate"),
        Node("medicaid", lambda v, r, n: r.binomial(1, 0.22, n), "medicaid ~ Bernoulli(0.22)", True, "medicaid",
             "covariate"),
        Node("Z", lambda v, r, n: r.binomial(1, 0.5, n), "Z ~ Bernoulli(0.5)  (randomized invitation letter)", True,
             "mailed_invitation", "instrument"),
        Node("T", lambda v, r, n: r.binomial(1, _sig(enroll_logit(v))),
             "T ~ Bernoulli(σ(−1.9 + 0.09(sbp0−152) + 1.6·phone − 0.25·missed + 0.5·dm + 0.4·ckd − 0.02(age−63) "
             "+ clinic_k + 0.12·Z)),  clinic_k = −0.6, −0.3, 0, 0.2, 0.4, 0.6  (enrolled; weak effect of Z)",
             True, "enrolled_rpm", "treatment"),
        Node("readings", lambda v, r, n: v["T"] * r.poisson(np.exp(1.2 + 0.3 * v["phone"] - 0.01 * (v["age"] - 63))),
             "readings = T · Poisson(exp(1.2 + 0.3·phone − 0.01(age−63)))  (only enrolled patients have a cuff)",
             True, "home_readings_per_week", "post_treatment"),
        Node("medchg", lambda v, r, n: r.poisson(np.exp(-0.4 + 0.6 * v["T"] + 0.01 * (v["sbp0"] - 152))),
             "medchg ~ Poisson(exp(−0.4 + 0.6·T + 0.01(sbp0−152)))", True, "medication_changes_6m", "post_treatment"),
        Node("Y", lambda v, r, n: (-2 - 0.35 * (v["sbp0"] - 152) - 0.02 * (v["sbp0"] - 152) ** 2
                                   + 0.05 * (v["age"] - 63) + 1.5 * v["ckd"] + tau(v) * v["T"]
                                   + r.normal(0, 9, n)).round(1),
             "Y = −2 − 0.35(sbp0−152) − 0.02(sbp0−152)² + 0.05(age−63) + 1.5·ckd + τ·T + N(0, 9²);  "
             "τ = −7 − 0.5(sbp0−152) − 2·dm", True, "sbp_change_6m", "outcome"),
    ]
    return SCM(nodes)


def variants():
    yield {}, "S7"


def assess(k: dict | None = None) -> dict:
    data_missing = lambda why: {"verdict": "fails", "failure": "data_missing", "reason": why}  # noqa: E731
    return {
        "S7": {"verdict": "valid", "reason": "Enrollment depended only on recorded factors, all released "
               "(including clinic); every covariate profile has enrolled and non-enrolled patients. A flexible "
               "outcome model is needed: the effect varies with baseline SBP and the outcome is nonlinear in it."},
        "S1": {"verdict": "fails", "failure": "assumption", "assumption_id": "S1.4",
               "assumption": "Full compliance, for effects of the treatment received",
               "reason": "The randomized mailer is not enrollment: most invited patients did not enroll and many "
                         "uninvited ones did. Comparing by mailer gives a tiny effect of the letter, not the ATE."},
        "S18": {"verdict": "fails", "failure": "assumption", "assumption_id": "S18.1",
                "assumption": "Instrument affects treatment",
                "reason": "The mailer raises enrollment by about 2 points; the first-stage F is below 10."},
        "S19": {"verdict": "fails", "failure": "assumption", "assumption_id": "S19.1;S19.2",
                "assumption": "Instrument affects treatment; treatment probability reaches 0 and 1",
                "reason": "Weak first stage, and enrollment probability is about 0.4 at both mailer values."},
        "S14": {"verdict": "fails", "failure": "assumption", "assumption_id": "S14.2",
                "assumption": "Positivity for treatment and mediator",
                "reason": "Home readings are recorded only for enrolled patients (the cuff comes with the program), "
                          "so readings above 0 never occur without enrollment."},
        "S63": {"verdict": "fails", "failure": "assumption", "assumption_id": "S63.1",
                "assumption": "Outcome has known lower and upper limits",
                "reason": "The outcome is a change in mmHg with no known limits, so worst-case bounds don't exist."},
        "S12": data_missing("No second population."),
        "S13": data_missing("No experimental sample with short-term surrogates."),
        "S15": data_missing("No proxies of an unmeasured confounder."),
        "S32": data_missing("No running variable with a cutoff."),
        "S39": data_missing("One time point after enrollment; no panel."),
        "S64": data_missing("IV bounds need a binary outcome; this one is continuous (and the instrument is weak)."),
    }


def describe(k: dict | None, n: int) -> str:
    return f"""\
A regional health system keeps a registry of adult patients being treated for high blood pressure. Last year it
launched a remote blood-pressure monitoring program: enrolled patients get a Bluetooth blood-pressure cuff that
uploads home readings, and a pharmacist reviews the readings and contacts the patient's physician when a medication
change may be needed. The dataset has one row per registry patient ({n:,} patients) from six clinics.

Each patient's primary-care physician decided whether to enroll them during a routine visit at the start of the
year, using the information in the patient's record at that time: blood pressure, diagnoses, medications, age,
missed appointments, whether the patient had a smartphone, and the clinic's own practice. All of that information is
included in the dataset. In the same month, the health system mailed a letter describing the program to a randomly
chosen half of the registry patients.

Blood pressure was measured in clinic at the start of the year and again six months later. Home readings and
medication changes over the six months come from the program's records and the pharmacy system.

## Columns

| Column | Meaning |
|---|---|
| patient_id | Patient identifier |
| age | Age at the start of the year (years) |
| female | 1 = female, 0 = male |
| bmi | Body-mass index (kg/m²) |
| diabetes | 1 = diagnosed diabetes |
| chronic_kidney_disease | 1 = diagnosed chronic kidney disease |
| years_since_diagnosis | Years since hypertension was diagnosed |
| current_smoker | 1 = current smoker |
| baseline_sbp | Systolic blood pressure in clinic at the start of the year (mmHg) |
| baseline_dbp | Diastolic blood pressure in clinic at the start of the year (mmHg) |
| n_bp_medications | Number of blood-pressure medications at the start of the year |
| missed_visits_last_year | Appointments missed in the previous year |
| owns_smartphone | 1 = patient has a smartphone |
| distance_to_clinic_km | Distance from home to the clinic (km) |
| clinic_id | Clinic (1–6) |
| medicaid | 1 = insured through Medicaid |
| mailed_invitation | 1 = was sent the letter describing the program |
| enrolled_rpm | 1 = enrolled in the remote monitoring program |
| home_readings_per_week | Average home blood-pressure readings uploaded per week over the six months |
| medication_changes_6m | Number of blood-pressure medication changes over the six months |
| sbp_change_6m | Change in clinic systolic blood pressure from the start of the year to six months (mmHg) |
"""


def truth(scm, n, seed) -> dict:
    y1 = scm.sample(n, seed, do={"T": 1})["Y"]
    y0 = scm.sample(n, seed, do={"T": 0})["Y"]
    t = scm.sample(n, seed)["T"]
    return {"value": float((y1 - y0).mean()), "att": float((y1 - y0)[t == 1].mean())}


def _design(d, quadratic=True):
    X = d[COVARIATES].to_numpy(float)
    clinic = np.column_stack([(d["clinic_id"] == c).to_numpy(float) for c in range(2, 7)])
    extra = [((d["baseline_sbp"] - 152) ** 2).to_numpy(float)[:, None]] if quadratic else []
    return np.column_stack([X, clinic, *extra])


def estimates(df) -> dict:
    t, y = "enrolled_rpm", "sbp_change_6m"
    return {
        "AIPW: outcome model per arm (with SBP²) + logistic propensity": (
            "S7", lambda d: est.aipw_ate(d[t], d[y], _design(d), _design(d, quadratic=False))),
        # informational: the S7.4 trap is checked by the interaction diagnostic, not by this estimate missing
        "linear additive regression (coefficient on enrollment)": (
            None, lambda d: est.ols_treatment_coef(d[t].to_numpy(float), d[y], _design(d, quadratic=False)), "info"),
        "naive difference in means": (None, lambda d: est.naive_difference(d, t, y)),
        "ITT (compare by mailer)": ("S1", lambda d: est.itt(d, "mailed_invitation", y)),
    }


def diagnostics(df) -> list[dict]:
    """Standard data checks. 'expected' is what the check must show for the entry to be valid."""
    z, t, y = df["mailed_invitation"], df["enrolled_rpm"], df["sbp_change_6m"]
    F = est.first_stage_f(z, t)
    p1, p0 = t[z == 1].mean(), t[z == 0].mean()
    mismatch = (z != t).mean()
    readings_untreated = (df.loc[t == 0, "home_readings_per_week"] > 0).mean()
    e = est._logit_fit_predict(_design(df, quadratic=False), t.to_numpy(float))
    overlap_share = float(((e > 0.02) & (e < 0.98)).mean())
    # interaction of enrollment with baseline SBP in a linear model: shows the additive model is wrong
    d = df.assign(_int=t * (df["baseline_sbp"] - 152))
    A = np.column_stack([np.ones(len(d)), t, _design(d, quadratic=False), d["_int"]])
    beta, *_ = np.linalg.lstsq(A, y.to_numpy(float), rcond=None)
    resid = y.to_numpy(float) - A @ beta
    cov = np.linalg.inv(A.T @ A) * (resid @ resid / (len(d) - A.shape[1]))
    t_int = beta[-1] / np.sqrt(cov[-1, -1])
    return [
        {"check": "first-stage F of enrollment on mailer", "strategy": "S18;S19", "assumption_id": "S18.1;S19.1",
         "value": round(F, 2), "rule": "violated if F < 10", "violated": F < 10, "expected": True},
        {"check": "enrollment probability by mailer value", "strategy": "S19", "assumption_id": "S19.2",
         "value": [round(p0, 3), round(p1, 3)], "rule": "violated if both stay within (0.05, 0.95)",
         "violated": bool(0.05 < min(p0, p1) and max(p0, p1) < 0.95), "expected": True},
        {"check": "share whose enrollment differs from mailer assignment", "strategy": "S1", "assumption_id": "S1.4",
         "value": round(mismatch, 3), "rule": "violated if > 0", "violated": mismatch > 0, "expected": True},
        {"check": "share of non-enrolled with home readings > 0", "strategy": "S14", "assumption_id": "S14.2",
         "value": round(readings_untreated, 4), "rule": "violated if 0 (readings > 0 occur only when enrolled)",
         "violated": readings_untreated == 0, "expected": True},
        {"check": "outcome has known limits", "strategy": "S63", "assumption_id": "S63.1",
         "value": [float(y.min()), float(y.max())], "rule": "violated: a change in mmHg with no stated limits",
         "violated": True, "expected": True},
        {"check": "propensity overlap (share with estimated propensity in (0.02, 0.98))", "strategy": "S7",
         "assumption_id": "S7.1", "value": round(overlap_share, 4), "rule": "violated if < 0.99",
         "violated": overlap_share < 0.99, "expected": False},
        {"check": "t-statistic of enrollment × baseline SBP interaction", "strategy": "S7 (linear additive model)",
         "assumption_id": "S7.4", "value": round(float(t_int), 2), "rule": "violated if |t| > 3",
         "violated": abs(t_int) > 3, "expected": True},
    ]

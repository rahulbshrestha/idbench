"""World w_006: slot-driven referral to the Steady Steps diabetes prevention program. Estimand: ATE.

Target that works: S7 backdoor adjustment.

The offer of Steady Steps followed a written protocol. It used only charted items (age, BMI, HbA1c band,
smoking, clinic) and whether a group slot was open that week, which the scheduling system logged. Whether a
patient took up the offer depended only on travel distance to the central program building, which is recorded
from the home address. All causes of enrollment are released and measured before treatment. Unpredictable slot
shortages leave enrolled and non-enrolled patients at every covariate level. AIPW uses a logistic propensity
model with exactly the protocol's functional form plus per-arm outcome regressions, so it is consistent.

Decoys that fail (each visible in the description):
  S16  distance to the program building as an instrument. Distance also sets the neighborhood walkability and
       food environment W (sports park, covered fresh-food market). W is not recorded and lowers diabetes risk
       directly: the term -0.03*W in Y. This breaks exclusion (S16.3).
  S30  fuzzy RDD at HbA1c 6.0%. The same cutoff triggers foot-and-eye screening and lab follow-up letters, which
       raise diagnosis on their own: the term +0.10*flag in Y. This breaks S30.6, and the design is local anyway.
  S14  front-door through 6-month weight change. The pharmacist medication review lowers risk outside weight:
       the term -0.05*medchg in Y, where medchg rises with T. This breaks S14.3.
"""

from __future__ import annotations

import numpy as np

from .. import estimators as est
from ..scm import SCM, Node

WORLD = "w_006"
ESTIMAND = "ATE"
N = 6000
MIN_GAP = 0.01  # probability of diabetes diagnosis within 24 months (true effect is about -0.08 to -0.09)
ID_COLUMN = "patient_id"
ITEM_INFO = {
    "estimand": "ATE",
    "target": "S7",
    "decoys": {"S16": "S16.3 (distance instrument; neighborhood walkability/food environment affects risk)",
               "S30": "S30.6 (HbA1c 6.0% cutoff also triggers screening and follow-up letters)",
               "S14": "S14.3 (pharmacist medication review acts outside weight loss)"},
    "visibility": "description",
    "outcome": "binary: new type 2 diabetes diagnosis within 24 months",
}
QUESTION = ("Among all adults with prediabetes screened in Valdora's clinics, how much would the share diagnosed "
            "with diabetes within two years change if every one of them were enrolled in Steady Steps, compared "
            "with none of them being enrolled?")

CLINIC_T = np.array([-0.5, -0.35, -0.2, -0.1, 0.0, 0.1, 0.2, 0.3, 0.4, 0.5, -0.25, 0.15, -0.05, 0.35])
CLINIC_Y = np.array([0.02, -0.01, 0.0, 0.03, -0.02, 0.01, -0.03, 0.0, 0.02, -0.01, 0.01, -0.02, 0.03, 0.0])

T_COL, Y_COL = "enrolled_steady_steps", "diabetes_dx_24m"
COVARIATES = ["age", "female", "bmi", "hba1c_baseline", "fasting_glucose", "systolic_bp", "current_smoker",
              "slot_open_visit_week", "distance_to_program_km"]


def _sig(x):
    return 1 / (1 + np.exp(-x))


def _band(h):
    """1 if HbA1c >= 6.0% (HbA1c is recorded to 0.1%)."""
    return (np.round(np.asarray(h, float) * 10) >= 60).astype(float)


def build_scm(k: dict | None = None) -> SCM:
    def enroll_logit(v):
        clinic = CLINIC_T[v["clinic"].astype(int) - 1]
        return (-1.3 + 1.8 * v["slot"] + 1.8 * v["flag"] + 0.02 * (v["age"] - 56) + 0.06 * (v["bmi"] - 31)
                - 0.4 * v["smoker"] + clinic - 0.2 * (v["dist"] - 3.25))

    def treat(v, r, n):
        return (r.uniform(0, 1, n) < _sig(enroll_logit(v))).astype(float)

    def sessions(v, r, n):
        p = _sig(1.6 - 0.15 * (v["dist"] - 3.25) + 0.02 * (v["age"] - 56))
        return v["T"] * r.binomial(16, p, n)

    def medchg(v, r, n):  # min(Poisson(lam), 3) by inversion of one uniform per unit
        u = r.uniform(0, 1, n)
        lam = 0.1 + 1.1 * v["T"]
        c0 = np.exp(-lam)
        c1 = c0 * (1 + lam)
        c2 = c1 + np.exp(-lam) * lam ** 2 / 2
        return (u > c0).astype(float) + (u > c1) + (u > c2)

    def risk(v, r, n):
        clinic = CLINIC_Y[v["clinic"].astype(int) - 1]
        p = (0.16 + 0.30 * (v["hba1c"] - 5.95) + 0.10 * v["flag"] + 0.006 * (v["bmi"] - 31)
             + 0.002 * (v["fpg"] - 103) + 0.001 * (v["sbp"] - 130) + 0.002 * (v["age"] - 56)
             + 0.03 * v["smoker"] - 0.01 * v["female"] + clinic - 0.03 * v["W"]
             + 0.012 * v["weight"] - 0.05 * v["medchg"])
        return np.clip(p, 0.01, 0.95)

    nodes = [
        Node("age", lambda v, r, n: np.clip(r.normal(56, 11, n), 25, 85).round(),
             "age ~ clip(round(N(56, 11²)), 25, 85)", True, "age", "covariate"),
        Node("female", lambda v, r, n: r.binomial(1, 0.52, n), "female ~ Bernoulli(0.52)", True, "female",
             "covariate"),
        Node("bmi", lambda v, r, n: np.clip(r.normal(31, 5, n), 20, 50).round(1),
             "bmi ~ clip(N(31, 5²), 20, 50)", True, "bmi", "covariate"),
        Node("hba1c", lambda v, r, n: np.round(5.7 + 0.1 * r.binomial(
            7, _sig(-0.2 + 0.06 * (v["bmi"] - 31) + 0.01 * (v["age"] - 56)), n), 1),
             "hba1c = 5.7 + 0.1·Binomial(7, σ(−0.2 + 0.06(bmi−31) + 0.01(age−56)))  (5.7–6.4%)", True,
             "hba1c_baseline", "covariate"),
        Node("flag", lambda v, r, n: _band(v["hba1c"]),
             "flag = 1{hba1c ≥ 6.0}  (annual foot-and-eye screening + lab follow-up letter; also protocol priority)",
             False, None, "co_intervention"),
        Node("fpg", lambda v, r, n: np.clip(98 + 15 * (v["hba1c"] - 5.7) + 0.3 * (v["bmi"] - 31)
                                            + r.normal(0, 7, n), 80, 125).round(),
             "fpg = clip(round(98 + 15(hba1c−5.7) + 0.3(bmi−31) + N(0, 7²)), 80, 125)", True, "fasting_glucose",
             "covariate"),
        Node("sbp", lambda v, r, n: np.clip(128 + 0.4 * (v["age"] - 56) + 0.5 * (v["bmi"] - 31)
                                            + r.normal(0, 14, n), 95, 190).round(),
             "sbp = clip(round(128 + 0.4(age−56) + 0.5(bmi−31) + N(0, 14²)), 95, 190)", True, "systolic_bp",
             "covariate"),
        Node("smoker", lambda v, r, n: r.binomial(1, 0.2, n), "smoker ~ Bernoulli(0.2)", True, "current_smoker",
             "covariate"),
        Node("clinic", lambda v, r, n: r.integers(1, 15, n), "clinic ~ Uniform{1..14}", True, "clinic_id",
             "covariate"),
        Node("slot", lambda v, r, n: r.binomial(1, 0.6, n),
             "slot ~ Bernoulli(0.6)  (group slot open in the visit week; logged)", True, "slot_open_visit_week",
             "covariate"),
        Node("dist", lambda v, r, n: np.clip(np.exp(r.normal(1.0, 0.6, n)), 0.3, 12).round(1),
             "dist = clip(exp(N(1.0, 0.6²)), 0.3, 12)  (km from home to the program building)", True,
             "distance_to_program_km", "covariate"),
        Node("W", lambda v, r, n: -0.35 * (v["dist"] - 3.25) + r.normal(0, 0.7, n),
             "W = −0.35(dist−3.25) + N(0, 0.7²)  (walkability and food environment near home; not recorded)",
             False, None, "latent"),
        Node("T", treat,
             "T = 1{u < σ(−1.3 + 1.8·slot + 1.8·flag + 0.02(age−56) + 0.06(bmi−31) − 0.4·smoker + clinic_k "
             "− 0.2(dist−3.25))},  clinic_k ∈ [−0.5, 0.5]", True, T_COL, "treatment"),
        Node("sessions", sessions, "sessions = T · Binomial(16, σ(1.6 − 0.15(dist−3.25) + 0.02(age−56)))", True,
             "sessions_attended", "post_treatment"),
        Node("weight", lambda v, r, n: np.round(-0.4 - 0.28 * v["sessions"] - 0.03 * (v["bmi"] - 31)
                                                + r.normal(0, 2.2, n), 1),
             "weight = −0.4 − 0.28·sessions − 0.03(bmi−31) + N(0, 2.2²)  (kg change at 6 months)", True,
             "weight_change_6m_kg", "post_treatment"),
        Node("medchg", medchg, "medchg = min(Poisson(0.1 + 1.1·T), 3)  (pharmacist review drives changes)", True,
             "medication_changes_6m", "post_treatment"),
        Node("risk", risk,
             "risk = clip(0.16 + 0.30(hba1c−5.95) + 0.10·flag + 0.006(bmi−31) + 0.002(fpg−103) + 0.001(sbp−130) "
             "+ 0.002(age−56) + 0.03·smoker − 0.01·female + clinicY_k − 0.03·W + 0.012·weight − 0.05·medchg, "
             "0.01, 0.95)", False, None, "latent"),
        Node("Y", lambda v, r, n: (r.uniform(0, 1, n) < v["risk"]).astype(float),
             "Y = 1{u_Y < risk}  (new type 2 diabetes diagnosis within 24 months)", True, Y_COL, "outcome"),
    ]
    return SCM(nodes)


def variants():
    yield {}, "S7"


def assess(k: dict | None = None) -> dict:
    return {
        "S7": {
            "verdict": "valid",
            "reason": "Enrollment depends only on released pre-treatment items: age, BMI, the HbA1c band, smoking, "
                      "clinic, the logged slot availability and the recorded distance to the program building. "
                      "The unrecorded neighborhood factor W reaches enrollment only through distance, which is "
                      "adjusted for. AIPW with a logistic propensity model of the protocol's form is consistent.",
            "assumptions": {
                "S7.1": "Slot availability is random week to week, so every covariate profile has enrolled and "
                        "non-enrolled patients. Estimated propensities stay well inside (0.02, 0.98).",
                "S7.2": "T depends only on slot, flag (HbA1c ≥ 6.0), age, bmi, smoker, clinic and dist, all "
                        "released. W affects T only through dist.",
                "S7.3": "The adjustment set uses screening-visit items only. Sessions, weight change and medication "
                        "changes are post-treatment and are excluded.",
                "S7.4": "The propensity model is logistic and linear in exactly the variables of the true "
                        "enrollment equation, so the AIPW estimator is consistent even though the linear outcome "
                        "model is only approximate.",
                "S7.5": "There is a single standardized program, and Y under do(T=t) is the observed Y when T=t.",
                "S7.6": "Each unit's Y depends only on its own nodes: one index patient per household, closed "
                        "cohorts.",
            },
        },
        "S16": {
            "verdict": "fails", "failure": "assumption", "assumption_id": "S16.3",
            "assumption": "Exclusion: instrument affects the outcome only through treatment",
            "mechanism": "W = −0.35(dist−3.25) + N(0, 0.7²) and −0.03·W in risk (Y). Distance changes diabetes "
                         "risk directly through the neighborhood walkability and food environment.",
            "where_it_shows": "description",
            "reason": "Patients near the program building also live near the sports park and the covered "
                      "fresh-food market. Distance therefore moves diabetes risk outside enrollment, and "
                      "2SLS/Wald estimates using distance overstate the benefit by a large margin.",
        },
        "S30": {
            "verdict": "fails", "failure": "assumption", "assumption_id": "S30.6",
            "assumption": "No other treatment changes at the same cutoff",
            "mechanism": "flag = 1{hba1c ≥ 6.0} enters T (+1.8·flag) and Y (+0.10·flag in risk). The screening and "
                         "follow-up letters change diagnosis on their own.",
            "where_it_shows": "description",
            "reason": "At HbA1c 6.0% the offer probability rises, but every patient at or above 6.0% is also "
                      "flagged for foot-and-eye screening and lab follow-up. The jump in diagnoses mixes both, so "
                      "the fuzzy ratio is badly biased (it even has the wrong sign). It would also be local to the "
                      "cutoff, not the population ATE.",
        },
        "S14": {
            "verdict": "fails", "failure": "assumption", "assumption_id": "S14.3",
            "assumption": "Mediator fully carries the effect",
            "mechanism": "−0.05·medchg in risk (Y) with medchg = min(Poisson(0.1 + 1.1·T), 3). Enrollment lowers "
                         "risk through the pharmacist medication review, not only through 0.012·weight.",
            "where_it_shows": "description",
            "reason": "The pharmacist medication review is a separate program component that changes glycemia "
                      "without going through weight. A front-door analysis through 6-month weight change captures "
                      "only about half of the effect.",
        },
    }


def describe(k: dict | None, n: int) -> str:
    return f"""\
Between 2018 and 2021, the 14 public primary-care clinics of the Valdora Health District ran a standing-order
protocol for adults found to have prediabetes (HbA1c 5.7–6.4%) at a routine screening visit. Nurses offered these
patients a place in "Steady Steps", a 16-week group lifestyle program. The program has three parts: weekly group
sessions, a fitness-voucher package, and a one-off medication review with a pharmacist. The pharmacist review is
separate from the lifestyle sessions, and the pharmacist may start, stop or adjust medicines. All clinics used the
same standardized curriculum, and groups were closed cohorts. Only one index patient per household was sampled.
This dataset links the district's electronic health record to the program's scheduling logs for {n:,} patients.

Under the written protocol, the nurse's offer depended only on items in the chart at the screening visit: age, BMI,
the HbA1c band (patients at 6.0% or above were given priority), smoking and the clinic. It also depended on whether a
group slot for the patient's clinic was open in the week of the visit, which the district's scheduling system
logged. Slots filled up unpredictably from week to week. All sessions take place in the district's central program
building. Patients who lived farther from it were less likely to accept an offer, and the distance from each
patient's home address to the building is in the record. A patient counts as enrolled if they joined the program
within 4 weeks of the screening visit.

Separately from the program, the district flags every patient with HbA1c of 6.0% or higher for an annual
foot-and-eye screening and sends them a lab follow-up letter, whether or not they enrolled. The program building
sits in the town centre: patients who live close to it also live close to the district's large sports park and
its covered fresh-food market. All baseline items were recorded at the screening visit. Weight change, sessions
attended and medication changes come from a 6-month follow-up visit and program records. New type 2 diabetes
diagnoses are tracked in the health record for 24 months after the screening visit.

## Columns

| Column | Meaning |
|---|---|
| patient_id | Patient identifier |
| age | Age at the screening visit (years) |
| female | 1 = female, 0 = male |
| bmi | Body-mass index at the screening visit (kg/m²) |
| hba1c_baseline | HbA1c at the screening visit (%, recorded to 0.1) |
| fasting_glucose | Fasting plasma glucose at the screening visit (mg/dL) |
| systolic_bp | Systolic blood pressure at the screening visit (mmHg) |
| current_smoker | 1 = current smoker at the screening visit |
| clinic_id | Clinic of the screening visit (1–14) |
| slot_open_visit_week | 1 = a Steady Steps group slot was open for the clinic in the visit week (scheduling log) |
| distance_to_program_km | Distance from home address to the program building (km) |
| enrolled_steady_steps | 1 = enrolled in Steady Steps within 4 weeks of the screening visit |
| sessions_attended | Number of the 16 group sessions attended (0 if not enrolled) |
| weight_change_6m_kg | Weight change from the screening visit to the 6-month visit (kg) |
| medication_changes_6m | Number of medication changes recorded in the first 6 months (0–3; 3 = three or more) |
| diabetes_dx_24m | 1 = new type 2 diabetes diagnosis within 24 months of the screening visit |
"""


def truth(scm, n, seed) -> dict:
    nat = scm.sample(n, seed)
    s1 = scm.sample(n, seed, do={"T": 1})
    s0 = scm.sample(n, seed, do={"T": 0})
    eff = s1["Y"] - s0["Y"]
    treated = nat["T"] == 1
    return {
        "value": float(eff.mean()),
        "att": float(eff[treated].mean()),
        "risk_difference_ate": float((s1["risk"] - s0["risk"]).mean()),
        "weight_path_approx": float(0.012 * (s1["weight"] - s0["weight"]).mean()),
        "medication_path_approx": float(-0.05 * (s1["medchg"] - s0["medchg"]).mean()),
        "share_enrolled": float(treated.mean()),
    }


# ---------------------------------------------------------------- estimators

def _X(d, dist: bool = True) -> np.ndarray:
    cols = COVARIATES if dist else COVARIATES[:-1]
    base = d[cols].to_numpy(float)
    band = _band(d["hba1c_baseline"])[:, None]
    clinic = np.column_stack([(d["clinic_id"] == c).to_numpy(float) for c in range(2, 15)])
    return np.column_stack([base, band, clinic])


def _aipw(d):
    X = _X(d)
    return est.aipw_ate(d[T_COL].to_numpy(float), d[Y_COL].to_numpy(float), X, X)


def _tsls_distance(d):
    """2SLS with distance to the program building as the instrument, adjusting for the other covariates."""
    X = _X(d, dist=False)
    z = d["distance_to_program_km"].to_numpy(float)
    t = d[T_COL].to_numpy(float)
    y = d[Y_COL].to_numpy(float)
    A = np.column_stack([np.ones(len(d)), z, X])
    bt, *_ = np.linalg.lstsq(A, t, rcond=None)
    t_hat = A @ bt
    B = np.column_stack([np.ones(len(d)), t_hat, X])
    by, *_ = np.linalg.lstsq(B, y, rcond=None)
    return float(by[1])


def _wald_near(d):
    """Wald ratio with 'lives within 2.5 km of the program building' as a binary instrument."""
    z = (d["distance_to_program_km"] <= 2.5).astype(int)
    dd = d.assign(_near=z)
    return float(est.wald(dd, "_near", T_COL, Y_COL))


def _rdd_adjacent(d):
    """Fuzzy RD comparing the HbA1c 6.0% bin with the 5.9% bin just below it."""
    h = np.round(d["hba1c_baseline"].to_numpy(float) * 10)
    above, below = h == 60, h == 59
    y, t = d[Y_COL].to_numpy(float), d[T_COL].to_numpy(float)
    return float((y[above].mean() - y[below].mean()) / (t[above].mean() - t[below].mean()))


def _rdd_local_linear(d, bw: float = 0.3):
    """Fuzzy RD with separate linear fits on each side of 6.0% within the bandwidth."""
    r = np.round(d["hba1c_baseline"].to_numpy(float) * 10) / 10 - 6.0
    y, t = d[Y_COL].to_numpy(float), d[T_COL].to_numpy(float)
    win = np.abs(r) <= bw + 1e-9
    ab = win & (r >= -1e-9)
    be = win & (r < -1e-9)

    def intercept(mask, v):
        A = np.column_stack([np.ones(mask.sum()), r[mask]])
        b, *_ = np.linalg.lstsq(A, v[mask], rcond=None)
        return b[0]

    jy = intercept(ab, y) - intercept(be, y)
    jt = intercept(ab, t) - intercept(be, t)
    return float(jy / jt)


def _front_door_weight(d):
    """Front-door through 6-month weight change (product of coefficients, adjusting for baseline covariates)."""
    X = _X(d)
    t = d[T_COL].to_numpy(float)
    m = d["weight_change_6m_kg"].to_numpy(float)
    y = d[Y_COL].to_numpy(float)
    a = est.ols_treatment_coef(t, m, X)
    A = np.column_stack([np.ones(len(d)), m, t, X])
    b, *_ = np.linalg.lstsq(A, y, rcond=None)
    return float(a * b[1])


def estimates(df) -> dict:
    return {
        "AIPW: per-arm outcome regressions + logistic propensity on screening-visit covariates": ("S7", _aipw),
        "2SLS: distance to program building as instrument, with covariates": ("S16", _tsls_distance),
        "Wald: lives within 2.5 km of the program building": ("S16", _wald_near),
        "fuzzy RD at HbA1c 6.0% (6.0 vs 5.9 bins)": ("S30", _rdd_adjacent),
        "fuzzy RD at HbA1c 6.0% (local linear, bandwidth 0.3)": ("S30", _rdd_local_linear, "info"),
        "front-door through 6-month weight change": ("S14", _front_door_weight),
        "naive difference in means": (None, lambda d: float(est.naive_difference(d, T_COL, Y_COL))),
    }


# ---------------------------------------------------------------- diagnostics

def _diff_t(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = a.mean() - b.mean()
    return float(d), float(d / np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)))


def diagnostics(df) -> list[dict]:
    t = df[T_COL].to_numpy(float)
    e = est._logit_fit_predict(_X(df), t)
    overlap_share = float(((e > 0.02) & (e < 0.98)).mean())

    cells = df.assign(_band=_band(df["hba1c_baseline"])).groupby(
        ["clinic_id", "_band", "slot_open_visit_week"])[T_COL].agg(["min", "max"])
    n_bad_cells = int((cells["min"] == cells["max"]).sum())

    F = est.first_stage_f(df["distance_to_program_km"].to_numpy(float), t)

    h = np.round(df["hba1c_baseline"].to_numpy(float) * 10)
    jump, t_jump = _diff_t(t[h == 60], t[h == 59])

    w = df["weight_change_6m_kg"].to_numpy(float)
    dw, t_w = _diff_t(w[t == 1], w[t == 0])

    return [
        {"check": "propensity overlap (share with estimated propensity in (0.02, 0.98))", "strategy": "S7",
         "assumption_id": "S7.1", "value": round(overlap_share, 4), "rule": "violated if < 0.95",
         "violated": bool(overlap_share < 0.95), "expected": False},
        {"check": "clinic × HbA1c band × slot cells with only enrolled or only non-enrolled patients",
         "strategy": "S7", "assumption_id": "S7.1", "value": n_bad_cells, "rule": "violated if > 0",
         "violated": bool(n_bad_cells > 0), "expected": False},
        {"check": "first-stage F of enrollment on distance to program building", "strategy": "S16",
         "assumption_id": "S16.1", "value": round(F, 2), "rule": "violated if F < 10",
         "violated": bool(F < 10), "expected": False},
        {"check": "enrollment jump between HbA1c 5.9% and 6.0% (difference, t)", "strategy": "S30",
         "assumption_id": "S30.1", "value": [round(jump, 3), round(t_jump, 2)], "rule": "violated if |t| < 3",
         "violated": bool(abs(t_jump) < 3), "expected": False},
        {"check": "difference in 6-month weight change, enrolled minus not (kg, t)", "strategy": "S14",
         "assumption_id": "S14.1", "value": [round(dw, 3), round(t_w, 2)], "rule": "violated if |t| < 3",
         "violated": bool(abs(t_w) < 3), "expected": False},
    ]

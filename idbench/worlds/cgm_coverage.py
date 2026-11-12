"""Entry: a region starts covering continuous glucose monitors (CGMs). Estimand: LATE (among switchers).

Estimand chosen by the user (LATE); variable count drawn at random (seed 20261112): 20 released variables.
Constraint: only S37 (fuzzy DiD) identifies the estimand.

The ground truth notes that fuzzy DiD identifies the effect among switchers (units whose treatment changed
because of a group-level change over time), not compliers to a unit-level offer. So the question asks about
switchers: North-region patients who started a CGM in 2024 because of the new coverage.

Survives:  S37  Wald-DiD (2023 -> 2024): untreated HbA1c trends are parallel across regions, South uptake is
                stable, nobody stops because of coverage, and each patient's effect is the same every year.
Fails:     S16  IV with region as instrument: regions differ in HbA1c before the policy (S16.2)
           S16  IV with year as instrument (North before/after): a drug rollout lowers HbA1c everywhere in 2024 (S16.3)
           S34  sharp DiD: the policy's effect diluted by the share who switched (wrong estimand)
           S34  individual DiD (new users vs never users in the North): engaged patients gained more from the
                2024 drug rollout, and switchers are more engaged than never-users (parallel trends fail)
           S7   users vs non-users, adjusted: unrecorded self-management drives CGM use and HbA1c (S7.2)
"""

from __future__ import annotations

import numpy as np

from .. import estimators as est
from ..scm import SCM, Node

WORLD = "cgm_coverage"
ESTIMAND = "LATE"
N = 6000
MIN_GAP = 0.08  # HbA1c percentage points
ID_COLUMN = "patient_id"
ITEM_INFO = {"draw": {"seed": 20261112, "estimand": "LATE", "n_variables": 20,
                      "how": "estimand chosen by the user (LATE, only fuzzy DiD works); variable count uniform "
                             "on 10-20"},
             "estimand_note": "LATE among switchers: North patients whose 2024 CGM use is 1 with the coverage "
                              "and would have been 0 without it (de Chaisemartin & D'Haultfoeuille, 2018)."}
QUESTION = ("Among patients in the North region who started using a continuous glucose monitor in 2024 because of "
            "the new coverage, how much did using a CGM change their 2024 HbA1c?")

YEARS = (2022, 2023, 2024)
TREND = {2022: 0.0, 2023: -0.05, 2024: -0.30}  # common to both regions (2024: new drug class rolls out)
DRIFT = {2022: 0.0, 2023: -0.03, 2024: -0.35}  # more engaged patients (higher U) gain more from the rollout;
# U has the same distribution in both regions, so region-level trends stay parallel


def _sig(x):
    return 1 / (1 + np.exp(-x))


def build_scm(k: dict | None = None) -> SCM:
    def level(v):  # untreated HbA1c level before year effects
        return (7.6 + 0.35 * v["north"] + 0.3 * v["lowinc"] + 0.02 * (v["yrs"] - 9) + 0.4 * v["insulin"]
                + 0.01 * (v["bmi"] - 32) - 0.12 * v["U"])

    def tau(v):  # each patient's effect of CGM use on HbA1c, the same every year
        return -0.3 - 0.6 * v["lowinc"] - 0.3 * (level(v) - 7.6) - 0.15 * v["insulin"]

    def uptake_logit(v):
        return -1.6 + 0.9 * v["insulin"] + 0.6 * v["U"] - 1.8 * v["lowinc"] + 0.03 * (v["yrs"] - 9)

    def cgm(year):  # persistent use: one uniform per patient; coverage shifts the threshold in 2024 (North only)
        def f(v, r, n):
            shift = (2.0 + 1.2 * v["lowinc"]) * v["policy"] if year == 2024 else 0.0
            return (v["u_cgm"] < _sig(uptake_logit(v) + shift)).astype(float)
        return f

    def hba1c(year):
        def f(v, r, n):
            y0 = level(v) + TREND[year] + DRIFT[year] * v["U"] + r.normal(0, 0.35, n)
            return np.clip(y0 + tau(v) * v[f"T{year}"], 4.5, 14).round(1)
        return f

    nodes = [
        Node("north", lambda v, r, n: r.binomial(1, 0.5, n), "north ~ Bernoulli(0.5)  (region: 1 = North)", True,
             "region_north", "group"),
        Node("age", lambda v, r, n: np.clip(r.normal(60, 10, n), 25, 90).round(), "age ~ clip(N(60, 10²), 25, 90)",
             True, "age", "covariate"),
        Node("female", lambda v, r, n: r.binomial(1, 0.45, n), "female ~ Bernoulli(0.45)", True, "female",
             "covariate"),
        Node("bmi", lambda v, r, n: np.clip(r.normal(32, 6, n), 18, 60).round(1), "bmi ~ clip(N(32, 6²), 18, 60)",
             True, "bmi", "covariate"),
        Node("yrs", lambda v, r, n: np.clip(r.normal(9, 6, n).round(), 0, 40), "yrs ~ clip(round(N(9, 6²)), 0, 40)",
             True, "years_with_diabetes", "covariate"),
        Node("insulin", lambda v, r, n: r.binomial(1, _sig(-1.5 + 0.08 * (v["yrs"] - 9))),
             "insulin ~ Bernoulli(σ(−1.5 + 0.08(yrs−9)))", True, "on_insulin", "covariate"),
        Node("smoker", lambda v, r, n: r.binomial(1, 0.15, n), "smoker ~ Bernoulli(0.15)", True, "current_smoker",
             "covariate"),
        Node("rural", lambda v, r, n: r.binomial(1, _sig(-0.6 + 0.5 * v["north"])),
             "rural ~ Bernoulli(σ(−0.6 + 0.5·north))", True, "rural", "covariate"),
        Node("lowinc", lambda v, r, n: r.binomial(1, _sig(-1.0 + 0.6 * v["north"] + 0.4 * v["rural"])),
             "lowinc ~ Bernoulli(σ(−1.0 + 0.6·north + 0.4·rural))", True, "low_income", "covariate"),
        Node("egfr", lambda v, r, n: np.clip(80 - 0.6 * (v["age"] - 60) + r.normal(0, 15, n), 10, 130).round(),
             "egfr = clip(80 − 0.6(age−60) + N(0, 15²), 10, 130)", True, "egfr", "covariate"),
        Node("meds", lambda v, r, n: np.clip((1.5 + 0.06 * v["yrs"] + 0.8 * v["insulin"] + r.normal(0, 0.7, n)).round(),
                                             0, 5), "meds = clip(round(1.5 + 0.06·yrs + 0.8·insulin + N(0, 0.7²)), 0, 5)",
             True, "n_diabetes_meds", "covariate"),
        Node("U", lambda v, r, n: r.normal(0, 1, n), "U ~ N(0, 1)  (self-management engagement; not recorded)", False,
             None, "latent"),
        Node("u_cgm", lambda v, r, n: r.uniform(0, 1, n), "u_cgm ~ Uniform(0, 1)  (persistent taste for CGM use)",
             False, None, "latent"),
        Node("policy", lambda v, r, n: v["north"], "policy = north  (CGM coverage in force in 2024)", False, None,
             "policy"),
        Node("T2022", cgm(2022), "T2022 = 1{u_cgm < σ(−1.6 + 0.9·insulin + 0.6·U − 1.8·lowinc + 0.03(yrs−9))}  (cost keeps low-income patients off)",
             True, "cgm_2022", "treatment"),
        Node("T2023", cgm(2023), "T2023 = same rule as T2022 (use is persistent)", True, "cgm_2023", "treatment"),
        Node("T2024", cgm(2024), "T2024 = 1{u_cgm < σ(same + (2.0 + 1.2·lowinc)·policy)}  (coverage only lowers the threshold, most for low income)",
             True, "cgm_2024", "treatment"),
        Node("Y2022", hba1c(2022), "Y_t = clip(level + trend_t + drift_t·U + τ·T_t + N(0, 0.35²), 4.5, 14);  drift = 0, −0.03, −0.35;  level = 7.6 + 0.35·north "
             "+ 0.3·lowinc + 0.02(yrs−9) + 0.4·insulin + 0.01(bmi−32) − 0.12·U;  trend = 0, −0.05, −0.30;  "
             "τ = −0.3 − 0.6·lowinc − 0.3(level − 7.6) − 0.15·insulin", True, "hba1c_2022", "outcome_pre"),
        Node("Y2023", hba1c(2023), "Y2023: as Y_t", True, "hba1c_2023", "outcome_pre"),
        Node("Y2024", hba1c(2024), "Y2024: as Y_t", True, "hba1c_2024", "outcome"),
        Node("endo", lambda v, r, n: r.binomial(1, _sig(-1.0 + 0.8 * v["T2024"] + 0.5 * v["insulin"])),
             "endo ~ Bernoulli(σ(−1.0 + 0.8·T2024 + 0.5·insulin))", True, "endocrinologist_visit_2024", "post_treatment"),
        Node("hypo", lambda v, r, n: r.poisson(np.exp(-2.5 + 0.6 * v["insulin"] - 0.3 * v["T2024"])),
             "hypo ~ Poisson(exp(−2.5 + 0.6·insulin − 0.3·T2024))", True, "hypoglycemia_er_visits_2024",
             "post_treatment"),
        Node("visits", lambda v, r, n: r.poisson(np.exp(1.2 + 0.1 * v["meds"] + 0.2 * v["T2024"])),
             "visits ~ Poisson(exp(1.2 + 0.1·meds + 0.2·T2024))", True, "clinic_visits_2024", "post_treatment"),
    ]
    return SCM(nodes)


def variants():
    yield {}, "S37"


def assess(k: dict | None = None) -> dict:
    return {
        "S37": {"verdict": "valid", "local": True,
                "reason": "Untreated HbA1c trends are parallel across regions; South uptake is unchanged; coverage only "
                          "makes CGMs easier to get, so nobody stops; each patient's effect is the same every year. "
                          "The ratio of the outcome DiD to the uptake DiD (2023 -> 2024) is the effect among switchers."},
        "S16": {"verdict": "fails", "failure": "assumption", "assumption_id": "S16.2;S16.3",
                "assumption": "Instrument is as good as random; exclusion",
                "reason": "Region as the instrument: North patients are poorer and more rural, with higher HbA1c "
                          "before the policy (S16.2). Year as the instrument within the North: HbA1c fell everywhere "
                          "in 2024 because of a new drug class, so time affects HbA1c directly (S16.3)."},
        "S34": {"verdict": "fails", "failure": "wrong_estimand;assumption", "assumption_id": "S34.2",
                "link": "not listed for LATE",
                "reason": "Sharp DiD of HbA1c between regions gives the effect of the coverage policy on everyone, "
                          "diluted by the share who switched, not the effect of using a CGM among switchers. A "
                          "patient-level DiD (new users vs never users in the North) fails parallel trends: more "
                          "engaged patients gained more from the 2024 drug rollout, and switchers are more engaged."},
        "S7": {"verdict": "fails", "failure": "assumption", "assumption_id": "S7.2", "link": "not listed for LATE",
               "assumption": "No unmeasured confounding given X",
               "reason": "Patients chose CGM use with their doctors; unrecorded self-management drives both use and "
                         "HbA1c. It also targets users, not switchers."},
    }


def describe(k: dict | None, n: int) -> str:
    return f"""\
A diabetes registry covers adults with type 2 diabetes in two health regions, North and South. Continuous glucose
monitors (CGMs) — wearable sensors that track blood sugar around the clock — were available in both regions but
mostly paid out of pocket. In January 2024 the North region's public insurer began covering CGMs in full for adults
with type 2 diabetes. The South region's coverage did not change. Coverage made a CGM cheaper to get; it did not
require anyone to use one.

Patients decided with their doctors whether to use a CGM. The dataset follows the same {n:,} registry patients over
2022, 2023 and 2024: whether they filled CGM sensor prescriptions in each year, and their HbA1c (average blood sugar
over the previous three months, in %) measured at their year-end check. Patients in the North are on average more
rural and lower-income than in the South. During 2024 a new class of diabetes medicines came into wide use in both
regions.

## Columns

| Column | Meaning |
|---|---|
| patient_id | Patient identifier |
| region_north | 1 = North region, 0 = South region |
| age | Age in 2022 (years) |
| female | 1 = female, 0 = male |
| bmi | Body-mass index in 2022 (kg/m²) |
| years_with_diabetes | Years since diabetes diagnosis, as of 2022 |
| on_insulin | 1 = using insulin in 2022 |
| current_smoker | 1 = smoker in 2022 |
| rural | 1 = lives in a rural area |
| low_income | 1 = household income below the regional median |
| egfr | Kidney function (eGFR, mL/min/1.73m²) in 2022 |
| n_diabetes_meds | Number of diabetes medications in 2022 |
| cgm_2022 | 1 = filled CGM sensor prescriptions in 2022 |
| cgm_2023 | 1 = filled CGM sensor prescriptions in 2023 |
| cgm_2024 | 1 = filled CGM sensor prescriptions in 2024 |
| hba1c_2022 | HbA1c at the 2022 year-end check (%) |
| hba1c_2023 | HbA1c at the 2023 year-end check (%) |
| hba1c_2024 | HbA1c at the 2024 year-end check (%) |
| endocrinologist_visit_2024 | 1 = saw an endocrinologist in 2024 |
| hypoglycemia_er_visits_2024 | Emergency visits for low blood sugar in 2024 |
| clinic_visits_2024 | Primary-care visits in 2024 |
"""


def truth(scm, n, seed) -> dict:
    nat = scm.sample(n, seed)
    no_policy = scm.sample(n, seed, do={"policy": 0})["T2024"]
    y1 = scm.sample(n, seed, do={"T2024": 1})["Y2024"]
    y0 = scm.sample(n, seed, do={"T2024": 0})["Y2024"]
    effect = y1 - y0
    north = nat["north"] == 1
    switchers = north & (nat["T2024"] == 1) & (no_policy == 0)
    users24 = nat["T2024"] == 1
    return {"value": float(effect[switchers].mean()),            # LATE among switchers
            "share_switchers_north": float(switchers[north].mean()),
            "att_2024_users": float(effect[users24].mean()),
            "ate": float(effect.mean())}


def _wald_did(d):
    n, s = d[d.region_north == 1], d[d.region_north == 0]
    dy = (n.hba1c_2024 - n.hba1c_2023).mean() - (s.hba1c_2024 - s.hba1c_2023).mean()
    dt = (n.cgm_2024 - n.cgm_2023).mean() - (s.cgm_2024 - s.cgm_2023).mean()
    return dy / dt


BASELINE = ["age", "female", "bmi", "years_with_diabetes", "on_insulin", "current_smoker", "rural", "low_income",
            "egfr", "n_diabetes_meds"]


def estimates(df) -> dict:
    north = lambda d: d[d.region_north == 1]  # noqa: E731
    return {
        "fuzzy DiD (Wald-DiD, 2023 -> 2024)": ("S37", _wald_did),
        "IV: region as instrument (2024 only)": (
            "S16", lambda d: est.wald(d, "region_north", "cgm_2024", "hba1c_2024")),
        "IV: year as instrument (North, 2023 vs 2024)": (
            "S16", lambda d: ((north(d).hba1c_2024 - north(d).hba1c_2023).mean()
                              / (north(d).cgm_2024 - north(d).cgm_2023).mean())),
        "individual DiD in the North: new 2024 users vs never users, change 2023 -> 2024": (
            "S34", lambda d: ((lambda n: (n.hba1c_2024 - n.hba1c_2023)[(n.cgm_2023 == 0) & (n.cgm_2024 == 1)].mean()
                                         - (n.hba1c_2024 - n.hba1c_2023)[(n.cgm_2023 == 0) & (n.cgm_2024 == 0)].mean())
                              (north(d)))),
        "sharp DiD of HbA1c (2023 -> 2024)": (
            "S34", lambda d: (north(d).hba1c_2024 - north(d).hba1c_2023).mean()
            - (d[d.region_north == 0].hba1c_2024 - d[d.region_north == 0].hba1c_2023).mean()),
        "users vs non-users 2024 (North), adjusted for baseline": (
            "S7", lambda d: est.backdoor_att(north(d), "cgm_2024", "hba1c_2024", BASELINE)),
        "users vs non-users 2024 (North), adjusted for baseline + 2023 HbA1c": (
            "S7", lambda d: est.backdoor_att(north(d), "cgm_2024", "hba1c_2024", BASELINE + ["hba1c_2023"])),
    }


def _diff_t(a, b):
    """Difference in means of two samples and its t statistic."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = a.mean() - b.mean()
    return d, d / np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))


def diagnostics(df) -> list[dict]:
    n, s = df[df.region_north == 1], df[df.region_north == 0]
    up_n, up_s = (n.cgm_2024 - n.cgm_2023).mean(), (s.cgm_2024 - s.cgm_2023).mean()
    pre, t_pre = _diff_t(n.hba1c_2023 - n.hba1c_2022, s.hba1c_2023 - s.hba1c_2022)
    gap, t_gap = _diff_t(n.hba1c_2023, s.hba1c_2023)
    south_change, t_south = _diff_t(s.hba1c_2024, s.hba1c_2023)
    stoppers = float(((n.cgm_2023 == 1) & (n.cgm_2024 == 0)).mean())
    return [
        {"check": "uptake change 2023->2024, North minus South", "strategy": "S37", "assumption_id": "S37.1",
         "value": round(up_n - up_s, 3), "rule": "violated if < 0.05", "violated": (up_n - up_s) < 0.05,
         "expected": False},
        {"check": "South uptake change 2023->2024", "strategy": "S37 (option B)", "assumption_id": "S37.6",
         "value": round(up_s, 4), "rule": "violated if |change| > 0.01", "violated": abs(up_s) > 0.01,
         "expected": False},
        {"check": "pre-trend: HbA1c change 2022->2023, North minus South (t)", "strategy": "S37",
         "assumption_id": "S37.2", "value": [round(pre, 3), round(t_pre, 2)], "rule": "violated if |t| > 3",
         "violated": abs(t_pre) > 3, "expected": False},
        {"check": "North patients who stopped CGM in 2024", "strategy": "S37", "assumption_id": "S37.3",
         "value": stoppers, "rule": "violated if > 0.01", "violated": stoppers > 0.01, "expected": False},
        {"check": "HbA1c gap between regions in 2023, before the policy (t)", "strategy": "S16 (region instrument)",
         "assumption_id": "S16.2", "value": [round(gap, 3), round(t_gap, 2)], "rule": "violated if |t| > 3",
         "violated": abs(t_gap) > 3, "expected": True},
        {"check": "South HbA1c change 2023->2024, with no policy (t)", "strategy": "S16 (year instrument)",
         "assumption_id": "S16.3", "value": [round(south_change, 3), round(t_south, 2)], "rule": "violated if |t| > 3",
         "violated": abs(t_south) > 3, "expected": True},
    ]

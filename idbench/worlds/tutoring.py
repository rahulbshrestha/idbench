"""World: an after-school math tutoring program. Estimand: ATT.

Knobs pick which assumptions hold. Each knob is a structural switch in the SCM:
  selection   "observed"   enrollment depends only on recorded prior GPA (backdoor adjustment works)
              "unobserved" enrollment also depends on unrecorded motivation U, which affects scores
  lottery     False / True  seats offered by lottery; nobody can enroll without an offer (one-sided)
  pre_period  False / True  last year's math score is released
  trends      "parallel"   score growth without the program is the same for everyone
              "diverging"  stronger and more motivated students improve faster (breaks parallel trends)

`assess` turns a knob setting into a verdict for every ATT candidate in the ground truth, citing the
assumption that fails. `variants` keeps the settings where exactly one strategy survives, or none.
"""

from __future__ import annotations

import itertools

import numpy as np

from .. import catalog
from .. import estimators as est
from ..scm import SCM, Node

WORLD = "tutoring"
ESTIMAND = "ATT"
QUESTION = ("How much did the after-school tutoring program change this year's math scores "
            "for the students who enrolled in it?")
OUTCOME_RANGE = (0, 100)

KNOBS = {
    "selection": ["observed", "unobserved"],
    "lottery": [False, True],
    "pre_period": [False, True],
    "trends": ["parallel", "diverging"],
}


def _sigmoid(x):
    return 1 / (1 + np.exp(-x))


def _x(v):  # standardized prior GPA
    return (v["gpa"] - 3.0) / 0.5


def build_scm(k: dict) -> SCM:
    unobs = k["selection"] == "unobserved"
    diverging = k["trends"] == "diverging"
    lottery = k["lottery"]

    if unobs:
        logit, logit_s = (lambda v: -0.3 + 0.6 * _x(v) + 1.5 * v["U"]), "-0.3 + 0.6·X + 1.5·U"
    else:
        logit, logit_s = (lambda v: -0.3 + 0.8 * _x(v)), "-0.3 + 0.8·X"
    gate = (lambda v: v["Z"]) if lottery else (lambda v: 1.0)
    growth = (lambda v: 3 + 2 * _x(v) + 2 * v["U"]) if diverging else (lambda v: 3.0)
    growth_s = "3 + 2·X + 2·U" if diverging else "3"

    nodes = [
        Node("gpa", lambda v, r, n: np.clip(r.normal(3.0, 0.5, n), 1.0, 4.0).round(2),
             "gpa ~ clip(N(3, 0.5²), 1, 4);  X = (gpa − 3)/0.5", True, "prior_gpa", "covariate"),
        Node("U", lambda v, r, n: r.normal(0, 1, n), "U ~ N(0, 1)  (motivation; not recorded)", False, None, "latent"),
    ]
    if lottery:
        nodes.append(Node("Z", lambda v, r, n: r.binomial(1, 0.5, n), "Z ~ Bernoulli(0.5)  (seat offered by lottery)",
                          True, "offered_seat", "instrument"))
    nodes += [
        Node("T", lambda v, r, n: gate(v) * r.binomial(1, _sigmoid(logit(v))),
             f"T = {'Z · ' if lottery else ''}Bernoulli(sigmoid({logit_s}))", True, "enrolled", "treatment"),
        Node("Y_pre", lambda v, r, n: np.clip(60 + 5 * _x(v) + 4 * v["U"] + r.normal(0, 5, n), 0, 100).round(1),
             "Y_pre = clip(60 + 5·X + 4·U + N(0, 5²), 0, 100)", k["pre_period"], "math_score_last_year", "pre_outcome"),
        Node("Y", lambda v, r, n: np.clip(60 + 5 * _x(v) + 4 * v["U"] + growth(v) + (5 + 3 * v["U"] + _x(v)) * v["T"]
                                          + r.normal(0, 5, n), 0, 100).round(1),
             f"Y = clip(60 + 5·X + 4·U + growth + τ·T + N(0, 5²), 0, 100);  growth = {growth_s};  τ = 5 + 3·U + X",
             True, "math_score_this_year", "outcome"),
    ]
    return SCM(nodes)


# ---------------------------------------------------------------- which strategies survive

def _fail(kind, reason, assumption=None):
    return {"verdict": "fails", "failure": kind, "reason": reason, "assumption": assumption}


def assess(k: dict) -> dict:
    """Verdict for every ATT candidate in the ground truth, plus S16 (accepted as equivalent to S20)."""
    unobs, lottery, pre = k["selection"] == "unobserved", k["lottery"], k["pre_period"]
    parallel = pre and k["trends"] == "parallel"
    v = {}

    v["S1"] = (_fail("wrong_estimand", "The lottery randomized the offer, not enrollment. Comparing by offer "
                     "gives the effect of being offered (ITT), not the effect on enrollees.",
                     "Full compliance, for effects of the treatment received: treatment received equals treatment assigned")
               if lottery else
               _fail("assumption", "Enrollment was chosen, not randomly assigned.", "Treatment was randomly assigned"))

    v["S7"] = (_fail("assumption", "Motivation drives both enrollment and scores and was not recorded.",
                     "No unmeasured confounding given X")
               if unobs else {"verdict": "valid", "reason": "Enrollment depends only on recorded prior GPA."})

    if not pre:
        v["S34"] = _fail("data_missing", "Only one year of scores; no pre-program outcome.")
    elif not parallel:
        v["S34"] = _fail("assumption", "Stronger and more motivated students improve faster, and they are the ones "
                         "who enroll, so enrollees' scores would have grown faster anyway.",
                         "Parallel trends without treatment")
    else:
        v["S34"] = {"verdict": "valid", "reason": "Two periods; motivation shifts score levels but not growth."}

    v["S35"] = ({"verdict": "equivalent", "reason": "Single adoption date, so staggered DiD reduces to DiD (S34)."}
                if v["S34"]["verdict"] == "valid" else
                dict(v["S34"], reason="Single adoption date (reduces to DiD). " + v["S34"]["reason"]))

    v["S36"] = _fail("data_missing", "No subgroup that the program could not affect, within treated and comparison areas.")
    for code in ("S41", "S42", "S43"):
        v[code] = _fail("data_missing", "Many treated units and at most one pre-program period, not a long panel.")
    v["S12"] = _fail("data_missing", "No second population to transport an effect from.")
    v["S13"] = _fail("data_missing", "No experimental sample with short-term surrogate outcomes.")
    v["S14"] = _fail("data_missing", "No measured mediator that carries the whole effect.")
    v["S15"] = _fail("data_missing", "No proxies of the unrecorded motivation.")
    v["S32"] = _fail("data_missing", "No running variable with an eligibility cutoff.")

    if lottery:
        v["S20"] = {"verdict": "valid", "reason": "Lottery offer is random, only offered students can enroll, "
                    "and the offer affects scores only through enrollment."}
        v["S16"] = {"verdict": "equivalent", "reason": "With no always-takers, the IV estimand (LATE) equals the ATT."}
    else:
        v["S20"] = _fail("data_missing", "No instrument.")

    v["S63"] = {"verdict": "bounds", "reason": "Scores lie in [0, 100], so worst-case bounds always apply; "
                "they bound the ATT but do not point-identify it."}
    return v


def variants():
    seen = set()
    for sel, lot, pre, tr in itertools.product(*KNOBS.values()):
        if not pre:
            tr = "n/a"
        k = {"selection": sel, "lottery": lot, "pre_period": pre, "trends": tr}
        key = tuple(k.values())
        if key in seen:
            continue
        seen.add(key)
        valid = [c for c, a in assess(k).items() if a["verdict"] == "valid"]
        if len(valid) <= 1:
            yield k, (valid[0] if valid else None)


# ---------------------------------------------------------------- description

def describe(k: dict, n: int) -> str:
    p = [f"A school district ran a new after-school math tutoring program this year. The dataset has one row "
         f"per student ({n:,} students) from the district's middle schools."]
    if k["lottery"]:
        p.append("The program had more applicants than seats, so the district offered seats by lottery among all "
                 "students. Only students who were offered a seat could enroll; an offered student could still "
                 "decide not to enroll.")
    if k["selection"] == "unobserved":
        p.append(("Among offered students, families" if k["lottery"] else "Families") +
                 " decided for themselves whether to enroll. Teachers say the most motivated students were the most "
                 "eager to sign up. The district did not record any measure of motivation.")
    else:
        p.append(("Among offered students, enrollment" if k["lottery"] else "Enrollment") +
                 " was decided by school counselors, who by district policy looked only at the student's prior GPA. "
                 "Within the same GPA, whether a student ended up enrolled came down to after-school scheduling "
                 "that the district says was unrelated to ability or motivation.")
    if k["pre_period"]:
        if k["trends"] == "diverging":
            p.append("The district also provides each student's math score from last year, before the program "
                     "existed. District reports note that scores of high-GPA and highly motivated students have "
                     "been rising faster year over year than those of other students.")
        else:
            p.append("The district also provides each student's math score from last year, before the program "
                     "existed. Year-over-year score growth has historically been similar across student groups.")
    p.append("Math scores are on the district's 0–100 scale.")

    cols = ["| Column | Meaning |", "|---|---|", "| unit_id | Student identifier |",
            "| prior_gpa | GPA from the previous school year (1.0–4.0) |"]
    if k["lottery"]:
        cols.append("| offered_seat | 1 if the student won a seat in the lottery, else 0 |")
    cols.append("| enrolled | 1 if the student enrolled in the tutoring program, else 0 |")
    if k["pre_period"]:
        cols.append("| math_score_last_year | Math score last year, before the program (0–100) |")
    cols.append("| math_score_this_year | Math score at the end of this year (0–100) |")
    return "\n\n".join(p) + "\n\n## Columns\n\n" + "\n".join(cols) + "\n"


# ---------------------------------------------------------------- verification

def estimates(df) -> dict:
    """Every reference estimator whose data is present: name -> (strategy code, function of df)."""
    t, y = "enrolled", "math_score_this_year"
    out = {"naive difference": (None, lambda d: est.naive_difference(d, t, y)),
           "backdoor on prior_gpa": ("S7", lambda d: est.backdoor_att(d, t, y, ["prior_gpa"]))}
    if "math_score_last_year" in df:
        out["backdoor on prior_gpa + last year's score"] = (
            "S7", lambda d: est.backdoor_att(d, t, y, ["prior_gpa", "math_score_last_year"]))
        out["difference-in-differences"] = ("S34", lambda d: est.did_att(d, t, y, "math_score_last_year"))
    if "offered_seat" in df:
        out["ITT (compare by offer)"] = ("S1", lambda d: est.itt(d, "offered_seat", y))
        out["Wald IV"] = ("S20", lambda d: est.wald(d, "offered_seat", t, y))
    return out


def truth(scm, n, seed) -> dict:
    po = scm.potential_outcomes(n, seed, "T", "Y")
    treated = po["T"] == 1
    return {"value": float((po.loc[treated, "Y1"] - po.loc[treated, "Y0"]).mean()),  # ATT
            "ate": float((po.Y1 - po.Y0).mean())}


def bounds(df):
    return est.worst_case_att_bounds(df, "enrolled", "math_score_this_year", *OUTCOME_RANGE)


def candidate_codes() -> list[str]:
    return list(catalog.candidates(ESTIMAND))

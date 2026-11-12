"""Entry: a pragmatic trial of a home exercise program after a heart attack. Estimand: Per-Protocol Effect.

Drawn at random (seed 20261110): estimand PER_PROTOCOL, 16 released variables.

The ground truth lists two strategies for the per-protocol effect:
  S48  Randomization plus sequential exchangeability for adherence   (main)   -> holds here
  S26  IV for per-protocol effect                                     (added)  -> fails: exclusion (S26.3)
How a trialist would see it (Hernán & Robins): adherence is decided at review visits and driven by recorded
symptoms, mood, age and baseline fitness, so inverse probability weighting for adherence works. Symptoms are
affected by earlier exercise and by unrecorded cardiac reserve, so adjusting for them in a regression does
not. The exercise arm also got nurse phone calls, so assignment affects walking beyond exercise and the IV
route fails. Common shortcuts (ITT, naive per-protocol, as-treated) are included as decoys.
"""

from __future__ import annotations

import numpy as np

from .. import estimators as est
from ..scm import SCM, Node

WORLD = "cardiac_rehab"
ESTIMAND = "PER_PROTOCOL"
N = 6000
MIN_GAP = 8.0  # metres: a decoy must miss the truth by more than this
ID_COLUMN = "participant_id"
ITEM_INFO = {"draw": {"seed": 20261110, "estimand": "PER_PROTOCOL", "n_variables": 16,
                      "how": "estimand drawn uniformly from estimands.csv; variable count uniform on 10-20"}}
QUESTION = ("If every participant had followed their assigned arm for the full nine months — those assigned to "
            "the home exercise program exercising in every three-month block, and those assigned to usual care "
            "never starting structured exercise — how much would average 6-minute walk distance at 12 months "
            "differ between the two arms?")

ADHERENCE = ["exercised_months_1_3", "exercised_months_4_6", "exercised_months_7_9"]
BASELINE = ["age", "female", "bmi", "diabetes", "ejection_fraction", "current_smoker", "phq9_depression",
            "baseline_walk_m"]


def _sig(x):
    return 1 / (1 + np.exp(-x))


def build_scm(k: dict | None = None) -> SCM:
    def adherence_logit(v, prev_a, symptoms):
        """Adherence in block k: in the exercise arm, keep exercising; in usual care, start exercising."""
        z = v["Z"]
        if prev_a is None:  # block 1: decided at enrollment
            arm1 = 1.2 - 0.10 * (v["phq9"] - 6) - 0.03 * (v["age"] - 62) + 0.005 * (v["walk0"] - 430)
            arm0 = -2.4 + 0.004 * (v["walk0"] - 430)
        else:  # later blocks: decided at the review visit, after the symptom score
            arm1 = 0.5 + 1.8 * v[prev_a] - 1.0 * (v[symptoms] - 4) - 0.08 * (v["phq9"] - 6)
            arm0 = -3.0 + 1.8 * v[prev_a] - 0.6 * (v[symptoms] - 4)
        return np.where(z == 1, arm1, arm0)

    nodes = [
        Node("age", lambda v, r, n: np.clip(r.normal(62, 9, n), 35, 85).round(),
             "age ~ clip(N(62, 9²), 35, 85)", True, "age", "covariate"),
        Node("female", lambda v, r, n: r.binomial(1, 0.3, n), "female ~ Bernoulli(0.3)", True, "female", "covariate"),
        Node("bmi", lambda v, r, n: np.clip(r.normal(29, 4.5, n), 18, 48).round(1),
             "bmi ~ clip(N(29, 4.5²), 18, 48)", True, "bmi", "covariate"),
        Node("diabetes", lambda v, r, n: r.binomial(1, _sig(-1.3 + 0.12 * (v["bmi"] - 29) + 0.03 * (v["age"] - 62))),
             "diabetes ~ Bernoulli(σ(−1.3 + 0.12(bmi−29) + 0.03(age−62)))", True, "diabetes", "covariate"),
        Node("ef", lambda v, r, n: np.clip(r.normal(50, 8, n), 20, 70).round(),
             "ef ~ clip(N(50, 8²), 20, 70)  (ejection fraction, %)", True, "ejection_fraction", "covariate"),
        Node("smoker", lambda v, r, n: r.binomial(1, 0.22, n), "smoker ~ Bernoulli(0.22)", True, "current_smoker",
             "covariate"),
        Node("phq9", lambda v, r, n: np.clip(r.normal(6, 4, n).round(), 0, 27),
             "phq9 ~ clip(round(N(6, 4²)), 0, 27)  (depression score)", True, "phq9_depression", "covariate"),
        Node("U", lambda v, r, n: r.normal(0, 1, n), "U ~ N(0, 1)  (cardiac reserve; not recorded)", False, None,
             "latent"),
        Node("walk0", lambda v, r, n: np.clip(430 - 3 * (v["age"] - 62) - 35 * v["female"] - 3 * (v["bmi"] - 29)
                                              - 25 * v["diabetes"] + 2.2 * (v["ef"] - 50) - 20 * v["smoker"]
                                              + 12 * v["U"] + r.normal(0, 40, n), 80, 750).round(),
             "walk0 = clip(430 − 3(age−62) − 35·female − 3(bmi−29) − 25·diabetes + 2.2(ef−50) − 20·smoker + 12·U "
             "+ N(0, 40²), 80, 750)", True, "baseline_walk_m", "covariate"),
        Node("Z", lambda v, r, n: r.binomial(1, 0.5, n), "Z ~ Bernoulli(0.5)  (randomized to exercise program)",
             True, "assigned_exercise", "instrument"),
        Node("A1", lambda v, r, n: r.binomial(1, _sig(adherence_logit(v, None, None))),
             "A1 ~ Bernoulli(σ(Z=1: 1.2 − 0.10(phq9−6) − 0.03(age−62) + 0.005(walk0−430);  "
             "Z=0: −2.4 + 0.004(walk0−430)))", True, ADHERENCE[0], "treatment"),
        Node("L1", lambda v, r, n: np.clip(4.5 - 1.0 * v["A1"] - 1.3 * v["U"] - 0.05 * (v["ef"] - 50)
                                           + 0.08 * (v["phq9"] - 6) + r.normal(0, 1.2, n), 0, 10).round(1),
             "L1 = clip(4.5 − 1.0·A1 − 1.3·U − 0.05(ef−50) + 0.08(phq9−6) + N(0, 1.2²), 0, 10)  (symptoms, month 3)",
             True, "symptom_score_m3", "time_varying"),
        Node("A2", lambda v, r, n: r.binomial(1, _sig(adherence_logit(v, "A1", "L1"))),
             "A2 ~ Bernoulli(σ(Z=1: 0.5 + 1.8·A1 − 1.0(L1−4) − 0.08(phq9−6);  Z=0: −3.0 + 1.8·A1 − 0.6(L1−4)))",
             True, ADHERENCE[1], "treatment"),
        Node("L2", lambda v, r, n: np.clip(1.5 + 0.55 * v["L1"] - 0.9 * v["A2"] - 1.0 * v["U"]
                                           + r.normal(0, 1.2, n), 0, 10).round(1),
             "L2 = clip(1.5 + 0.55·L1 − 0.9·A2 − 1.0·U + N(0, 1.2²), 0, 10)  (symptoms, month 6)",
             True, "symptom_score_m6", "time_varying"),
        Node("A3", lambda v, r, n: r.binomial(1, _sig(adherence_logit(v, "A2", "L2"))),
             "A3 ~ Bernoulli(σ(Z=1: 0.5 + 1.8·A2 − 1.0(L2−4) − 0.08(phq9−6);  Z=0: −3.0 + 1.8·A2 − 0.6(L2−4)))",
             True, ADHERENCE[2], "treatment"),
        Node("Y", lambda v, r, n: np.clip(v["walk0"] + 10 + 20 * (v["A1"] + v["A2"] + v["A3"]) + 30 * v["Z"]
                                          - 8 * (v["L2"] - 4) + 30 * v["U"] + r.normal(0, 25, n), 50, 900).round(),
             "Y = clip(walk0 + 10 + 20(A1+A2+A3) + 30·Z − 8(L2−4) + 30·U + N(0, 25²), 50, 900)  "
             "(30·Z = nurse calls in the exercise arm)", True, "walk_m_month12", "outcome"),
        Node("W", lambda v, r, n: (-0.9 * (v["A1"] + v["A2"] + v["A3"]) - 1.2 * v["U"] + 0.03 * (v["bmi"] - 29)
                                   + r.normal(0, 1.5, n)).round(1),
             "W = −0.9(A1+A2+A3) − 1.2·U + 0.03(bmi−29) + N(0, 1.5²)  (weight change by month 12; post-treatment)",
             True, "weight_change_kg_m12", "post_treatment"),
    ]
    return SCM(nodes)


def variants():
    yield {}, "S48"


def assess(k: dict | None = None) -> dict:
    return {
        "S48": {"verdict": "valid",
                "reason": "Arm was randomized; adherence in each block depends only on recorded baseline factors, "
                          "earlier adherence and the recorded symptom score at the review visit; every history has "
                          "both adherers and non-adherers."},
        "S26": {"verdict": "fails", "failure": "assumption", "assumption_id": "S26.3",
                "assumption": "Exclusion: instrument affects the outcome only through treatment",
                "reason": "The exercise arm also received weekly nurse calls reviewing medication and diet, so "
                          "assignment improves walking beyond its effect on exercise."},
        "S1": {"verdict": "fails", "failure": "wrong_estimand", "link": "not listed for PER_PROTOCOL",
               "reason": "Comparing by arm gives the intention-to-treat effect, diluted by non-adherence "
                         "and crossover, not the effect of following the protocol."},
        "S7": {"verdict": "fails", "failure": "assumption", "assumption_id": "S7.3", "link": "not listed for PER_PROTOCOL",
               "assumption": "No post-treatment adjustment",
               "reason": "Symptom scores are affected by earlier exercise and by unrecorded cardiac reserve, so "
                         "adjusting for them in a regression blocks part of the effect and opens a path through "
                         "cardiac reserve (treatment-confounder feedback); weight change is post-treatment too."},
    }


def describe(k: dict | None, n: int) -> str:
    return f"""\
After a heart attack, many patients never get back to their earlier level of physical activity. A group of four
regional hospitals ran a pragmatic randomized trial of a home-based exercise program for patients discharged after
a first heart attack. The dataset has one row per participant ({n:,} participants).

At enrollment, a computer assigned each participant to the home exercise program or to usual care with equal
probability. The trial was open-label. Participants in the exercise program received a wrist-worn activity
tracker, a printed walking and strength routine, and a weekly phone call from a cardiac nurse who also went over
their medications and diet. Participants in usual care received standard discharge advice; some of them later
started a structured exercise routine on their own, for example at a local gym.

Activity trackers (the trial lent one to every participant for monitoring) logged sessions in three blocks:
months 1–3, 4–6 and 7–9. A participant counts as having exercised in a block if they did at least two structured
sessions a week on average. Many people in the exercise program stopped at some point, and some later restarted.

Participants came in for review visits at months 3 and 6, where a nurse recorded a symptom score (chest
discomfort, breathlessness and fatigue; 0 = none, 10 = severe). The trial coordinators' notes say that decisions to
stop, continue or start exercising were made right after these visits, and the reasons people gave were almost
always the symptoms scored at that visit, low mood, age, or how fit they were at enrollment. Exercise in turn tends
to ease symptoms over the following months. How much reserve a patient's heart had left after the heart attack
varies a lot between patients; it was not measured directly beyond the recorded ejection fraction.

At 12 months every participant completed a 6-minute walk test; there was no loss to follow-up. Weight was also
recorded at month 12.

## Columns

| Column | Meaning |
|---|---|
| participant_id | Participant identifier |
| age | Age at enrollment (years) |
| female | 1 = female, 0 = male |
| bmi | Body-mass index at enrollment (kg/m²) |
| diabetes | 1 = diagnosed diabetes at enrollment |
| ejection_fraction | Left-ventricular ejection fraction at discharge (%) |
| current_smoker | 1 = smoking at the time of the heart attack |
| phq9_depression | PHQ-9 depression score at enrollment (0–27) |
| baseline_walk_m | 6-minute walk distance at enrollment (metres) |
| assigned_exercise | 1 = randomized to the home exercise program, 0 = usual care |
| exercised_months_1_3 | 1 = exercised (≥ 2 structured sessions a week) in months 1–3 |
| symptom_score_m3 | Symptom score at the month-3 visit (0–10) |
| exercised_months_4_6 | 1 = exercised in months 4–6 |
| symptom_score_m6 | Symptom score at the month-6 visit (0–10) |
| exercised_months_7_9 | 1 = exercised in months 7–9 |
| walk_m_month12 | 6-minute walk distance at month 12 (metres) |
| weight_change_kg_m12 | Weight change from enrollment to month 12 (kg) |
"""


def truth(scm, n, seed) -> dict:
    """E[Y(z=1, exercise every block)] − E[Y(z=0, never exercise)], plus the ITT for reference."""
    follow1 = scm.sample(n, seed, do={"Z": 1, "A1": 1, "A2": 1, "A3": 1})["Y"].mean()
    follow0 = scm.sample(n, seed, do={"Z": 0, "A1": 0, "A2": 0, "A3": 0})["Y"].mean()
    itt1 = scm.sample(n, seed, do={"Z": 1})["Y"].mean()
    itt0 = scm.sample(n, seed, do={"Z": 0})["Y"].mean()
    return {"value": float(follow1 - follow0), "itt": float(itt1 - itt0)}


def estimates(df) -> dict:
    y, z = "walk_m_month12", "assigned_exercise"
    history = [BASELINE,
               BASELINE + ["symptom_score_m3"],
               BASELINE + ["symptom_score_m3", "symptom_score_m6"]]
    dose = df[ADHERENCE].mean(axis=1)
    return {
        "IPW for adherence (sequential exchangeability)": (
            "S48", lambda d: est.per_protocol_ipw(d, z, ADHERENCE, history, y)),
        "IV: assignment as instrument for share of blocks exercised": (
            "S26", lambda d: est.itt(d, z, y) / (d.loc[d[z] == 1, ADHERENCE].mean(axis=1).mean()
                                                  - d.loc[d[z] == 0, ADHERENCE].mean(axis=1).mean())),
        "ITT (compare by arm)": ("S1", lambda d: est.itt(d, z, y)),
        "naive per-protocol (adherers only, unweighted)": (
            None, lambda d: est.naive_per_protocol(d, z, ADHERENCE, y)),
        "as-treated, adjusted for baseline": (None, lambda d: est.as_treated(d, ADHERENCE, y, BASELINE)),
        "regression adjusting for symptom scores and weight change": (
            "S7", lambda d: est.regression_coef(d, y, [z] + ADHERENCE + BASELINE
                                                + ["symptom_score_m3", "symptom_score_m6", "weight_change_kg_m12"],
                                                [z] + ADHERENCE)),
    }

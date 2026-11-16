"""Archetype SEQ: two treatment stages with an intermediate measurement.

    X1 X2   baseline covariates     A1   stage-1 treatment     L1   intermediate response (moved by A1)
    A2      stage-2 treatment       R    assigned arm (only in the adherence design)       Y   outcome
    hidden: U (moves L1 and Y)

Estimand (DTR): E[Y(g)] - E[Y(0, 0)], where g = "give stage 1; give stage 2 only if L1 is below the threshold c".
Strategies: S4 (sequential randomization), S45 (g-methods), S48 (randomized arm + adherence adjustment).
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from .common import POINT_STRATEGIES, X_, finish, lacks, logit_p, rotate, sig, viol

NAME = "seq"
N = 8000
CLUSTER = None
HIDDEN = ["U"]


def defaults(J) -> dict:
    return dict(mode="obs", a1_u=0.0, a2_u=0.0, c_u=0.0, a1_x=J(0.7), a2_l=J(0.9), c_l=J(0.8),
                l_a=J(0.6), l_u=J(0.8), bu=J(1.0), th1=J(0.8), th2=J(0.9), th2l=J(0.6), g_l=J(0.7), c=0.3)


def simulate(k, n, seed, regime=None):
    rng = np.random.default_rng([seed, 45])
    e = {a: rng.standard_normal(n) for a in ("U", "X1", "l", "y")}
    u = {a: rng.random(n) for a in ("x2", "a1", "a2", "r", "c")}
    lg = lambda x: np.log(x / (1 - x))
    U, X1, X2 = e["U"], e["X1"], (u["x2"] < 0.45).astype(float)
    R = (u["r"] < 0.5).astype(float)
    mode = k["mode"]
    if regime is not None:
        A1 = np.full(n, 1.0 if regime == "g" else 0.0)
    elif mode == "smart":
        A1 = (u["a1"] < 0.5).astype(float)
    elif mode == "adhere":
        A1 = R
    else:
        A1 = (k["a1_x"] * X1 + k["a1_u"] * U + lg(u["a1"]) > 0).astype(float)
    L1 = np.round(0.5 * X1 + k["l_a"] * A1 + k["l_u"] * U + e["l"], 2)
    rule = (L1 < k["c"]).astype(float)
    if regime is not None:
        A2 = rule if regime == "g" else np.zeros(n)
    elif mode == "smart":
        A2 = (u["a2"] < 0.5).astype(float)
    elif mode == "adhere":  # arm 1 is told to follow the rule; some do the opposite. Arm 0 gets nothing.
        follows = 1.0 - k["c_l"] * (L1 - k["c"]) + 0.4 * X1 + k["c_u"] * U + lg(u["c"]) > 0
        A2 = np.where(R == 1, np.where(follows, rule, 1 - rule), 0.0)
    else:
        A2 = (0.2 - k["a2_l"] * (L1 - k["c"]) + 0.5 * A1 + 0.3 * X1 + k["a2_u"] * U + lg(u["a2"]) > 0).astype(float)
    Y = (X1 + 0.5 * X2 + k["bu"] * U + k["th1"] * A1 + k["th2"] * A2 - k["th2l"] * A2 * (L1 - k["c"])
         + k["g_l"] * L1 + e["y"])
    return dict(U=U, X1=X1, X2=X2, R=R, A1=A1, L1=L1, A2=A2, Y=Y)


def observed(k):
    return ["X1", "X2"] + (["R"] if k["mode"] == "adhere" else []) + ["A1", "L1", "A2", "Y"]


def data(k, n, seed):
    v = simulate(k, n, seed)
    return pd.DataFrame({c: v[c] for c in observed(k)})


def truth(k, estimand, n=400_000, seed=1):
    return float((simulate(k, n, seed, "g")["Y"] - simulate(k, n, seed, "00")["Y"]).mean())


def _wmean(y, w):
    return float(np.sum(y * w) / np.sum(w))


def e_s4(d, k, est):
    """Known, constant randomization probabilities: compare units whose path follows g with units on (0, 0)."""
    on_g = (d.A1 == 1) & (d.A2 == (d.L1 < k["c"]))
    return float(d.loc[on_g, "Y"].mean() - d.loc[(d.A1 == 0) & (d.A2 == 0), "Y"].mean())


def _p2(d, k):
    """P(A2 = 1 | history), fitted separately by stage-1 arm with a flexible model in L1."""
    low = (d.L1 < k["c"]).astype(float)
    f = d.assign(low=low, Llow=low * (d.L1 - k["c"]), Lc=d.L1 - k["c"], Xlow=low * d.X1)
    p = np.zeros(len(d))
    for a in (0, 1):
        m = (d.A1 == a).to_numpy()
        y = d.A2.to_numpy()[m]
        p[m] = y.mean() if y.min() == y.max() else logit_p(X_(f[m], ["X1", "X2", "Lc", "low", "Llow", "Xlow"]), y)
    return p


def e_s45(d, k, est):
    p1 = logit_p(X_(d, ["X1", "X2"]), d.A1)
    p2 = _p2(d, k)
    rule = (d.L1 < k["c"]).to_numpy().astype(float)
    a1, a2, y = d.A1.to_numpy(), d.A2.to_numpy(), d.Y.to_numpy()
    on_g = (a1 == 1) & (a2 == rule)
    w_g = 1 / (p1 * np.clip(np.where(rule == 1, p2, 1 - p2), 1e-4, None))
    on_0 = (a1 == 0) & (a2 == 0)
    w_0 = 1 / ((1 - p1) * np.clip(1 - p2, 1e-4, None))
    return _wmean(y[on_g], w_g[on_g]) - _wmean(y[on_0], w_0[on_0])


def e_s48(d, k, est):
    """Arm 1: keep adherers, weight by 1 / P(adhere | X, L1). Arm 0: everyone."""
    s = d[d.R == 1]
    ok = (s.A2 == (s.L1 < k["c"])).to_numpy().astype(float)
    p = logit_p(X_(s, ["X1", "X2", "L1"]), ok)
    return _wmean(s.Y.to_numpy()[ok == 1], 1 / p[ok == 1]) - float(d.loc[d.R == 0, "Y"].mean())


EST = {"S4": e_s4, "S45": e_s45, "S48": e_s48}


def runnable(k, code):
    return code in ("S4", "S45") or (code == "S48" and k["mode"] == "adhere")


def estimate(code, d, k, estimand):
    return float(EST[code](d, k, estimand))


def diagnostics(d, k):
    low = d.L1 < k["c"]
    return {"P(A1=1)": round(float(d.A1.mean()), 3),
            "P(A2=1 | A1=1, L1 below threshold)": round(float(d.loc[(d.A1 == 1) & low, "A2"].mean()), 3),
            "P(A2=1 | A1=1, L1 above threshold)": round(float(d.loc[(d.A1 == 1) & ~low, "A2"].mean()), 3),
            "P(A2=1 | A1=0)": round(float(d.loc[d.A1 == 0, "A2"].mean()), 3)}


def assess(k):
    here = ("Treatment is given in two stages, and the second stage responds to an intermediate measurement that the "
            "first stage changes.")
    out = {c: lacks(c, here) for c in POINT_STRATEGIES if c not in EST and c != "S7"}
    v = {c: [] for c in list(EST) + ["S7"]}
    mode = k["mode"]
    v["S7"].append(viol("S7.3", "{L1} is changed by {A1} and also drives {A2}. A single adjustment set must either "
                                "adjust for it (blocking part of the stage-1 effect) or leave it out (leaving stage 2 "
                                "confounded); and the rule itself depends on {L1}.",
                        f"L1 = {k['l_a']}·A1 + {k['l_u']}·U + … ;  A2 depends on L1", l_a=k["l_a"], l_u=k["l_u"]))
    if mode == "obs":
        v["S4"].append(viol("S4.2", "Neither stage was randomized: {A1} depends on {X1}, and {A2} was given more often "
                                    "when {L1} was low.", "A1 = 1{a1_x·X1 + … > 0};  A2 = 1{… − a2_l·L1 + … > 0}",
                            mode=mode, a2_l=k["a2_l"]))
        v["S48"].append(viol("S48.2", "No strategy was assigned at random; both stages were chosen by the people "
                                      "involved.", "no randomized arm", mode=mode))
        for stage, kn in ((1, "a1_u"), (2, "a2_u")):
            if k[kn] != 0:
                v["S45"].append(viol("S45.2", f"At stage {stage}, {{U}}, which was not recorded, affects who is treated, and it "
                                              "also affects {Y}.", f"A{stage} index += {k[kn]}·U ;  Y += {k['bu']}·U",
                                     **{kn: k[kn]}, bu=k["bu"]))
    if mode == "adhere":
        v["S4"].append(viol("S4.3", "Units assigned to the strategy did not all follow it at stage 2; whether they did "
                                    "depends on {L1}.", f"follows = 1{{1 − {k['c_l']}·(L1 − c) + … > 0}}", "data",
                            c_l=k["c_l"]))
        if k["c_u"] != 0:
            for c, aid in (("S48", "S48.3"), ("S45", "S45.2")):
                v[c].append(viol(aid, "Whether a unit followed the assigned strategy at stage 2 depends on "
                                      "{U}, which was not recorded and also affects {Y}.",
                                 f"follows index += {k['c_u']}·U ;  Y += {k['bu']}·U", c_u=k["c_u"], bu=k["bu"]))
    return finish(v, out)


def _t(needs, allowed=None):
    return dict(estimands=["DTR"], needs=needs, menus={}, protect=set(), allowed=allowed or {}, n=N)


TARGETS = {
    "S4": _t(lambda k, J: k.update(mode="smart"),
             {"S45": "Randomizing each stage implies sequential exchangeability.",
              "S48": "With full compliance, adherence is perfect and randomization holds."}),
    "S45": _t(lambda k, J: k.update(mode="obs")),
    "S48": _t(lambda k, J: k.update(mode="adhere"),
              {"S45": "A randomized arm plus adherence that depends only on recorded history makes both stages "
                      "unconfounded given the recorded history."}),
}


def configure(codes, J, rep):
    k = defaults(J)
    for c in ("S45", "S48", "S4"):  # the most restrictive design wins when several strategies must hold
        if c in codes:
            TARGETS[c]["needs"](k, J)
    return k, {"design": k["mode"]}


def equations(k):
    g = lambda x: f"{k[x]:g}"
    a1 = {"smart": "A1 ~ Bernoulli(0.5)", "adhere": "R ~ Bernoulli(0.5)  (assigned arm);  A1 = R",
          "obs": f"A1 = 1{{{g('a1_x')}·X1 + {g('a1_u')}·U + logistic > 0}}"}[k["mode"]]
    a2 = {"smart": "A2 ~ Bernoulli(0.5)",
          "adhere": f"follows = 1{{1 − {g('c_l')}·(L1 − c) + 0.4·X1 + {g('c_u')}·U + logistic > 0}};  "
                    "A2 = rule if R = 1 and follows;  1 − rule if R = 1 and not follows;  0 if R = 0",
          "obs": f"A2 = 1{{0.2 − {g('a2_l')}·(L1 − c) + 0.5·A1 + 0.3·X1 + {g('a2_u')}·U + logistic > 0}}"}[k["mode"]]
    return ["[hidden] U ~ N(0,1)", "X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)", a1,
            f"L1 = 0.5·X1 + {g('l_a')}·A1 + {g('l_u')}·U + N(0,1)", f"rule = 1{{L1 < c}},  c = {g('c')}", a2,
            f"Y = X1 + 0.5·X2 + {g('bu')}·U + {g('th1')}·A1 + {g('th2')}·A2 − {g('th2l')}·A2·(L1 − c) + {g('g_l')}·L1 + εy",
            "estimand: E[Y(A1 = 1, A2 = rule)] − E[Y(A1 = 0, A2 = 0)]"]


def describe(k):
    s = ["{X1} and {X2} were recorded at enrolment.",
         "Treatment had two stages: {A1} at the start, then {L1} was measured, then {A2}."]
    s.append({"smart": "At each stage the treatment was assigned by lottery with probability one half.",
              "adhere": "Units were assigned by lottery ({R}) either to a strategy (give {A1}; then give {A2} only if "
                        "{L1} is below {L1=%g}) or to no treatment at either stage. Staff could depart from the "
                        "strategy at stage 2 based on how the unit was doing." % k["c"],
              "obs": "Both stages were decided by the units and the staff working with them, based on {X1}, {X2} "
                     "and, at stage 2, on {L1}."}[k["mode"]])
    return s


def question(k, estimand):
    return ("What would be the average {Y:lab} if every {unit} had \"{A1:lab}\" and then had \"{A2:lab}\" only when "
            "{L1:lab} was below {L1=%g}, compared with no {unit} ever having either?" % k["c"])

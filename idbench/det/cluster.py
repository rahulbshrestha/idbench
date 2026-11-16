"""Archetype CLUSTER: units live in clusters and an untreated unit's outcome depends on how many of the other
members of its cluster are treated.

    cluster   cluster id            V      cluster-level covariate        SAT   assigned coverage (two-stage design only)
    X1        unit covariate        T      unit treatment                 EXPO  share of the other members treated
    Y         outcome

Estimand (SPILLOVER): for an untreated unit, E[Y(coverage = hi)] - E[Y(coverage = lo)].
Strategies: S6 (two-stage randomization), S11 (exposure mapping). Every other strategy assumes no interference.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from .common import POINT_STRATEGIES, X_, coef, finish, interference_id, sig, viol

NAME = "cluster"
N = 300          # clusters
M = 20           # units per cluster
CLUSTER = "cluster"
HIDDEN = []


def defaults(J) -> dict:
    return dict(mode="network", sp=J(1.2), sp_t=J(0.4), tau=J(1.0), v_y=J(0.8), v_t=J(1.0), lo=0.2, hi=0.7)


def simulate(k, n, seed):
    rng = np.random.default_rng([seed, 6])
    V, ce = rng.standard_normal(n), 0.5 * rng.standard_normal(n)
    sat = np.where(rng.random(n) < 0.5, k["hi"], k["lo"])
    p = sat if k["mode"] == "twostage" else np.clip(sig(-0.2 + k["v_t"] * V), 0.08, 0.92)
    cl = np.repeat(np.arange(n), M)
    T = (rng.random(n * M) < p[cl]).astype(float)
    tot = np.bincount(cl, T)
    expo = np.round((tot[cl] - T) / (M - 1), 3)
    X1 = rng.standard_normal(n * M)
    Y = (X1 + k["v_y"] * V[cl] + ce[cl] + k["tau"] * T + np.where(T == 1, k["sp_t"], k["sp"]) * expo
         + rng.standard_normal(n * M))
    return dict(cluster=cl.astype(float), V=np.round(V[cl], 2), SAT=sat[cl], X1=X1, T=T, EXPO=expo, Y=Y)


def observed(k):
    return ["cluster", "V"] + (["SAT"] if k["mode"] == "twostage" else []) + ["X1", "T", "EXPO", "Y"]


def data(k, n, seed):
    v = simulate(k, n, seed)
    return pd.DataFrame({c: v[c] for c in observed(k)})


def truth(k, estimand, n=None, seed=1):
    """An untreated unit's outcome is linear in the share of other members treated, so the contrast is exact."""
    return float(k["sp"] * (k["hi"] - k["lo"]))


def e_s6(d, k, est):
    u = d[d["T"] == 0]
    if "SAT" in d:
        return float(u.loc[u.SAT == k["hi"], "Y"].mean() - u.loc[u.SAT == k["lo"], "Y"].mean())
    cov = d.groupby("cluster")["T"].transform("mean")  # no assigned coverage: use realized coverage, unadjusted
    return float(coef(u.assign(COV=cov[u.index]), "Y", ["COV"], "COV") * (k["hi"] - k["lo"]))


def e_s11(d, k, est):
    u = d[d["T"] == 0]
    return float(coef(u, "Y", ["EXPO", "X1", "V"], "EXPO") * (k["hi"] - k["lo"]))


def e_naive(d, k, est):
    """What a no-interference analysis reports: the treated-untreated contrast, which is not the spillover effect."""
    return float(d.loc[d["T"] == 1, "Y"].mean() - d.loc[d["T"] == 0, "Y"].mean())


EST = {"S6": e_s6, "S11": e_s11, "S1": e_naive}


def runnable(k, code):
    return code in EST


def estimate(code, d, k, estimand):
    return float(EST[code](d, k, estimand))


def diagnostics(d, k):
    cov = d.groupby("cluster")["T"].mean()
    u = d[d["T"] == 0]
    return {"cluster coverage: min / median / max": [round(float(x), 2) for x in (cov.min(), cov.median(), cov.max())],
            "corr(cluster coverage, V)": round(float(np.corrcoef(cov, d.groupby("cluster")["V"].first())[0, 1]), 3),
            "slope of Y on EXPO among untreated units": round(coef(u, "Y", ["EXPO"], "EXPO"), 3)}


def assess(k):
    v = {"S6": [], "S11": []}
    out = {}
    if k["mode"] != "twostage":
        v["S6"].append(viol("S6.2", "Coverage was not randomized across clusters: clusters with higher {V} treated "
                                    "more of their members, and {V} also raises {Y}.",
                            f"P(T=1) = σ(−0.2 + {k['v_t']}·V) ;  Y += {k['v_y']}·V", v_t=k["v_t"], v_y=k["v_y"]))
    for c in POINT_STRATEGIES:
        if c in v:
            continue
        v[c] = [viol(interference_id(c), "An untreated unit's {Y} rises with the share of the other members of its "
                                         "{cluster} who are treated, so one unit's treatment changes other units' "
                                         "outcomes.", f"Y += {k['sp']}·EXPO for untreated units, {k['sp_t']}·EXPO for "
                                                      "treated units", sp=k["sp"], sp_t=k["sp_t"])]
    return finish(v, out)


def _t(needs, allowed=None):
    return dict(estimands=["SPILLOVER"], needs=needs, menus={}, protect=set(), allowed=allowed or {}, n=N)


TARGETS = {
    "S6": _t(lambda k, J: k.update(mode="twostage"),
             {"S11": "Treatment is randomized and spillovers work through the share of treated members, so the "
                     "exposure mapping is correct and exposure is unconfounded."}),
    "S11": _t(lambda k, J: k.update(mode="network")),
}


def configure(codes, J, rep):
    k = defaults(J)
    for c in ("S11", "S6"):
        if c in codes:
            TARGETS[c]["needs"](k, J)
    return k, {"design": k["mode"]}


def equations(k):
    g = lambda x: f"{k[x]:g}"
    p = (f"SAT ~ Uniform{{{g('lo')}, {g('hi')}}} per cluster;  T ~ Bernoulli(SAT)" if k["mode"] == "twostage"
         else f"T ~ Bernoulli(clip(σ(−0.2 + {g('v_t')}·V), 0.08, 0.92))")
    return [f"{N} clusters of {M} units", "V ~ N(0,1) per cluster   c ~ N(0, 0.5²) per cluster [hidden]   X1 ~ N(0,1)",
            p, "EXPO = share of the other 19 members with T = 1",
            f"Y = X1 + {g('v_y')}·V + c + {g('tau')}·T + ({g('sp')} if T = 0 else {g('sp_t')})·EXPO + N(0,1)",
            f"estimand: E[Y(T = 0, EXPO = {g('hi')})] − E[Y(T = 0, EXPO = {g('lo')})] = {g('sp')}·({g('hi')} − {g('lo')})"]


def describe(k):
    s = [f"There are {N} {{cluster}}s with {M} {{units}} each. {{V}} describes the {{cluster}}; {{X1}} describes the "
         "{unit}.", "{EXPO} is the share of the other members of the unit's {cluster} who received {T}."]
    s.append("Each {cluster} was assigned by lottery a coverage level ({SAT}) of %g or %g; within the {cluster}, "
             "each {unit} received {T} by lottery with that probability." % (k["lo"], k["hi"])
             if k["mode"] == "twostage" else
             "Each {unit} received {T} by lottery; the lottery odds were set {cluster} by {cluster} by the program.")
    return s


def question(k, estimand):
    return ("For a {unit} that does not itself get the treatment ({T:q}), what is the average change in {Y:lab} if "
            "the share of the other members of its {cluster} receiving it rises from %g to %g?" % (k["lo"], k["hi"]))

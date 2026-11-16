"""Archetype DOSE: one row per unit, a dose with many levels, one earlier outcome measurement.

    X1 X2 X3   baseline covariates      Z      continuous encouragement (instrument candidate)
    D          dose                     Ypre   earlier outcome          Y   outcome
    hidden: U

Estimand: E[Y(d_hi)] - E[Y(d_lo)].  Strategies: S2 (randomized dose), S7 (backdoor), S23 (nonparametric IV),
S38 (continuous DiD).
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from .common import POINT_STRATEGIES, X_, coef, finish, lacks, ols, rotate, tsls, viol

NAME = "dose"
N = 8000
CLUSTER = None
HIDDEN = ["U"]
COV = ["X1", "X2", "X3", "Z"]


def defaults(J) -> dict:
    return dict(d_mode="index", d_x=J(0.5), d_u=J(0.8), d_z=J(1.6), z_u=0.0, y_z=0.0,
                b1=J(1.2), b2=J(-0.15), bu=J(1.0), tau_u=0.0, utrend=0.0, ant=0.0, rho=0.6,
                g_u=J(0.8), d_lo=1.0, d_hi=3.0)


IV_MENU = {"excl": lambda k, J: k.update(y_z=J(0.8)), "conf": lambda k, J: k.update(z_u=J(0.5)),
           "weak": lambda k, J: k.update(d_z=0.0), "none": lambda k, J: None}
DID_MENU = {"trend": lambda k, J: k.update(utrend=J(0.6)), "ant": lambda k, J: k.update(ant=J(0.3)),
            "select": lambda k, J: k.update(tau_u=J(0.3)), "none": lambda k, J: None}


def simulate(k, n, seed, do=None):
    do = do or {}
    rng = np.random.default_rng([seed, 23])
    e = {a: rng.standard_normal(n) for a in ("U", "X1", "X3", "d", "y", "pre")}
    u = {a: rng.random(n) for a in ("x2", "z", "lvl", "g")}
    U, X1, X2, X3 = e["U"], e["X1"], (u["x2"] < 0.45).astype(float), e["X3"]
    Z = np.round(2 * u["z"] - 1 + k["z_u"] * U, 3)
    raw = 2.0 + k["d_x"] * X1 + k["d_u"] * U + k["d_z"] * Z + 0.7 * e["d"]
    if k["d_mode"] == "random":
        D = np.floor(u["lvl"] * 5)
    elif k["d_mode"] == "did":  # a share of units gets no dose at all; the rest choose a positive dose
        G = k["g_u"] * U + np.log(u["g"] / (1 - u["g"])) + 0.4 > 0
        D = np.where(G, np.clip(np.round(raw, 1), 0.5, None), 0.0)
    else:
        D = np.round(raw, 2)
    if "D" in do:
        D = np.full(n, float(do["D"]))
    Y = (X1 + 0.6 * X2 + 0.4 * X3 + k["bu"] * U + k["b1"] * D + k["b2"] * D ** 2 + k["tau_u"] * U * D
         + k["y_z"] * Z + e["y"])
    Ypre = (X1 + 0.6 * X2 + (k["bu"] - k["utrend"]) * U + k["ant"] * D + k["rho"] * e["y"]
            + np.sqrt(1 - k["rho"] ** 2) * e["pre"])
    return dict(U=U, X1=X1, X2=X2, X3=X3, Z=Z, D=D, Ypre=Ypre, Y=Y)


def observed(k):
    return ["X1", "X2", "X3", "Z", "D", "Ypre", "Y"]


def data(k, n, seed):
    v = simulate(k, n, seed)
    return pd.DataFrame({c: v[c] for c in observed(k)})


def truth(k, estimand, n=400_000, seed=1):
    return float((simulate(k, n, seed, {"D": k["d_hi"]})["Y"] - simulate(k, n, seed, {"D": k["d_lo"]})["Y"]).mean())


def _contrast(k, b1, b2):
    return float(b1 * (k["d_hi"] - k["d_lo"]) + b2 * (k["d_hi"] ** 2 - k["d_lo"] ** 2))


def e_s2(d, k, est):
    if k["d_mode"] == "random":
        return float(d.loc[d.D == k["d_hi"], "Y"].mean() - d.loc[d.D == k["d_lo"], "Y"].mean())
    return _contrast(k, *coef(d.assign(D2=d.D ** 2), "Y", ["D", "D2"], ["D", "D2"]))


def e_s7(d, k, est):
    return _contrast(k, *coef(d.assign(D2=d.D ** 2), "Y", ["D", "D2"] + COV, ["D", "D2"]))


def e_s23(d, k, est):
    s = d.assign(D2=d.D ** 2, Zsq=d.Z ** 2, ZX=d.Z * d.X1)
    b = tsls(s.Y, X_(s, ["D", "D2"], False), X_(s, ["X1", "X2", "X3"]), X_(s, ["Z", "Zsq", "ZX"], False))
    return _contrast(k, b[0], b[1])


def e_s38(d, k, est):
    s = d.assign(D2=d.D ** 2, DY=d.Y - d.Ypre)
    return _contrast(k, *coef(s, "DY", ["D", "D2"] + COV, ["D", "D2"]))


EST = {"S2": e_s2, "S7": e_s7, "S23": e_s23, "S38": e_s38}


def runnable(k, code):
    return code in EST


def estimate(code, d, k, estimand):
    return float(EST[code](d, k, estimand))


def diagnostics(d, k):
    r = np.corrcoef(d.Z, d.D)[0, 1]
    return {"first_stage_F (Z on D)": round(float(r * r * (len(d) - 2) / (1 - r * r)), 1),
            "share of units with zero dose": round(float((d.D == 0).mean()), 3),
            "distinct dose values": int(d.D.nunique())}


def assess(k):
    here = "The treatment is a dose with many levels, recorded once per unit."
    out = {c: lacks(c, here) for c in POINT_STRATEGIES if c not in EST}
    v = {c: [] for c in EST}
    mode = k["d_mode"]
    rand = mode == "random"
    dep_u = not rand and (k["d_u"] != 0 or (mode == "did" and k["g_u"] != 0))
    chosen = "{D} was chosen by the people involved; it depends on {X1}, {Z}" + (" and {U}, which was not recorded" if dep_u else "")
    if not rand:
        v["S2"].append(viol("S2.2", f"The dose was not randomized: {chosen}.",
                            "D = 2 + d_x·X1 + d_u·U + d_z·Z + noise", d_mode=mode, d_u=k["d_u"]))
    if dep_u:
        v["S7"].append(viol("S7.2", "{U}, which was not recorded, raises both {D} and {Y}.",
                            f"D += {k['d_u']}·U ;  Y += {k['bu']}·U", d_u=k["d_u"], bu=k["bu"]))
    if rand or k["d_z"] == 0:
        v["S23"].append(viol("S23.1", "{Z} does not change {D}" + (": the dose was assigned at random." if rand else "."),
                             "no Z term in the dose equation", "data", d_z=k["d_z"], d_mode=mode))
    if k["z_u"] != 0:
        v["S23"].append(viol("S23.2", "{Z} was not handed out at random: it is higher for units where {U}, which was not recorded, "
                                      "is higher, and {U} also raises {Y}.", f"Z = Uniform(−1,1) + {k['z_u']}·U",
                             z_u=k["z_u"]))
    if k["y_z"] != 0:
        v["S23"].append(viol("S23.3", "{Z} changes {Y} directly, at any dose.", f"Y += {k['y_z']}·Z", y_z=k["y_z"]))
    if k["tau_u"] != 0 and dep_u:
        v["S23"].append(viol("S23.5", "{U}, which was not recorded, changes how much each unit of {D} is worth, so it does not "
                                      "enter the outcome additively.", f"Y += {k['tau_u']}·U·D", tau_u=k["tau_u"]))
        v["S38"].append(viol("S38.4", "Units that gain more per unit of {D} (those where {U}, which was not recorded, is higher) choose "
                                      "higher doses.", f"Y += {k['tau_u']}·U·D ;  D += {k['d_u']}·U", tau_u=k["tau_u"]))
    if mode == "index":
        v["S38"].append(viol("S38.1", "Every unit received a positive dose; no group stayed untreated.",
                             "D > 0 for all units", "data", d_mode=mode))
    if dep_u and k["utrend"] != 0:
        v["S38"].append(viol("S38.3", "{U}, which was not recorded, matters more for {Y} than it did for {Ypre}, and units where "
                                      "{U} is higher take higher doses: high-dose units were on a steeper path anyway.",
                             f"Ypre uses ({k['bu']} − {k['utrend']})·U ;  Y uses {k['bu']}·U", utrend=k["utrend"]))
    if k["ant"] != 0:
        v["S38"].append(viol("S38.5", "{Ypre} was measured after doses were known, and units had already responded.",
                             f"Ypre += {k['ant']}·D", ant=k["ant"]))
    return finish(v, out)


def _t(needs, menus=None, protect=(), allowed=None):
    return dict(estimands=["DOSE_RESPONSE"], needs=needs, menus=menus or {}, protect=set(protect),
                allowed=allowed or {}, n=N)


TARGETS = {
    "S2": _t(lambda k, J: k.update(d_mode="random"), {"iv": ["none"], "did": ["ant"]},
             allowed={"S7": "Randomization implies conditional exchangeability, so backdoor adjustment holds too."}),
    "S7": _t(lambda k, J: k.update(d_u=0.0, g_u=0.0), {"iv": ["excl", "weak"], "did": ["ant"]}),
    "S23": _t(lambda k, J: None, {"did": ["trend", "ant"]}, ["iv"]),
    "S38": _t(lambda k, J: k.update(d_mode="did"), protect=["did"]),
}


def configure(codes, J, rep):
    k = defaults(J)
    menus, protect = {}, set()
    for c in codes:
        t = TARGETS[c]
        t["needs"](k, J)
        protect |= t["protect"]
        for fam, opts in t["menus"].items():
            menus[fam] = [o for o in menus.get(fam, opts) if o in opts] or ["none"]
    chosen = {}
    for i, (fam, menu, full) in enumerate((("iv", IV_MENU, ["excl", "conf", "weak"]),
                                           ("did", DID_MENU, ["trend", "ant", "select"]))):
        if fam in protect:
            chosen[fam] = "protected"
            continue
        chosen[fam] = rotate(menus.get(fam, full), rep, shift=i)
        menu[chosen[fam]](k, J)
    return k, chosen


def equations(k):
    g = lambda x: f"{k[x]:g}"
    raw = f"2 + {g('d_x')}·X1 + {g('d_u')}·U + {g('d_z')}·Z + N(0, 0.7²)"
    d_eq = {"random": "D ~ Uniform{0, 1, 2, 3, 4}  (assigned at random)", "index": f"D = {raw}",
            "did": f"G = 1{{0.4 + {g('g_u')}·U + logistic > 0}};  D = max({raw}, 0.5) if G = 1, else 0"}[k["d_mode"]]
    return ["[hidden] U ~ N(0,1)", "X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)",
            f"Z = Uniform(−1, 1) + {g('z_u')}·U", d_eq,
            f"Y = X1 + 0.6·X2 + 0.4·X3 + {g('bu')}·U + {g('b1')}·D + {g('b2')}·D² + {g('tau_u')}·U·D + {g('y_z')}·Z + εy",
            f"Ypre = X1 + 0.6·X2 + ({g('bu')} − {g('utrend')})·U + {g('ant')}·D + {g('rho')}·εy + √(1 − {g('rho')}²)·εpre",
            f"estimand: E[Y(D = {g('d_hi')})] − E[Y(D = {g('d_lo')})]"]


def describe(k):
    s = ["{X1}, {X2} and {X3} were recorded at enrolment.",
         "{Z} measures how easy it was for the unit to obtain a high {D}; it varies continuously across units."]
    s.append({"random": "{D} was assigned by lottery to one of five equally spaced levels from {D=0} to {D=4}.",
              "index": "{D} was chosen by the units and the staff working with them, taking account of {X1} and {Z}.",
              "did": "Some units received no {D} at all. The others chose their {D}, taking account of {X1} and {Z}."
              }[k["d_mode"]])
    s.append("{Ypre} is the same outcome as {Y}, measured once earlier; " +
             ("doses were already known when it was measured." if k["ant"] else "it was measured before any {D}."))
    return s


def question(k, estimand):
    return ("Comparing two points on the dose-response curve of {D:q}: what is the average {Y:lab} if {D:q} were set "
            "to {D=%g} for every {unit}, minus the average if it were set to {D=%g}?" % (k["d_hi"], k["d_lo"]))

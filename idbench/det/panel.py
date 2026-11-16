"""Archetype PANEL: units observed over many periods (long format: unit, period, D, Y).

Untreated outcomes follow  Y_it(0) = a_i + delta_t + lam_i·F_t + e_it  (or unit-specific linear trends in the
interrupted-series design). Estimand (ATT): the average effect over the treated unit-periods in the released data.

Designs and the strategy each is built for:
    staggered   300 units, 8 periods, adoption in period 4 or 6 or never      S35 staggered DiD
    sc          1 treated unit inside the donor range                        S41 synthetic control
    factor      1 treated unit whose factor loading is outside the donors'    S42 factor model
    sdid        1 treated unit with a level outside the donors'               S43 synthetic DiD
    its         every unit treated on the same date                           S44 interrupted time series
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from .common import MASTER_SEED, POINT_STRATEGIES, finish, lacks, ols, simplex_weights, viol

NAME = "panel"
N = 0            # the design fixes the size
CLUSTER = "unit"
REALIZED = True  # the truth is the realized effect in the released draw
HIDDEN = []
J_DON, T0, T1 = 40, 20, 6


def defaults(J) -> dict:
    return dict(mode="sc", tau=J(2.0), growth=J(0.08), shock=J(1.0), f_slope=J(0.15), noise=0.15,
                lam_gap=J(0.6), a_gap=J(2.5), drift=0.0)


def simulate(k, n, seed):
    """Returns wide arrays: Y (units x periods), D, TAU; unit 0 is the treated unit in single-unit designs."""
    rng = np.random.default_rng([seed, 41])
    mode = k["mode"]
    if mode == "staggered":
        nu, nt = 300, 8
        a = rng.standard_normal(nu)
        g = np.where(a > 0.6, 4, np.where(a > 0.0, 6, 99))               # adoption follows the unit's level
        delta = np.cumsum(0.4 * rng.standard_normal(nt)) + k["shock"] * (np.arange(nt) >= 4)
        t = np.arange(1, nt + 1)
        Y0 = a[:, None] + delta[None, :] + k["drift"] * (g[:, None] < 99) * t[None, :] + 0.5 * rng.standard_normal((nu, nt))
        D = (t[None, :] >= g[:, None]).astype(float)
        TAU = k["tau"] * np.where(g[:, None] == 4, 1.5, 1.0) * (1 + 3 * k["growth"] * (t[None, :] - g[:, None]))
        return dict(Y=Y0 + D * TAU, D=D, TAU=TAU, g=g)
    nt = T0 + T1
    t = np.arange(1, nt + 1)
    a = rng.standard_normal(J_DON + 1)
    lam = rng.uniform(0.5, 1.5, J_DON + 1)
    F = k["f_slope"] * t + np.cumsum(0.15 * rng.standard_normal(nt))
    delta = np.cumsum(0.2 * rng.standard_normal(nt)) + k["shock"] * (t > T0)
    post = (t > T0).astype(float)
    TAU = np.tile(k["tau"] * (1 + k["growth"] * (t - T0)), (J_DON + 1, 1))
    if mode == "its":
        b = rng.uniform(0.05, 0.25, J_DON + 1)
        Y0 = a[:, None] + b[:, None] * t[None, :] + 0.3 * rng.standard_normal((J_DON + 1, nt))
        D = np.tile(post, (J_DON + 1, 1))
        return dict(Y=Y0 + D * TAU, D=D, TAU=TAU)
    a[0], lam[0] = np.quantile(a[1:], 0.65), np.quantile(lam[1:], 0.8)
    if mode == "factor":
        lam[0] = lam[1:].max() + k["lam_gap"]
    if mode == "sdid":
        a[0] = a[1:].max() + k["a_gap"]
    Y0 = a[:, None] + delta[None, :] + lam[:, None] * F[None, :] + k["noise"] * rng.standard_normal((J_DON + 1, nt))
    D = np.zeros((J_DON + 1, nt))
    D[0] = post
    return dict(Y=Y0 + D * TAU, D=D, TAU=TAU)


def observed(k):
    return ["unit", "period", "D", "Y"]


def data(k, n, seed):
    v = simulate(k, n, seed)
    nu, nt = v["Y"].shape
    return pd.DataFrame({"unit": np.repeat(np.arange(1, nu + 1), nt).astype(float),
                         "period": np.tile(np.arange(1, nt + 1), nu).astype(float),
                         "D": v["D"].ravel(), "Y": v["Y"].ravel()})


def truth(k, estimand, n=None, seed=1):
    v = simulate(k, n, seed)
    return float(v["TAU"][v["D"] == 1].mean())


# ---------------------------------------------------------------------------------------------- estimators

def wide(d):
    Y = d.pivot(index="unit", columns="period", values="Y").to_numpy()
    D = d.pivot(index="unit", columns="period", values="D").to_numpy()
    return Y, D


def _single(Y, D):
    """Split a one-treated-unit panel: treated series, donor matrix, pre mask."""
    tr = D.max(axis=1) == 1
    pre = D[tr][0] == 0
    return Y[tr][0], Y[~tr], pre


def sc(y1, don, pre):
    w = simplex_weights(don[:, pre].T, y1[pre])
    return float((y1[~pre] - w @ don[:, ~pre]).mean())


def sdid(y1, don, pre):
    """Unit weights fitted on pre-period paths after removing each unit's pre-period mean (an intercept), then a
    difference-in-differences between the treated unit and the weighted donors."""
    c1, cd = y1[pre].mean(), don[:, pre].mean(axis=1)
    w = simplex_weights((don[:, pre] - cd[:, None]).T, y1[pre] - c1, ridge=1e-4)
    return float((y1[~pre].mean() - c1) - w @ (don[:, ~pre].mean(axis=1) - cd))


def factor(y1, don, pre, r=3):
    """Principal-components factor model: time factors from the donors, loadings from the treated pre-period."""
    F = np.linalg.svd(don, full_matrices=False)[2][:r].T
    return float((y1[~pre] - F[~pre] @ ols(F[pre], y1[pre])).mean())


def did(y1, don, pre):
    return float((y1[~pre].mean() - y1[pre].mean()) - (don[:, ~pre].mean() - don[:, pre].mean()))


def its(y1, don, pre):
    t = np.arange(len(y1), dtype=float)
    X = np.column_stack([np.ones(len(t)), t])
    return float((y1[~pre] - X[~pre] @ ols(X[pre], y1[pre])).mean())


SINGLE = {"S41": sc, "S42": factor, "S43": sdid, "S34": did, "S44": its}


def staggered_did(Y, D):
    """Callaway-Sant'Anna with never-treated controls: each cohort-period effect uses the period before adoption
    as the base; effects are averaged over treated unit-periods."""
    first = np.where(D.max(axis=1) == 1, D.argmax(axis=1), -1)
    never = first == -1
    tot, cnt = 0.0, 0
    for g in np.unique(first[~never]):
        m = first == g
        for t in range(g, Y.shape[1]):
            tot += m.sum() * ((Y[m, t] - Y[m, g - 1]).mean() - (Y[never, t] - Y[never, g - 1]).mean())
            cnt += m.sum()
    return float(tot / cnt)


def runnable(k, code):
    if k["mode"] == "staggered":
        return code in ("S35", "S44")
    if k["mode"] == "its":
        return code == "S44"
    return code in SINGLE


def _est(code, Y, D, k):
    if k["mode"] == "staggered":
        if code == "S35":
            return staggered_did(Y, D)
        tr = D.max(axis=1) == 1  # interrupted series on each treated unit, ignoring the untreated ones
        return float(np.mean([its(Y[i], None, D[i] == 0) for i in np.where(tr)[0]]))
    if k["mode"] == "its":
        return float(np.mean([its(Y[i], None, D[i] == 0) for i in range(len(Y))]))
    return SINGLE[code](*_single(Y, D))


def estimate(code, d, k, estimand):
    return _est(code, *wide(d), k)


def se(code, d, k, estimand, reps=120):
    """Staggered and interrupted-series designs: bootstrap over units. One treated unit: the spread of placebo
    estimates obtained by treating each donor as if it were the treated unit."""
    Y, D = wide(d)
    if k["mode"] in ("staggered", "its"):
        rng = np.random.default_rng([MASTER_SEED, 77])
        vals = []
        for _ in range(reps):
            i = rng.integers(len(Y), size=len(Y))
            vals.append(_est(code, Y[i], D[i], k))
        return float(np.std(vals, ddof=1))
    y1, don, pre = _single(Y, D)
    vals = [SINGLE[code](don[j], np.delete(don, j, axis=0), pre) for j in range(len(don))]
    return float(np.std(vals, ddof=1))


def diagnostics(d, k):
    Y, D = wide(d)
    out = {"units": int(Y.shape[0]), "periods": int(Y.shape[1]), "treated units": int((D.max(axis=1) == 1).sum())}
    if k["mode"] in ("sc", "factor", "sdid"):
        y1, don, pre = _single(Y, D)
        w = simplex_weights(don[:, pre].T, y1[pre])
        out["synthetic control pre-period RMSE"] = round(float(np.sqrt(np.mean((y1[pre] - w @ don[:, pre]) ** 2))), 3)
        out["treated pre-period mean vs donor range"] = [round(float(x), 2) for x in
                                                         (y1[pre].mean(), don[:, pre].mean(axis=1).min(),
                                                          don[:, pre].mean(axis=1).max())]
        gr = lambda y: float(y[pre][-5:].mean() - y[pre][:5].mean())
        out["treated pre-period growth vs donor range"] = [round(x, 2) for x in
                                                           (gr(y1), min(gr(y) for y in don), max(gr(y) for y in don))]
    return out


# ---------------------------------------------------------------------------------------------- assess

def assess(k):
    mode = k["mode"]
    here = {"staggered": "Units adopt the treatment at different dates and are followed for 8 periods.",
            "its": "Every unit is treated on the same date; there are no untreated units.",
            }.get(mode, "One aggregate unit is treated and the rest never are; each unit is one time series.")
    own = ["S34", "S35", "S41", "S42", "S43", "S44", "S1", "S7"]
    out = {c: lacks(c, here) for c in POINT_STRATEGIES if c not in own}
    v = {c: [] for c in own}
    v["S1"].append(viol("S1.2", "Treatment was not assigned at random; the treated {unit}s were chosen.",
                        "treatment follows unit characteristics", mode=mode))
    v["S7"].append(viol("S7.2", "What sets the treated {unit}s apart (their unrecorded level and their unrecorded "
                                "sensitivity to common conditions) is not a recorded covariate.",
                        "Y(0) = a_i + delta_t + lam_i·F_t + e ;  a_i, lam_i unrecorded", mode=mode))
    shock = viol("S44.3", "Something else changed for every {unit} at the date treatment began.",
                 f"delta_t += {k['shock']} from the first treated period on, for all units", shock=k["shock"])
    if mode == "its":
        for c in ("S34", "S35", "S41", "S42", "S43"):
            v.pop(c)
            out[c] = lacks(c, here)
        return finish(v, out)
    if k["shock"] != 0:
        v["S44"].append(shock)
    v["S44"].append(viol("S44.2", "Common conditions move irregularly from period to period, so a unit's own past "
                                  "trend does not predict its path.", "delta_t and F_t are random walks", "data"))
    if mode == "staggered":
        v["S41"].append(viol("S41.2", "Adoption followed the unit's level: every adopting {unit} has a higher "
                                      "baseline {Y} than every never-treated one, so the adopters lie outside the "
                                      "donor range.", "adopt if a_i > 0", "data"))
        if k["drift"] != 0:
            for c, aid in (("S35", "S35.2"), ("S34", "S34.2"), ("S43", "S43.2"), ("S42", "S42.2")):
                v[c].append(viol(aid, "Adopting {unit}s were on their own upward path before adopting.",
                                 f"Y(0) += {k['drift']}·t for adopters", drift=k["drift"]))
        return finish(v, out)
    v.pop("S35")
    out["S35"] = lacks("S35", here)
    v["S34"].append(viol("S34.2", "The treated {unit} responds more strongly than the average donor to a common "
                                  "factor that trends over time, so it would have pulled away from the donor average "
                                  "without treatment.", "lam_treated ≠ mean(lam_donors) ;  F_t trends", "data"))
    if mode == "factor":
        m = viol("S41.2", "The treated {unit}'s sensitivity to the common factor is larger than any donor's; no "
                          "weighted average of donors grows as fast.", f"lam_treated = max(lam_donors) + {k['lam_gap']}",
                 "data", lam_gap=k["lam_gap"])
        v["S41"] += [m, {**m, **viol("S41.1", m["mechanism"], m["scm_term"], "data")}]
        v["S43"].append({**m, **viol("S43.1", m["mechanism"], m["scm_term"], "data")})
    if mode == "sdid":
        m = viol("S41.2", "The treated {unit}'s level of {Y} is far above every donor's; no weighted average of "
                          "donors reaches it.", f"a_treated = max(a_donors) + {k['a_gap']}", "data", a_gap=k["a_gap"])
        v["S41"] += [m, {**m, **viol("S41.1", m["mechanism"], m["scm_term"], "data")}]
    return finish(v, out)


def _t(mode, allowed=None):
    return dict(estimands=["ATT"], needs=lambda k, J: k.update(mode=mode), menus={}, protect=set(),
                allowed=allowed or {}, n=N)


LOW_RANK = "Untreated outcomes follow a low-rank factor model here, which is all the factor-model strategy needs."
TARGETS = {
    "S35": _t("staggered", {"S34": "Any single cohort against the never-treated units is a valid two-group DiD.",
                            "S42": LOW_RANK, "S43": "Unit and time fixed effects are a special case of weighted "
                                                    "parallel trends."}),
    "S41": _t("sc", {"S42": LOW_RANK, "S43": "Donor weights that reproduce the treated unit also give parallel "
                                             "weighted trends."}),
    "S42": _t("factor"),
    "S43": _t("sdid", {"S42": LOW_RANK}),
    "S44": _t("its"),
}


def configure(codes, J, rep):
    k = defaults(J)
    TARGETS[codes[0]]["needs"](k, J)
    if k["mode"] == "its":
        k["shock"] = 0.0
    return k, {"design": k["mode"]}


def equations(k):
    g = lambda x: f"{k[x]:g}"
    if k["mode"] == "staggered":
        return ["300 units, periods 1–8", "a_i ~ N(0,1) [hidden];  adopt in period 4 if a_i > 0.6, in period 6 if "
                "0 < a_i ≤ 0.6, never otherwise", f"delta_t = random walk (sd 0.4) + {g('shock')}·1{{t ≥ 4}}",
                f"Y_it(0) = a_i + delta_t + {g('drift')}·t·adopter_i + N(0, 0.5²)",
                f"effect_it = {g('tau')} · (1.5 if cohort 4 else 1) · (1 + 3·{g('growth')}·(t − adoption period))",
                "Y_it = Y_it(0) + D_it·effect_it"]
    if k["mode"] == "its":
        return [f"{J_DON + 1} units, periods 1–{T0 + T1}; every unit is treated from period {T0 + 1}",
                "a_i ~ N(0,1), b_i ~ Uniform(0.05, 0.25) [hidden]", "Y_it(0) = a_i + b_i·t + N(0, 0.3²)",
                f"effect_it = {g('tau')} · (1 + {g('growth')}·(t − {T0}))", "Y_it = Y_it(0) + D_it·effect_it"]
    tr = {"sc": "a_1 = 65th percentile of donors' a;  lam_1 = 80th percentile of donors' lam",
          "factor": f"a_1 = 65th percentile of donors' a;  lam_1 = max(donors' lam) + {g('lam_gap')}",
          "sdid": f"a_1 = max(donors' a) + {g('a_gap')};  lam_1 = 80th percentile of donors' lam"}[k["mode"]]
    return [f"1 treated unit and {J_DON} donors, periods 1–{T0 + T1}; treatment starts in period {T0 + 1}",
            "donors: a_i ~ N(0,1), lam_i ~ Uniform(0.5, 1.5) [hidden]", "treated unit: " + tr,
            f"F_t = {g('f_slope')}·t + random walk (sd 0.15);  delta_t = random walk (sd 0.2) + {g('shock')}·1{{t > {T0}}}",
            f"Y_it(0) = a_i + delta_t + lam_i·F_t + N(0, {g('noise')}²)",
            f"effect_1t = {g('tau')} · (1 + {g('growth')}·(t − {T0}))", "Y_it = Y_it(0) + D_it·effect_it"]


def describe(k):
    m = k["mode"]
    if m == "staggered":
        return ["The data follow 300 {unit}s over 8 {period}s. Some {unit}s adopted {D} in {period} 4, some in "
                "{period} 6, and the rest never did; once adopted, {D} stayed in place."]
    if m == "its":
        return [f"The data follow {J_DON + 1} {{unit}}s over {T0 + T1} {{period}}s. Every {{unit}} adopted {{D}} at "
                f"the same time, from {{period}} {T0 + 1} on; there is no {{unit}} without it."]
    return [f"The data follow {J_DON + 1} {{unit}}s over {T0 + T1} {{period}}s. One {{unit}} adopted {{D}} from "
            f"{{period}} {T0 + 1} on; none of the other {J_DON} did."]


def question(k, estimand):
    return "What is the average effect of {D:q} on {Y:lab} over the {unit}-{period}s in which it was in place?"

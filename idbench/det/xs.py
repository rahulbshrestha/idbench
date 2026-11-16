"""Archetype XS: one row per unit, binary treatment, one earlier outcome measurement.

One parametric SCM covers 25 strategies. Every released column plays a fixed role:

    X1 X2 X3   baseline covariates            P1 P2   two noisy proxies of the hidden factor U
    Z          encouragement (IV candidate)   R       score with a cutoff at 0 (RDD candidate); E = 1{R >= 0}
    Z2         second encouragement (for M)   T       treatment
    L          intermediate covariate         M       mediator
    Ypre       earlier outcome                Y       outcome
    hidden: U (confounder), W (mediator-outcome confounder)

A world is this SCM with a dict of structural parameters ("knobs"). `assess(k)` reads the knobs and lists, for
every strategy, which catalog assumptions are false in that world. A target template switches off exactly the
violations its strategy needs to hold; every other family gets a violation from a fixed menu.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from .common import X_, absent, coef, first_stage_f, logit_p, ols, rotate, sig, tsls, viol, wquantile

NAME = "xs"
N = 6000
ID = "unit_id"
OBSERVED = ["X1", "X2", "X3", "P1", "P2", "R", "Z", "Z2", "T", "L", "M", "Ypre", "Y"]
HIDDEN = ["U", "W"]
POST = ["T", "L", "M", "Ypre", "Y"]  # masked where a sample has no treatment or outcome data


# ------------------------------------------------------------------------------------------------ knobs

def defaults(J) -> dict:
    """The baseline: an observational study in which only family-neutral violations are on.
    IV, RDD and DiD violations are added by `inject` from the menus."""
    return dict(
        t_mode="index", t0=J(-0.2), t_x=J(0.8), t_u=J(0.9), t_z=J(1.4), t_e=J(1.2), p=0.5,
        z_kind="binary", z_u=0.0, y_z=0.0, defier=0.0,
        manip=0.0, y_e=0.0, y_r=J(0.5), tau_r=0.0, flat_w=0.0, trend_r=0.0,
        bu=J(1.0), utrend=0.0, ant=0.0, rho=0.6,
        tau=J(1.0), tau_x2=J(0.6), tau_u=J(0.5), tau_rank=0.0, b_tm=0.0,
        m_mode="natural", m_t=J(0.8), b_m=J(0.5), m_u=0.0, m_w=J(0.7), y_w=J(0.7), y_w_pre=0.0,
        l_t=J(0.6), l_m=J(0.5), l_y=J(0.5), m_z2=0.0, y_z2=0.0,
        p_a=0.8, y_p1=J(0.4),
        trend_a=0.0, trend_b=0.0, trend_ab=0.0, g_up=0.0, g_level=0.0, g_trend=0.0,
        sample=None, s_x=0.0, y_binary=False, y_cut=1.2,
        q=0.75, m_ref=1.0, cate_pop="x2", late_pop="z",
    )


IV_MENU = {
    "excl": lambda k, J: k.update(y_z=J(0.6)),
    "conf": lambda k, J: k.update(z_u=J(1.0)),
    "weak": lambda k, J: k.update(t_z=0.0),
    "none": lambda k, J: None,
}
RD_MENU = {
    "other": lambda k, J: k.update(y_e=J(0.7)),
    "manip": lambda k, J: k.update(manip=J(0.7, 0.1)),
    "nojump": lambda k, J: k.update(t_e=0.0),
    "none": lambda k, J: None,
}
DID_MENU = {
    "trend": lambda k, J: k.update(utrend=J(0.6)),
    "ant": lambda k, J: k.update(ant=J(0.6)),
    "rtrend": lambda k, J: k.update(trend_r=J(0.5)),
    "none": lambda k, J: None,
}
MENUS = {"iv": IV_MENU, "rd": RD_MENU, "did": DID_MENU}
ALL = {"iv": ["excl", "conf", "weak"], "rd": ["other", "manip", "nojump"], "did": ["trend", "ant"]}


# ------------------------------------------------------------------------------------------------ SCM

def simulate(k: dict, n: int, seed: int, do: dict | None = None) -> dict:
    """Draw n units. `do` fixes variables (scalar or array); every unit keeps its exogenous noise, so runs with
    the same seed and different `do` give that unit's potential outcomes."""
    do = do or {}
    rng = np.random.default_rng([seed, 11])
    e = {a: rng.standard_normal(n) for a in ("U", "W", "X1", "X3", "p1", "p2", "r", "l", "m", "y", "pre")}
    u = {a: rng.random(n) for a in ("x2", "z", "z2", "t", "def", "a", "b", "g", "s", "man", "rnd")}
    v: dict[str, np.ndarray] = {}

    def put(name, val):
        if name in do:
            val = np.full(n, float(do[name])) if np.isscalar(do[name]) else np.asarray(do[name], float)
        v[name] = np.asarray(val, float)
        return v[name]

    U, W = put("U", e["U"]), put("W", e["W"])
    X1, X2, X3 = put("X1", e["X1"]), put("X2", u["x2"] < 0.45), put("X3", e["X3"])
    # story extras: recorded confounders C (drive T and Y, equally in both outcome periods) and noise covariates N
    xrng = np.random.default_rng([seed, 12])
    flags = set(k.get("binary_extras", []))

    def draw(name):  # yes/no extras are 0/1 with prevalence ~0.4; the others standard normal
        x = xrng.standard_normal(n)
        return (x > 0.25).astype(float) if name in flags else x
    C = [put(f"C{j + 1}", draw(f"C{j + 1}")) for j in range(len(k.get("c_t", [])))]
    for j in range(k.get("n_noise", 0)):
        put(f"N{j + 1}", draw(f"N{j + 1}"))
    k_noise = xrng.standard_normal(n)
    c_idx = sum((a * c for a, c in zip(k.get("c_t", []), C)), np.zeros(n))
    c_y = sum((b * c for b, c in zip(k.get("c_y", []), C)), np.zeros(n))
    # hard tier: nonlinear confounding (a squared term and an interaction), in treatment and in both outcome periods
    nl_t, nl_y = k.get("nl_t", 0.0), k.get("nl_y", 0.0)
    c_idx = c_idx + nl_t * (X1 ** 2 - 1)
    c_y = c_y + nl_y * (X1 ** 2 - 1) + nl_y * X3 * (X2 - 0.45)
    P1 = put("P1", k["p_a"] * U + 0.6 * e["p1"])
    put("P2", k["p_a"] * U + 0.6 * e["p2"])
    R = e["r"].copy()
    if k["manip"] > 0:  # units just below the cutoff with high U push their score just above it
        move = (R < 0) & (R > -0.4) & (U > 0) & (u["man"] < k["manip"])
        R[move] = -0.5 * R[move]
    R = put("R", np.round(R, 3))
    E = put("E", R >= 0)
    Z = put("Z", (u["z"] < sig(k["z_u"] * U)) if k["z_kind"] == "binary" else 2 * u["z"] - 1)
    Z2 = put("Z2", u["z2"] < 0.5)
    A, B, G = put("A", u["a"] < 0.5), put("B", u["b"] < 0.5), put("G", u["g"] < 0.5)
    S = put("S", u["s"] < sig(k["s_x"] * (X2 - 0.45) * 2))
    zc = Z - 0.5 if k["z_kind"] == "binary" else Z
    sgn = np.where(u["def"] < k["defier"], -1.0, 1.0)
    idx0 = (k["t0"] + k["t_x"] * (0.6 * X1 + (X2 - 0.45)) + k["t_u"] * U + k["t_e"] * (E - 0.5) + c_idx
            + np.log(u["t"] / (1 - u["t"])))
    idx = idx0 + k["t_z"] * sgn * zc
    rand = u["rnd"] < k["p"]
    mode = k["t_mode"]
    Tpre = put("Tpre", (idx0 - 1.0 > 0) if mode == "fuzzydid" else np.zeros(n))
    nat = {"random": rand, "index": idx > 0, "sharp": E == 1, "onesided": (Z == 1) & (idx0 > 0),
           "ddd": (A == 1) & (B == 1), "fuzzydid": idx0 - 1.0 + k["g_up"] * G > 0}[mode]
    if k["sample"] == "transport":
        nat = rand
    elif k["sample"] == "surrogate":
        nat = np.where(S == 1, rand, False)
    elif k["sample"] == "pn":
        nat = np.where(S == 1, rand, idx > 0)
    T = put("T", nat)

    def l_eq(t):
        return k["l_t"] * t + 0.5 * X1 + e["l"]

    def m_eq(t, l):
        if k["m_mode"] == "random":
            return e["m"]
        return k["m_t"] * t + 0.4 * X1 + k["m_u"] * U + k["m_w"] * W + k["l_m"] * l + k["m_z2"] * Z2 + e["m"]

    L = put("L", l_eq(T))
    M = put("M", m_eq(T, L))
    w = k["flat_w"]
    Rf = R - np.clip(R, -w, w) if w > 0 else R

    def core(l, m):
        return (X1 + 0.6 * X2 + 0.4 * X3 + k["bu"] * U + k["y_w"] * W + k["y_r"] * Rf + k["y_z"] * zc
                + k["y_e"] * E + k["y_p1"] * P1 + k["y_z2"] * Z2 + k["l_y"] * l + k["b_m"] * m + e["y"]
                + k["g_level"] * G + k["g_trend"] * G + k["trend_a"] * A + k["trend_b"] * B + k["trend_ab"] * A * B
                + c_y)

    L0 = L if "L" in do else l_eq(0.0)
    M0 = M if "M" in do else m_eq(0.0, L0)
    y_untreated = core(L0, M0)
    tau_i = (k["tau"] + k["tau_x2"] * X2 + k["tau_u"] * U + k["tau_r"] * Rf
             + k["tau_rank"] * (y_untreated - 0.27))
    v["tau_i"] = tau_i
    Ycont = core(L, M) + T * (tau_i + k["b_tm"] * M)
    put("Ypre", X1 + 0.6 * X2 + (k["bu"] - k["utrend"]) * U + k["y_w_pre"] * W + (k["y_r"] - k["trend_r"]) * Rf
        + k["g_level"] * G + k["ant"] * T + Tpre * tau_i + k["rho"] * e["y"]
        + np.sqrt(1 - k["rho"] ** 2) * e["pre"] + c_y)
    put("Y", (Ycont > k["y_cut"]) if k["y_binary"] else Ycont)
    if k.get("collider"):  # measured at follow-up: moved by treatment and by the outcome (a bad control)
        put("K", 0.6 * T + 0.5 * (Ycont - Ycont.mean()) / (Ycont.std() + 1e-9) + 0.8 * k_noise)
    return v


CLUSTER = None


def data(k: dict, n: int, seed: int) -> pd.DataFrame:
    return frame(k, simulate(k, n, seed))


def extras(k: dict) -> tuple[list[str], list[str]]:
    """Story extras: baseline columns (confounders C, noise N) and the post-treatment column K."""
    pre = [f"C{j + 1}" for j in range(len(k.get("c_t", [])))] + [f"N{j + 1}" for j in range(k.get("n_noise", 0))]
    return pre, (["K"] if k.get("collider") else [])


def observed(k: dict) -> list[str]:
    pre, post = extras(k)
    rel = set(k.get("released", OBSERVED)) | {"T", "Y"}
    cols = ["X1", "X2", "X3"] + pre + [c for c in OBSERVED[3:] if c in rel] + post
    cols = [c for c in cols if c != "Y"] + ["Y"]
    if k["t_mode"] == "ddd":
        cols += ["A", "B"]
    if k["t_mode"] == "fuzzydid":
        cols += ["G", "Tpre"]
    if k["sample"]:
        cols += ["S"]
    return cols


def frame(k: dict, v: dict) -> pd.DataFrame:
    """The canonical dataset (role names, raw scale) with the masking each sample design implies."""
    d = pd.DataFrame({c: v[c] for c in observed(k)})
    if k["sample"] == "transport":  # target population: covariates only
        d.loc[d.S == 0, [c for c in POST if c in d]] = np.nan
    if k["sample"] == "surrogate":  # trial: no long-term outcome; historical cohort: nobody treated
        d.loc[d.S == 1, "Y"] = np.nan
    if "R" in d:
        d["E"] = (d.R >= 0).astype(float)
    if k.get("nl_y") or k.get("nl_t"):  # internal features for our own verification estimators (never released)
        d["X1sq"] = d.X1 ** 2
        d["X3X2"] = d.X3 * d.X2
    return d


# ------------------------------------------------------------------------------------------------ truth

def truth(k: dict, estimand: str, n: int = 400_000, seed: int = 1) -> float:
    v = simulate(k, n, seed)
    y1, y0 = simulate(k, n, seed, {"T": 1})["Y"], simulate(k, n, seed, {"T": 0})["Y"]
    te = y1 - y0
    T, S = v["T"] == 1, v["S"]
    pop = np.ones(n, bool)
    if k["sample"] == "transport":
        pop = S == 0
    if estimand == "ATE":
        return float(te[pop].mean())
    if estimand == "ATT":
        return float(te[pop & T].mean()) if k["sample"] != "transport" else float(te[pop].mean())
    if estimand == "CATE":
        sub = {"x2": v["X2"] == 1, "cutoff": np.abs(v["R"]) < 0.03, "window": np.abs(v["R"]) < k["flat_w"]}
        return float(te[pop & sub[k["cate_pop"]]].mean())
    if estimand == "LATE":
        if k["late_pop"] == "z":
            c = simulate(k, n, seed, {"Z": 1})["T"] > simulate(k, n, seed, {"Z": 0})["T"]
        elif k["late_pop"] == "e":
            c = (simulate(k, n, seed, {"E": 1})["T"] > simulate(k, n, seed, {"E": 0})["T"]) & (np.abs(v["R"]) < 0.05)
        else:
            c = (v["G"] == 1) & T & (v["Tpre"] == 0)
        return float(te[c].mean())
    if estimand == "QTE":
        return float(np.quantile(y1, k["q"]) - np.quantile(y0, k["q"]))
    if estimand == "CDE":
        m = k["m_ref"]
        return float((simulate(k, n, seed, {"T": 1, "M": m})["Y"] - simulate(k, n, seed, {"T": 0, "M": m})["Y"]).mean())
    if estimand in ("NDE", "NIE"):
        m0 = simulate(k, n, seed, {"T": 0})["M"]
        y1m0 = simulate(k, n, seed, {"T": 1, "M": m0})["Y"]
        return float((y1m0 - y0).mean()) if estimand == "NDE" else float((y1 - y1m0).mean())
    if estimand == "PN":
        obs = (S == 0) & T & (v["Y"] == 1)
        return float((y0[obs] == 0).mean())
    raise ValueError(estimand)


# ------------------------------------------------------------------------------------------------ estimators

def cov(k: dict) -> list[str]:
    """Pre-treatment covariates. L counts only when treatment does not move it (l_t = 0)."""
    rel = k.get("released", OBSERVED)
    c = ["X1", "X2", "X3"] + extras(k)[0] + [x for x in ("Z", "R", "P1", "P2") if x in rel]
    c += ["X1sq", "X3X2"] if (k.get("nl_y") or k.get("nl_t")) else []
    c += [] if (k["t_mode"] == "sharp" or "R" not in rel) else ["E"]
    return c + (["L"] if k["l_t"] == 0 and "L" in rel else [])


def _agg(d, tau_hat, estimand, k):
    if estimand == "ATT":
        return float(tau_hat[d["T"].to_numpy() == 1].mean())
    if estimand == "CATE" and k["cate_pop"] == "x2":
        return float(tau_hat[d["X2"].to_numpy() == 1].mean())
    return float(tau_hat.mean())


def reg_impute(d, c, y="Y"):
    """Per-unit effect from separate linear outcome models in each arm."""
    X, t, yy = X_(d, c), d["T"].to_numpy() == 1, np.asarray(d[y] if isinstance(y, str) else y, float)
    return X @ ols(X[t], yy[t]) - X @ ols(X[~t], yy[~t])


def by_x2(fn, d, estimand, k, weights_from=None):
    """Run a constant-effect estimator inside each X2 stratum and average for the estimand."""
    th = {x: fn(d[d.X2 == x]) for x in (0, 1)}
    if estimand == "CATE":
        return th[1]
    ref = d if weights_from is None else weights_from
    wgt = ref.loc[ref["T"] == 1, "X2"].mean() if estimand == "ATT" and weights_from is None else ref["X2"].mean()
    return float((1 - wgt) * th[0] + wgt * th[1])


def wald(d, z="Z", y="Y"):
    a, b = d[d[z] == 1], d[d[z] == 0]
    return float((a[y].mean() - b[y].mean()) / (a["T"].mean() - b["T"].mean()))


def rd_jump(d, y, h=0.6):
    s = d[np.abs(d.R) < h]
    s = s.assign(ER=s.E * s.R)
    return coef(s, y, ["R", "E", "ER"], "E")


def ivqr(d, q):
    """Chernozhukov-Hansen moments for binary T and Z: P(Y <= q_T | Z = z) = q for z = 0, 1; grid search."""
    y, t, z = d["Y"].to_numpy(), d["T"].to_numpy() == 1, d["Z"].to_numpy() == 1
    grid = np.quantile(y, np.linspace(0.02, 0.98, 241))
    obj = 0.0
    for zz in (z, ~z):
        f1 = np.array([np.mean((y[zz] <= g) & t[zz]) for g in grid])
        f0 = np.array([np.mean((y[zz] <= g) & ~t[zz]) for g in grid])
        obj = obj + (f1[:, None] + f0[None, :] - q) ** 2
    i, j = np.unravel_index(np.argmin(obj), obj.shape)
    return float(grid[i] - grid[j])


def e_s1(d, k, est):
    if est == "CATE" and k["cate_pop"] == "x2":
        d = d[d.X2 == 1]
    a, b = d.loc[d["T"] == 1, "Y"], d.loc[d["T"] == 0, "Y"]
    if est == "QTE":
        return float(a.quantile(k["q"]) - b.quantile(k["q"]))
    return float(a.mean() - b.mean())


def e_s7(d, k, est):
    c = cov(k)
    if est == "QTE":
        p = logit_p(X_(d, c), d["T"])
        y, t = d["Y"].to_numpy(), d["T"].to_numpy() == 1
        return wquantile(y[t], 1 / p[t], k["q"]) - wquantile(y[~t], 1 / (1 - p[~t]), k["q"])
    return _agg(d, reg_impute(d, c), est, k)


def e_s14(d, k, est):
    c = cov(k)
    return coef(d, "M", ["T"] + c, "T") * coef(d, "Y", ["M", "T"] + c, "M")


def e_s15(d, k, est):
    exog = [x for x in cov(k) if x not in ("P1", "P2", "X2")]

    def one(s):
        # P2 is the outcome proxy, instrumented by P1; T and the covariates are exogenous. [P2, const, T, ...]
        return float(tsls(s["Y"], X_(s, ["P2"], False), X_(s, ["T"] + exog), X_(s, ["P1"], False))[2])

    return by_x2(one, d, est, k)


def e_iv(d, k, est):
    return wald(d)


def e_s19(d, k, est):
    if k["z_kind"] != "cont":
        return wald(d)
    return float(d.loc[d.Z > 0.8, "Y"].mean() - d.loc[d.Z < -0.8, "Y"].mean())


def e_s24(d, k, est):
    return ivqr(d, k["q"])


def e_s29(d, k, est):
    return rd_jump(d, "Y")


def e_s30(d, k, est):
    return rd_jump(d, "Y", 0.5) / rd_jump(d, "T", 0.5)


def e_s31(d, k, est):
    s = d[np.abs(d.R) < (k["flat_w"] or 0.15)]
    a, b = s[s.E == 1], s[s.E == 0]
    return float((a.Y.mean() - b.Y.mean()) / (a["T"].mean() - b["T"].mean()))


def e_s34(d, k, est):
    c = cov(k) if k["t_mode"] not in ("ddd",) else []
    dy, t = (d.Y - d.Ypre).to_numpy(), d["T"].to_numpy() == 1
    X = X_(d, c)
    return float((dy[t] - X[t] @ ols(X[~t], dy[~t])).mean())


def e_s36(d, k, est):
    dy = d.Y - d.Ypre
    m = lambda a, b: dy[(d.A == a) & (d.B == b)].mean()
    return float((m(1, 1) - m(1, 0)) - (m(0, 1) - m(0, 0)))


def e_s37(d, k, est):
    dy, dt = d.Y - d.Ypre, d["T"] - d.Tpre
    return float((dy[d.G == 1].mean() - dy[d.G == 0].mean()) / (dt[d.G == 1].mean() - dt[d.G == 0].mean()))


def e_s49(d, k, est):
    s = d.assign(TM=d["T"] * (d.M - k["m_ref"]))
    return coef(s, "Y", ["T", "M", "TM"], "T")


def e_s50(d, k, est):
    """Sequential g-estimation of the controlled direct effect at M = m_ref."""
    c = [x for x in cov(k) if x != "L"]
    s = d.assign(TM=d["T"] * d.M)
    bm, btm = coef(s, "Y", ["T", "M", "TM", "L"] + c, ["M", "TM"])
    ytil = d.Y - (bm + btm * d["T"]) * (d.M - k["m_ref"])
    return float(reg_impute(d, c, ytil).mean())


def e_s51(d, k, est):
    c = cov(k) + ([] if "L" in cov(k) else ["L"])
    t = d["T"].to_numpy() == 1
    Xc = X_(d, c)
    g = ols(np.column_stack([Xc, d["T"]]), d.M)
    m0, a_t = Xc @ g[:-1], g[-1]
    XM = np.column_stack([Xc, d.M])
    b1, b0 = ols(XM[t], d.Y[t]), ols(XM[~t], d.Y[~t])
    mu = lambda b, m: np.column_stack([Xc, m]) @ b
    if est == "NIE":
        return float((mu(b1, m0 + a_t) - mu(b1, m0)).mean())
    return float((mu(b1, m0) - mu(b0, m0)).mean())


def e_s55(d, k, est):
    exog = [x for x in cov(k) if x != "Z"]
    b = tsls(d.Y, X_(d, ["T", "M"], False), X_(d, exog), X_(d, ["Z", "Z2"], False))
    if est == "NIE":
        return float(b[1] * tsls(d.M, X_(d, ["T"], False), X_(d, exog + ["Z2"]), X_(d, ["Z"], False))[0])
    return float(b[0])


def e_s56(d, k, est):
    c = cov(k)
    s = d.assign(DY=d.Y - d.Ypre)
    bt, bm = coef(s, "DY", ["T", "M"] + c, ["T", "M"])
    return float(bm * coef(s, "M", ["T"] + c, "T")) if est == "NIE" else float(bt)


def e_s12(d, k, est):
    src, tgt = d[d.S == 1], d[d.S == 0]
    c = ["X1", "X2", "X3"]
    X, t = X_(src, c), src["T"].to_numpy() == 1
    tau_hat = X_(tgt, c) @ (ols(X[t], src.Y[t]) - ols(X[~t], src.Y[~t]))
    return float(tau_hat[tgt.X2.to_numpy() == 1].mean()) if est == "CATE" else float(tau_hat.mean())


def e_s13(d, k, est):
    obs, exp = d[d.S == 0], d[d.S == 1]
    c = ["M"] + [x for x in cov(k) if x in d and x != "E"]  # the surrogate plus every released baseline covariate
    idx = X_(exp, c) @ ols(X_(obs, c), obs.Y)
    return float(idx[exp["T"].to_numpy() == 1].mean() - idx[exp["T"].to_numpy() == 0].mean())


def e_s59(d, k, est):
    obs, exp = d[d.S == 0], d[d.S == 1]
    return float((obs.Y.mean() - exp.loc[exp["T"] == 0, "Y"].mean()) / ((obs["T"] == 1) & (obs.Y == 1)).mean())


EST = {"S1": e_s1, "S7": e_s7, "S14": e_s14, "S15": e_s15, "S16": e_iv, "S18": e_iv, "S19": e_s19, "S20": e_iv,
       "S24": e_s24, "S29": e_s29, "S30": e_s30, "S31": e_s31, "S32": e_s29, "S34": e_s34, "S39": e_s34,
       "S36": e_s36, "S37": e_s37, "S49": e_s49, "S50": e_s50, "S51": e_s51, "S55": e_s55, "S56": e_s56,
       "S12": e_s12, "S13": e_s13, "S59": e_s59}
ONLY_IN = {"S36": "ddd", "S37": "fuzzydid", "S12": "transport", "S13": "surrogate", "S59": "pn"}


def runnable(k: dict, code: str) -> bool:
    if code not in EST or not has_roles(k, code):
        return False
    if code in ONLY_IN:
        return ONLY_IN[code] in (k["t_mode"], k["sample"])
    if k["sample"] in ("surrogate", "pn"):
        return False
    if code in ("S16", "S18", "S19", "S20", "S24") and k["z_kind"] != "binary" and code != "S19":
        return False
    return True


def estimate(code: str, d: pd.DataFrame, k: dict, estimand: str) -> float:
    if code not in ("S12", "S13", "S59"):
        d = d[d["Y"].notna() & d["T"].notna()]
    return float(EST[code](d, k, estimand))


def diagnostics(d: pd.DataFrame, k: dict) -> dict:
    """Standard data checks, recorded for every world (values only; no pass or fail)."""
    s = d[d["Y"].notna() & d["T"].notna()]
    if k["sample"] == "pn":
        s = s[s.S == 0]
    out = {}
    if s["T"].nunique() < 2:
        return out
    if "Z" in s:
        zb = (s.Z > 0).astype(float) if k["z_kind"] == "cont" else s.Z
        out["first_stage_F (Z on T)"] = round(first_stage_f(zb, s["T"]), 1)
        out["P(T=1 | Z off)"] = round(float(s.loc[zb == 0, "T"].mean()), 3)
        out["P(T=1 | Z on)"] = round(float(s.loc[zb == 1, "T"].mean()), 3)
    if "R" in s:
        near = s[np.abs(s.R) < 0.25]
        out["jump in P(T) at the cutoff (|R| < 0.25)"] = round(float(near.loc[near.E == 1, "T"].mean()
                                                                     - near.loc[near.E == 0, "T"].mean()), 3)
        out["density ratio at the cutoff: n(0 <= R < 0.2) / n(-0.2 <= R < 0)"] = round(
            float(((s.R >= 0) & (s.R < 0.2)).sum() / max(((s.R < 0) & (s.R >= -0.2)).sum(), 1)), 2)
    if "M" in s:
        out["effect of T on M (difference in means)"] = round(float(s.loc[s["T"] == 1, "M"].mean()
                                                                  - s.loc[s["T"] == 0, "M"].mean()), 3)
    if "P1" in s:
        out["corr(P1, T)"] = round(float(np.corrcoef(s.P1, s["T"])[0, 1]), 3)
    if "Ypre" in s:
        pre_gap = s.loc[s["T"] == 1, "Ypre"].mean() - s.loc[s["T"] == 0, "Ypre"].mean()
        out["baseline outcome gap, treated minus untreated"] = round(float(pre_gap), 3)
    if "Z2" in s and "M" in s:
        out["first_stage_F (Z2 on M)"] = round(first_stage_f(s.Z2, s.M), 1)
    return out


# ------------------------------------------------------------------------------------------------ assess

IVID = {"S16": dict(rel="S16.1", rand="S16.2", excl="S16.3", mono="S16.4"),
        "S18": dict(rel="S18.1", rand="S18.2", excl="S18.3", mono="S18.4", homog="S18.5"),
        "S19": dict(rel="S19.1", support="S19.2", rand="S19.3", excl="S19.4", mono="S19.5"),
        "S20": dict(rel="S20.1", noalways="S20.2", rand="S20.3", excl="S20.4"),
        "S24": dict(rel="S24.1", rand="S24.2", excl="S24.3", rank="S24.4"),
        "S55": dict(rel="S55.1", rel2="S55.2", rand="S55.3", excl="S55.4", excl2="S55.5", mono="S55.6")}
RDID = {"S29": dict(sharp="S29.1", manip="S29.3", other="S29.4"),
        "S30": dict(jump="S30.1", manip="S30.3", other="S30.6"),
        "S31": dict(jump="S31.1", manip="S31.4", other="S31.5"),
        "S32": dict(jump="S32.1", manip="S32.3", extrap="S32.4", other="S32.5")}
ELSEWHERE = {
    "S2": "The treatment is binary; there is no multi-level dose.",
    "S23": "The treatment is binary; there is no continuous dose and no continuous instrument for it.",
    "S38": "The treatment is binary; there is no continuous dose to compare across groups over time.",
    "S4": "Treatment is given once; there is no second treatment stage.",
    "S45": "Treatment is given once; there is no time-varying treatment.",
    "S48": "There is no assigned multi-stage strategy with recorded adherence.",
    "S6": "Units are sampled independently; there are no clusters with assigned coverage.",
    "S11": "Units are sampled independently; no network or cluster exposure is recorded.",
    "S35": "There are two outcome measurements per unit and one adoption date; adoption is not staggered.",
    "S41": "The data are unit-level with one earlier outcome; there is no long pre-treatment series and no donor pool.",
    "S42": "The data are unit-level with one earlier outcome; a latent factor model cannot be estimated.",
    "S43": "The data are unit-level with one earlier outcome; there is no long pre-treatment series and no donor pool.",
    "S44": "There is one earlier outcome measurement, not a time series.",
}


def _drivers(k: dict) -> str:
    """The recorded inputs to the treatment choice, in words."""
    d = []
    if k["t_x"]:
        d += ["{X1}", "{X2}"]
    d += ["{" + c + "}" for c, a in zip(extras(k)[0], k.get("c_t", [])) if a]
    if k["t_z"] and k["t_mode"] == "index" and "Z" in k.get("released", OBSERVED):
        d.append("{Z}")
    if k["t_e"] and "R" in k.get("released", OBSERVED):
        d.append("whether {R} is at or above the cutoff {R=0}")
    return ", ".join(d[:-1]) + (" and " if len(d) > 1 else "") + (d[-1] if d else "nothing recorded")


# roles (model variables) each strategy needs in the released data, and why it is absent without them
NEED_ROLES = {"S12": ["S"], "S13": ["S", "M"], "S14": ["M"], "S15": ["P1", "P2"], "S16": ["Z"], "S18": ["Z"],
              "S19": ["Z"], "S20": ["Z"], "S24": ["Z"], "S29": ["R"], "S30": ["R"], "S31": ["R"], "S32": ["R"],
              "S34": ["Ypre"], "S39": ["Ypre"], "S36": ["A", "B", "Ypre"], "S37": ["G", "Tpre", "Ypre"],
              "S49": ["M"], "S50": ["M"], "S51": ["M", "L"], "S55": ["Z", "M", "Z2"], "S56": ["M", "Ypre"], "S59": ["S"]}
MISSING = {"Z": "No instrument is recorded: no variable shifts {T} from outside the {unit}'s own choice.",
           "R": "No score with a cutoff is recorded.",
           "Ypre": "{Y} is measured once; there is no earlier measurement of the outcome.",
           "M": "No variable on the path from {T} to {Y} is recorded.",
           "L": "No variable on the path from {T} to {Y} is recorded.",
           "P1": "No pair of proxy measurements of an unrecorded factor is recorded.",
           "Z2": "No separate instrument for a mediator is recorded.",
           "S": "All {units} come from one sample; there is no second sample to combine with it.",
           "A": "Treatment does not follow a group-by-subgroup rule.",
           "G": "Treatment status is recorded once; there is no change in uptake over time between groups."}


def _join(parts: list[str]) -> str:
    return ", ".join(parts[:-1]) + (" and " if len(parts) > 1 else "") + (parts[-1] if parts else "")


def _het(k: dict) -> str:
    """What the effect varies with, naming only the drivers that are switched on."""
    p = (["{X2}"] if k["tau_x2"] else []) + (["{U}"] if k["tau_u"] else []) + (["{R}"] if k["tau_r"] else [])
    p += ["the {unit}'s own outcome level"] if k["tau_rank"] else []
    p += ["{M}"] if k["b_tm"] else []
    return _join(p) or "the {unit}"


def _sel(k: dict, dep_u: bool) -> str:
    p = (["{X2}"] if k["tau_x2"] and k["t_x"] else []) + (["{U}"] if k["tau_u"] and dep_u else [])
    return _join(p) + (", which also drive take-up" if len(p) > 1 else ", which also drives take-up")


def has_roles(k: dict, code: str) -> bool:
    rel = k.get("released", OBSERVED + ["S", "A", "B", "G", "Tpre"])
    return all(r in rel for r in NEED_ROLES.get(code, []))


def assess(k: dict) -> dict:
    """assess, restricted to what the released data contain: a strategy whose variables are not released is
    absent, and its (unobservable) violations are dropped."""
    out = _assess(k)
    if "released" not in k:
        return out
    for c, need in NEED_ROLES.items():
        lack = [r for r in need if r not in k["released"]]
        if lack and out[c]["kind"] != "absent":
            out[c] = absent(MISSING.get(lack[0], MISSING["M"]))
    return out


def _assess(k: dict) -> dict:
    """For each of the 38 strategies: holds / violated (with every false assumption) / absent (data missing)."""
    out: dict[str, dict] = {c: absent(r) for c, r in ELSEWHERE.items()}
    mode, samp = k["t_mode"], k["sample"]
    if samp == "surrogate":
        why = ("{Y} is recorded only in the historical cohort, where nobody received {T}; treatment and the "
               "long-term outcome are never observed for the same units.")
        out.update({c: absent(why) for c in EST if c != "S13"})
        out["S13"] = {"kind": "holds", "violations": []}
        return out
    v: dict[str, list] = {c: [] for c in EST}
    randomized = mode == "random" or samp in ("transport", "pn")
    index_like = mode in ("index", "onesided", "fuzzydid") and samp != "transport"
    dep_u = (index_like and k["t_u"] != 0) or (mode == "sharp" and k["manip"] > 0)
    relevant = mode in ("index", "onesided") and k["t_z"] != 0 and samp != "transport"
    jump = "sharp" if mode == "sharp" else ("fuzzy" if index_like and k["t_e"] != 0 else None)
    hetero = any(k[x] != 0 for x in ("tau_x2", "tau_u", "tau_r", "tau_rank", "b_tm"))
    natural_m = k["m_mode"] == "natural"
    m_moves = natural_m and k["m_t"] != 0
    direct = k["tau"] != 0 or hetero or (k["l_t"] != 0 and k["l_y"] != 0)
    w_conf = natural_m and k["m_w"] != 0 and k["y_w"] != 0
    how = {"index": "{T} was chosen by the people involved; it depends on " + _drivers(k) +
                    (", and on {U}" if k["t_u"] else ""),
           "onesided": "{T} was open only to units with {Z}, who chose whether to take it up",
           "sharp": "{T} was set by the rule {R} >= cutoff, not at random",
           "ddd": "{T} applied to eligible units ({B}) in adopting areas ({A}), not at random",
           "fuzzydid": "{T} was chosen by the people involved; uptake rose in one group ({G})",
           "random": ""}[mode]

    # --- randomization
    if not randomized:
        v["S1"].append(viol("S1.2", f"Treatment was not randomized: {how}.",
                            "T = 1{t0 + t_x(0.6·X1 + X2) + t_u·U + t_z·Z + t_e·E + logistic > 0}" if index_like
                            else f"T mode = {mode}", "data + description" if mode in ("sharp", "ddd") else "description",
                            t_mode=mode, t_u=k["t_u"]))
        v["S56"].append(viol("S56.2", f"Treatment was not randomized: {how}.", t_mode=mode))
    if not (randomized and not natural_m):
        v["S49"].append(viol("S49.2", ("{M} was not assigned at random; it follows from {T}, {X1}, {L} and "
                                       "unrecorded factors." if natural_m else "") +
                             ("" if randomized else (" " if natural_m else "") + f"Treatment was not randomized: {how}."),
                             "M = m_t·T + 0.4·X1 + m_w·W + l_m·L + noise", m_mode=k["m_mode"], t_mode=mode))

    # --- backdoor (S7) and the treatment half of S50 / S51
    conf = []
    if dep_u:
        conf.append(viol("S7.2", "{U}, which was not recorded, raises both the chance of {T} and {Y}; {P1} and {P2} "
                                 "measure it only with error.",
                         f"T index += {k['t_u']}·U ;  Y += {k['bu']}·U", t_u=k["t_u"], bu=k["bu"]))
    if mode in ("sharp", "ddd"):
        conf.append(viol("S7.1", "Treatment is a deterministic function of recorded variables, so no covariate "
                                 "profile contains both treated and untreated units.",
                         "T = 1{R >= 0}" if mode == "sharp" else "T = A·B", "data", t_mode=mode))
    v["S7"] += conf
    for c, (pos, tid, mid) in {"S50": ("S50.1", "S50.2", "S50.3"), "S51": ("S51.1", "S51.2", "S51.3")}.items():
        for x in conf:
            v[c].append({**x, **viol(tid if x["id"] == "S7.2" else pos, x["mechanism"], x["scm_term"],
                                     x["shows_in"], **x["knobs"])})
        if w_conf:
            v[c].append(viol(mid, "{W}, which was not recorded, moves both {M} and {Y}.",
                             f"M += {k['m_w']}·W ;  Y += {k['y_w']}·W", m_w=k["m_w"], y_w=k["y_w"]))
    if natural_m and k["l_t"] != 0 and k["l_m"] != 0 and k["l_y"] != 0:
        v["S51"].append(viol("S51.5", "{L} is changed by {T} and then affects both {M} and {Y}: a "
                                      "mediator-outcome confounder that treatment itself moves.",
                             f"L = {k['l_t']}·T + … ;  M += {k['l_m']}·L ;  Y += {k['l_y']}·L",
                             l_t=k["l_t"], l_m=k["l_m"], l_y=k["l_y"]))

    # --- instrument family (Z)
    for c, ids in IVID.items():
        if not relevant:
            v[c].append(viol(ids["rel"], "{Z} does not change who gets {T}" +
                             (": " + how if how else ": treatment was assigned at random") + ".",
                             "no Z term in the treatment equation", "data", t_mode=mode, t_z=k["t_z"]))
        if k["z_u"] != 0:
            v[c].append(viol(ids["rand"], "{Z} was not handed out at random: units where {U}, which was not recorded, "
                                          "is higher were more likely to get it, and {U} also raises {Y}.",
                             f"P(Z=1) = σ({k['z_u']}·U)", z_u=k["z_u"], bu=k["bu"]))
        if k["y_z"] != 0:
            v[c].append(viol(ids["excl"], "{Z} changes {Y} directly, whether or not the unit takes {T}.",
                             f"Y += {k['y_z']}·Z", y_z=k["y_z"]))
        if k["defier"] > 0 and "mono" in ids:
            v[c].append(viol(ids["mono"], "For a share of units {Z} makes {T} less likely (defiers).",
                             f"sign of the Z effect is negative for {k['defier']:.0%} of units",
                             defier=k["defier"]))
    if hetero:
        v["S18"].append(viol("S18.5", "The effect differs across units (it varies with " + _het(k) + "), so the complier effect is not "
                                      "the population effect.",
                             f"effect_i = {k['tau']} + {k['tau_x2']}·X2 + {k['tau_u']}·U + {k['tau_r']}·R + "
                             f"{k['tau_rank']}·(Y0_i − mean)", tau_x2=k["tau_x2"], tau_u=k["tau_u"],
                             tau_r=k["tau_r"], tau_rank=k["tau_rank"]))
    if not (k["z_kind"] == "cont" and k["t_z"] >= 6 and mode == "index"):
        v["S19"].append(viol("S19.2", "At every value of {Z} some units take {T} and some do not; the treatment "
                                      "probability never reaches 0 or 1.",
                             "0 < P(T=1 | Z=z) < 1 for all z", "data", z_kind=k["z_kind"], t_z=k["t_z"]))
    if mode != "onesided":
        v["S20"].append(viol("S20.2", "Units without {Z} can still get {T} (always-takers exist)."
                             if mode != "sharp" else "Units without {Z} are treated whenever {R} is above the cutoff.",
                             "P(T=1 | Z=0) > 0", "data", t_mode=mode))
    sel_het = (k["tau_u"] != 0 and dep_u) or (k["tau_x2"] != 0 and index_like and k["t_x"] != 0)
    if sel_het:
        v["S24"].append(viol("S24.4", "The units who select into {T} gain a different amount from it (the gain varies with " + _sel(k, dep_u) + "), so a unit's rank in the outcome "
                                      "distribution shifts with treatment.",
                             f"effect_i = … + {k['tau_x2']}·X2 + {k['tau_u']}·U", tau_u=k["tau_u"],
                             tau_x2=k["tau_x2"], t_u=k["t_u"]))
    if k["m_z2"] == 0 or not natural_m:
        v["S55"].append(viol("S55.2", "{Z2} does not move {M}.", "no Z2 term in the mediator equation", "data",
                             m_z2=k["m_z2"]))
    if k["y_z2"] != 0:
        v["S55"].append(viol("S55.5", "{Z2} changes {Y} directly.", f"Y += {k['y_z2']}·Z2", y_z2=k["y_z2"]))

    # --- cutoff family (R)
    for c, ids in RDID.items():
        if c == "S29" and jump != "sharp":
            v[c].append(viol(ids["sharp"], "Crossing the cutoff of {R} does not move treatment from 0 to 1" +
                             (": it only raises the chance of {T}." if jump else ": {T} does not depend on it."),
                             f"t_e = {k['t_e']}" if index_like else f"T mode = {mode}", "data", t_mode=mode,
                             t_e=k["t_e"]))
        if c != "S29" and jump is None:
            v[c].append(viol(ids["jump"], "The chance of {T} does not change at the cutoff of {R}.",
                             "no cutoff term in the treatment equation", "data", t_mode=mode, t_e=k["t_e"]))
        if k["manip"] > 0:
            v[c].append(viol(ids["manip"], "Units just below the cutoff where {U}, which was not recorded, was high got their {R} "
                                           "pushed just above it.",
                             f"if −0.4 < R < 0 and U > 0: R → −R/2 with probability {k['manip']}",
                             "data + description", manip=k["manip"]))
        if k["y_e"] != 0:
            v[c].append(viol(ids["other"], "Something else switches on at the same cutoff of {R} and changes {Y} "
                                           "on its own.", f"Y += {k['y_e']}·1{{R >= 0}}", y_e=k["y_e"]))
    if hetero:
        v["S32"].append(viol("S32.4", "The effect differs across units (it varies with " + _het(k) + "), so the effect at the cutoff "
                                      "does not extend to units away from it.",
                             f"effect_i = {k['tau']} + {k['tau_x2']}·X2 + {k['tau_u']}·U + {k['tau_r']}·R",
                             tau_x2=k["tau_x2"], tau_u=k["tau_u"], tau_r=k["tau_r"]))

    # --- two-period family (Ypre)
    did = []
    if k["ant"] != 0:
        did.append(("ant", "{Ypre} was measured after {T} was known, and treated units had already responded.",
                    f"Ypre += {k['ant']}·T", dict(ant=k["ant"])))
    if k["y_p1"] and dep_u and mode not in ("fuzzydid", "ddd"):
        did.append(("pt", "{P1} affects {Y} but not {Ypre}, and it tracks {U}, which also drives {T}: the outcome "
                          "changed differently for treated and untreated units.",
                    f"Y += {k['y_p1']}·P1 (not in Ypre)", dict(y_p1=k["y_p1"], t_u=k["t_u"])))
    if k["y_z"] and relevant and mode in ("index", "onesided"):
        did.append(("pt", "{Z} affects {Y} but not {Ypre}, and it also drives {T}: the outcome changed "
                          "differently for treated and untreated units.",
                    f"Y += {k['y_z']}·Z (not in Ypre)", dict(y_z=k["y_z"], t_z=k["t_z"])))
    if dep_u and k["utrend"] != 0 and mode != "fuzzydid" or (mode == "fuzzydid" and k["utrend"] != 0 and k["t_u"]):
        did.append(("pt", "{U}, which was not recorded, matters more for {Y} than it did for {Ypre}, and units where "
                          "{U} is higher take {T} more often: treated units were on a steeper path anyway.",
                    f"Ypre uses ({k['bu']} − {k['utrend']})·U ;  Y uses {k['bu']}·U", dict(utrend=k["utrend"],
                                                                                       t_u=k["t_u"])))
    if mode == "sharp" and k["trend_r"] != 0:
        did.append(("pt", "{R} matters more for {Y} than it did for {Ypre}, and {R} decides {T}: units above the "
                          "cutoff were on a steeper path anyway.",
                    f"Ypre uses ({k['y_r']} − {k['trend_r']})·R ;  Y uses {k['y_r']}·R", dict(trend_r=k["trend_r"])))
    if mode == "ddd" and (k["trend_a"] != 0 or k["trend_b"] != 0):
        did.append(("pt", "Adopting areas ({A}) and eligible units ({B}) each had their own change over time, "
                          "unrelated to {T}.", f"Y += {k['trend_a']}·A + {k['trend_b']}·B (second period only)",
                    dict(trend_a=k["trend_a"], trend_b=k["trend_b"])))
    if mode == "fuzzydid":
        did.append(("ant", "Some units already had {T} when {Ypre} was measured, so {Ypre} is not an untreated "
                           "baseline.", "Ypre += effect_i·Tpre", dict(t_mode=mode)))
    for kind, text, term, kn in did:
        v["S34"].append(viol("S34.3" if kind == "ant" else "S34.2", text, term, **kn))
        v["S39"].append(viol("S39.3" if kind == "ant" else "S39.2", text, term, **kn))
    if hetero:
        v["S39"].append(viol("S39.4", "The effect differs between the kinds of units that take {T} and those "
                                      "that do not, so the effect on the treated does not extend to the rest.",
                             f"effect_i = {k['tau']} + {k['tau_x2']}·X2 + {k['tau_u']}·U", tau_x2=k["tau_x2"],
                             tau_u=k["tau_u"]))
    if mode == "ddd":
        if k["trend_ab"] != 0:
            v["S36"].append(viol("S36.2", "Eligible units in adopting areas had their own change over time.",
                                 f"Y += {k['trend_ab']}·A·B", trend_ab=k["trend_ab"]))
        if k["ant"] != 0:
            v["S36"].append(viol("S36.3", did[0][1], did[0][2], ant=k["ant"]))
    else:
        out["S36"] = absent("Treatment does not follow a group-by-subgroup rule; there is no untreated subgroup "
                            "inside the treated group to difference against.")
        v.pop("S36")
    if mode == "fuzzydid":
        if k["g_up"] == 0:
            v["S37"].append(viol("S37.1", "Uptake changed equally in both groups.", "g_up = 0", "data"))
        if k["g_trend"] != 0:
            v["S37"].append(viol("S37.2", "The group with rising uptake had its own outcome trend.",
                                 f"Y += {k['g_trend']}·G", g_trend=k["g_trend"]))
    else:
        out["S37"] = absent("Treatment status is recorded once; there is no change in uptake over time between "
                            "groups.")
        v.pop("S37")

    # --- mediator family (M)
    if not m_moves:
        v["S14"].append(viol("S14.1", "{T} does not change {M}.", "M is assigned independently of T", "data"))
        v["S56"].append(viol("S56.1", "{T} does not change {M}.", "M is assigned independently of T", "data"))
    if direct:
        v["S14"].append(viol("S14.3", "{T} changes {Y} through routes other than {M}" +
                             (", including through {L}" if k["l_t"] and k["l_y"] else "") + ".",
                             f"Y += T·({k['tau']} + …) in addition to {k['b_m']}·M", tau=k["tau"],
                             l_t=k["l_t"], l_y=k["l_y"]))
    if w_conf:
        v["S14"].append(viol("S14.5", "{W}, which was not recorded, moves both {M} and {Y}.",
                             f"M += {k['m_w']}·W ;  Y += {k['y_w']}·W", m_w=k["m_w"], y_w=k["y_w"]))
    if natural_m and k["m_u"] != 0 and dep_u:
        v["S14"].append(viol("S14.4", "{U}, which was not recorded, moves both {T} and {M}.", f"M += {k['m_u']}·U",
                             m_u=k["m_u"]))
    if w_conf and k["y_w"] != k["y_w_pre"]:
        v["S56"].append(viol("S56.4", "{W}, which was not recorded, drives how {M} responds and matters for {Y} but not "
                                      "equally for {Ypre}: outcome trends differ across mediator groups.",
                             f"Y += {k['y_w']}·W ;  Ypre += {k['y_w_pre']}·W", y_w=k["y_w"], y_w_pre=k["y_w_pre"]))
    if k["ant"] != 0:
        v["S56"].append(viol("S56.4", "{Ypre} was measured after {T} was known, and treated units had already "
                                      "responded.", f"Ypre += {k['ant']}·T", ant=k["ant"]))

    # --- proxies (P1, P2)
    if not dep_u or k["p_a"] == 0:
        v["S15"].append(viol("S15.1", "Given the recorded covariates, {P1} is unrelated to {T}: the hidden factor "
                                      "it measures plays no part in who is treated.",
                             "no U term in the treatment equation", "data", t_u=k["t_u"], t_mode=mode))
    if k["y_p1"] != 0:
        v["S15"].append(viol("S15.2", "{P1}, the proxy meant to stand in for treatment selection, changes {Y} "
                                      "directly.", f"Y += {k['y_p1']}·P1", y_p1=k["y_p1"]))

    # --- two-sample designs
    for c, s, why in (("S12", "transport", "All units come from one population; there is no separate target "
                                           "population to carry an effect to."),
                      ("S13", "surrogate", "{Y} is recorded for the same units as {T}; there is no experimental "
                                           "sample with only short-term outcomes."),
                      ("S59", "pn", "There is one sample and a continuous outcome; the probability of necessity "
                                    "needs a binary outcome with experimental and observational data.")):
        if samp == s:
            v[c] = []
        else:
            out[c] = absent(why)
            v.pop(c, None)
    if samp == "pn":  # designs that need the observational sample alone still fail there
        v["S1"], v["S56"] = [], [x for x in v["S56"] if x["id"] != "S56.2"]
    for c, lst in v.items():
        out[c] = {"kind": "violated" if lst else "holds", "violations": lst}
    return out


# ------------------------------------------------------------------------------------------------ targets

def _t(estimands, needs, menus=None, protect=(), allowed=None, n=N):
    return dict(estimands=estimands, needs=needs, menus=menus or {}, protect=set(protect),
                allowed=allowed or {}, n=n)


RCT_ALSO = "Randomization implies conditional exchangeability, so backdoor adjustment (with any baseline set) holds too."
IV_BASE = "The target's assumptions include every assumption of plain IV; plain IV identifies the complier effect."
RANK_OK = "With a constant effect, rank similarity holds trivially."
NO_FIRST = {"iv": ["none"], "rd": ["none"]}

TARGETS = {
    "S1": _t(["ATE", "ATT", "CATE", "QTE"], lambda k, J: k.update(t_mode="random", p=J(0.5, 0.1)),
             {**NO_FIRST, "did": ["ant"]}, allowed={"S7": RCT_ALSO}),
    "S7": _t(["ATE", "ATT", "CATE", "QTE"], lambda k, J: k.update(t_u=0.0),
             {"iv": ["excl", "weak"], "rd": ["other", "nojump"], "did": ["ant"]}),
    "S14": _t(["ATE", "ATT"], lambda k, J: k.update(tau=0.0, tau_x2=0.0, tau_u=0.0, l_t=0.0, m_w=0.0)),
    "S15": _t(["ATE", "ATT", "CATE"], lambda k, J: k.update(y_p1=0.0, tau_u=0.0)),
    "S16": _t(["LATE"], lambda k, J: k.update(late_pop="z"), protect=["iv"]),
    "S18": _t(["ATE"], lambda k, J: k.update(tau_x2=0.0, tau_u=0.0, tau_r=0.0), protect=["iv"],
              allowed={"S16": IV_BASE, "S24": RANK_OK}),
    "S19": _t(["ATE"], lambda k, J: k.update(z_kind="cont", t_z=J(9.0, 0.1)), protect=["iv"],
              allowed={"S16": IV_BASE}, n=12000),
    "S20": _t(["ATT"], lambda k, J: k.update(t_mode="onesided"), protect=["iv"],
              allowed={"S16": "One-sided take-up implies monotonicity; the complier effect equals the effect on "
                              "the treated here."}),
    "S24": _t(["QTE"], lambda k, J: k.update(defier=J(0.12), tau_x2=0.0, tau_u=0.0, tau_rank=J(0.5)),
              protect=["iv"]),
    "S29": _t(["CATE"], lambda k, J: k.update(t_mode="sharp", tau_r=J(0.5), cate_pop="cutoff"),
              {"iv": ["none"], "did": ["rtrend", "ant"]}, ["rd"],
              {"S30": "A sharp design is a fuzzy design with a jump of 1.",
               "S31": "With no manipulation and no other change at the cutoff, units in a narrow window are as good "
                      "as randomized."}),
    "S30": _t(["LATE"], lambda k, J: k.update(t_e=J(2.5, 0.1), tau_r=J(0.4), late_pop="e"), protect=["rd"],
              allowed={"S31": "The local-randomization version of the same fuzzy design holds in a narrow window."}),
    "S31": _t(["CATE"], lambda k, J: k.update(t_mode="sharp", flat_w=J(0.3, 0.1), cate_pop="window"),
              {"iv": ["none"], "did": ["rtrend", "ant"]}, ["rd"],
              {"S29": "The outcome is continuous in the score at the cutoff, so the continuity-based design holds.",
               "S30": "A sharp design is a fuzzy design with a jump of 1."}),
    "S32": _t(["ATE", "ATT"], lambda k, J: k.update(t_mode="sharp", tau_x2=0.0, tau_u=0.0),
              {"iv": ["none"], "did": ["rtrend", "ant"]}, ["rd"],
              {"S29": "The target adds constant effects to the sharp design.", "S30": "Sharp is a special case.",
               "S31": "Same design, local-randomization reading."}),
    # an outcome-only driver that tracks treatment (a proxy of U with a direct effect, or an instrument with a direct
    # effect) bends the outcome's trend, so DiD targets switch both off
    "S34": _t(["ATT"], lambda k, J: k.update(y_p1=0.0), {"iv": ["conf", "weak"]}, ["did"]),
    "S39": _t(["ATE"], lambda k, J: k.update(tau_x2=0.0, tau_u=0.0, y_p1=0.0), {"iv": ["conf", "weak"]}, ["did"],
              allowed={"S34": "The target adds constant effects to DiD; DiD identifies the effect on the treated."}),
    "S36": _t(["ATT"], lambda k, J: k.update(t_mode="ddd", trend_a=J(0.6), trend_b=J(0.5)),
              NO_FIRST, ["did"]),
    "S37": _t(["LATE"], lambda k, J: k.update(t_mode="fuzzydid", g_up=J(2.0), g_level=J(0.8), b_m=0.0, l_y=0.0,
                                              utrend=J(0.6), late_pop="switch"),
              {"iv": ["none"]}, ["did"]),
    "S49": _t(["CDE"], lambda k, J: k.update(t_mode="random", m_mode="random", b_tm=J(0.4)),
              {**NO_FIRST, "did": ["ant"]},
              allowed={"S1": "Treatment is randomized; this identifies the total effect only.", "S7": RCT_ALSO,
                       "S50": "Randomizing treatment and mediator removes all confounding of both.",
                       "S51": "With the mediator randomized nothing confounds it; the natural effects are "
                              "identified, though the indirect effect is zero by design."}),
    "S50": _t(["CDE"], lambda k, J: k.update(t_u=0.0, m_w=0.0, b_tm=J(0.4)),
              {"iv": ["excl", "weak"], "rd": ["other", "nojump"], "did": ["ant"]},
              allowed={"S7": "Treatment is unconfounded given the covariates; this identifies the total effect only."}),
    "S51": _t(["NDE", "NIE"], lambda k, J: k.update(t_u=0.0, m_w=0.0, l_t=0.0, b_tm=J(0.4)),
              {"iv": ["excl", "weak"], "rd": ["other", "nojump"], "did": ["ant"]},
              allowed={"S7": "Treatment is unconfounded given the covariates; this identifies the total effect only.",
                       "S50": "Sequential ignorability includes both no-confounding conditions."}),
    "S55": _t(["CDE", "NDE", "NIE"], lambda k, J: k.update(m_z2=J(1.0), tau_x2=0.0, tau_u=0.0, b_tm=0.0),
              protect=["iv"], allowed={"S16": IV_BASE + " It gives the total effect only.",
                                       "S18": "Effects are constant here; IV gives the total effect only.",
                                       "S24": RANK_OK}),
    "S56": _t(["NDE", "NIE"], lambda k, J: k.update(t_mode="random", y_w_pre=k["y_w"], l_t=0.0, b_tm=0.0),
              NO_FIRST, ["did"],
              {"S1": "Treatment is randomized; this identifies the total effect only.", "S7": RCT_ALSO,
               "S34": "With randomized treatment and a clean baseline, trends are parallel; DiD gives the total effect."}),
    "S12": _t(["ATE", "CATE"], lambda k, J: k.update(sample="transport", t_mode="random", s_x=J(1.2)),
              {**NO_FIRST, "did": ["ant"]},
              allowed={"S1": "Holds in the source sample only; it identifies the source effect, not the target one.",
                       "S7": "Holds in the source sample only."}),
    "S13": _t(["ATE", "ATT"], lambda k, J: k.update(sample="surrogate", tau=0.0, tau_x2=0.0, tau_u=0.0, l_t=0.0,
                                                    m_w=0.0), {"iv": ["none"], "rd": ["none"], "did": ["none"]}),
    "S59": _t(["PN"], lambda k, J: k.update(sample="pn", y_binary=True, tau_x2=0.0, tau_u=0.0),
              allowed={"S1": "Holds in the experimental sample; it identifies the average effect there, which is one "
                             "input to the probability of necessity."}),
}


def inject(k: dict, J, rep: int, menus: dict, protect: set) -> dict:
    """Pick one violation per unprotected family by rotating through the allowed menu. Returns the choices."""
    chosen = {}
    for i, fam in enumerate(("iv", "rd", "did")):
        if fam in protect:
            chosen[fam] = "protected"
            continue
        opt = rotate(menus.get(fam, ALL[fam]), rep, shift=i)
        MENUS[fam][opt](k, J)
        chosen[fam] = opt
    return chosen


def configure(codes: list[str], J, rep: int) -> tuple[dict, dict]:
    """Knobs for a world in which every strategy in `codes` holds."""
    k = defaults(J)
    menus, protect = {}, set()
    for c in codes:
        t = TARGETS[c]
        t["needs"](k, J)
        protect |= t["protect"]
        for fam, opts in t["menus"].items():
            menus[fam] = [o for o in menus.get(fam, opts) if o in opts] or ["none"]
    for fam in ("iv", "rd", "did"):
        if fam not in menus and fam not in protect and len(codes) > 1:
            menus[fam] = ALL[fam]
    chosen = inject(k, J, rep, menus, protect)
    return k, chosen


# ------------------------------------------------------------------------------------------------ equations

def equations(k: dict) -> list[str]:
    g = lambda x: f"{k[x]:g}"
    mode = k["t_mode"]
    t_eq = {"random": f"T ~ Bernoulli({g('p')})",
            "index": f"T = 1{{{g('t0')} + {g('t_x')}(0.6·X1 + X2 − 0.45) + {g('t_u')}·U + {g('t_z')}·s·Zc + "
                     f"{g('t_e')}(E − 0.5) + logistic > 0}}",
            "sharp": "T = E",
            "onesided": f"T = Z · 1{{{g('t0')} + {g('t_x')}(0.6·X1 + X2 − 0.45) + {g('t_u')}·U + {g('t_e')}(E − 0.5) "
                        f"+ logistic > 0}}",
            "ddd": "T = A · B,  A ~ Bernoulli(0.5),  B ~ Bernoulli(0.5)",
            "fuzzydid": f"Tpre = 1{{idx0 − 1 > 0}},  T = 1{{idx0 − 1 + {g('g_up')}·G > 0}},  idx0 = {g('t0')} + "
                        f"{g('t_x')}(0.6·X1 + X2 − 0.45) + {g('t_u')}·U + {g('t_e')}(E − 0.5) + logistic,  "
                        f"G ~ Bernoulli(0.5)"}[mode]
    if k["sample"] == "transport":
        t_eq = f"S ~ Bernoulli(σ({g('s_x')}·2(X2 − 0.45)))  (1 = source trial);  T ~ Bernoulli({g('p')})"
    if k["sample"] == "surrogate":
        t_eq = f"S ~ Bernoulli(0.5)  (1 = trial);  T ~ Bernoulli({g('p')}) if S = 1, else 0"
    if k["sample"] == "pn":
        t_eq = f"S ~ Bernoulli(0.5)  (1 = trial);  T ~ Bernoulli({g('p')}) if S = 1, else " + t_eq
    eqs = [
        "[hidden] U ~ N(0,1)   [hidden] W ~ N(0,1)",
        "X1 ~ N(0,1)   X2 ~ Bernoulli(0.45)   X3 ~ N(0,1)",
        f"P1 = {g('p_a')}·U + N(0, 0.6²)   P2 = {g('p_a')}·U + N(0, 0.6²)",
        "R ~ N(0,1)" + (f";  if −0.4 < R < 0 and U > 0: R → −R/2 with probability {g('manip')}" if k["manip"] else "")
        + "   E = 1{R ≥ 0}",
        (f"Z ~ Bernoulli(σ({g('z_u')}·U))   Zc = Z − 0.5" if k["z_kind"] == "binary" else "Z ~ Uniform(−1, 1)   Zc = Z")
        + (f"   s = −1 for {k['defier']:.0%} of units, else +1" if k["defier"] else "   s = 1"),
        "Z2 ~ Bernoulli(0.5)",
        t_eq,
        f"L = {g('l_t')}·T + 0.5·X1 + N(0,1)",
        "M ~ N(0,1)  (assigned at random)" if k["m_mode"] == "random" else
        f"M = {g('m_t')}·T + 0.4·X1 + {g('m_u')}·U + {g('m_w')}·W + {g('l_m')}·L + {g('m_z2')}·Z2 + N(0,1)",
        "Rf = R − clip(R, −w, w), w = " + g("flat_w") if k["flat_w"] else "Rf = R",
        f"Y0part = X1 + 0.6·X2 + 0.4·X3 + {g('bu')}·U + {g('y_w')}·W + {g('y_r')}·Rf + {g('y_z')}·Zc + {g('y_e')}·E "
        f"+ {g('y_p1')}·P1 + {g('y_z2')}·Z2 + {g('l_y')}·L + {g('b_m')}·M + εy"
        + (f" + {g('g_level')}·G + {g('g_trend')}·G" if mode == "fuzzydid" else "")
        + (f" + {g('trend_a')}·A + {g('trend_b')}·B + {g('trend_ab')}·A·B" if mode == "ddd" else ""),
        f"effect_i = {g('tau')} + {g('tau_x2')}·X2 + {g('tau_u')}·U + {g('tau_r')}·Rf + "
        f"{g('tau_rank')}·(Y0part at T=0 − 0.27)",
        f"Ycont = Y0part + T·(effect_i + {g('b_tm')}·M)",
        f"Y = 1{{Ycont > {g('y_cut')}}}" if k["y_binary"] else "Y = Ycont",
        f"Ypre = X1 + 0.6·X2 + ({g('bu')} − {g('utrend')})·U + {g('y_w_pre')}·W + ({g('y_r')} − {g('trend_r')})·Rf "
        f"+ {g('ant')}·T + {g('rho')}·εy + √(1 − {g('rho')}²)·εpre"
        + (f" + {g('g_level')}·G + effect_i·Tpre" if mode == "fuzzydid" else ""),
    ]
    pre, post = extras(k)
    cs = [c for c in pre if c.startswith("C")]
    if cs:  # story extras: recorded confounders enter the treatment index and both outcome periods equally
        eqs.append("recorded confounders " + ", ".join(f"{c} ~ N(0,1)" for c in cs) + " (0/1 if a yes/no column)")
        eqs.append("T index += " + " + ".join(f"{a:.3g}·{c}" for a, c in zip(k["c_t"], cs)))
        eqs.append("Y0part and Ypre += " + " + ".join(f"{b:.3g}·{c}" for b, c in zip(k["c_y"], cs)))
    ns = [c for c in pre if c.startswith("N")]
    if ns:
        eqs.append("irrelevant covariates " + ", ".join(f"{c} ~ N(0,1)" for c in ns) + " (affect nothing)")
    if post:
        eqs.append("K = 0.6·T + 0.5·standardized(Ycont) + N(0, 0.8²)  (follow-up measure: a bad control)")
    if k.get("nl_t") or k.get("nl_y"):
        eqs.append(f"hard tier: T index += {g('nl_t')}·(X1² − 1);  Y0part and Ypre += {g('nl_y')}·(X1² − 1) "
                   f"+ {g('nl_y')}·X3·(X2 − 0.45)")
    return eqs


# ------------------------------------------------------------------------------------------------ description

def _pt_holds(k: dict) -> bool:
    """Parallel trends between the two outcome measurements (conditional on recorded baseline variables)."""
    mode = k["t_mode"]
    dep_u = k["t_u"] != 0 and mode in ("index", "onesided")
    return (k["utrend"] == 0 and not (mode == "sharp" and k["trend_r"]) and not (k["y_p1"] and dep_u)
            and not (k["y_z"] and k["t_z"] and mode in ("index", "onesided")) and mode not in ("ddd", "fuzzydid"))


def describe(k: dict) -> list[str]:
    """Design facts the tested model reads (placeholders filled by the skin). Violations are added separately,
    from the assess records. Untestable assumptions that HOLD are stated as plain facts, so a world never depends
    on an assumption the model cannot know; untestable assumptions that fail are stated only in the full version.
    k["hard"] makes the design facts vaguer (no exact list of treatment drivers; no "by chance" for natural
    instruments)."""
    mode, samp, hard = k["t_mode"], k["sample"], k.get("hard", False)
    base = ["{X1}", "{X2}", "{X3}"] + ["{" + c + "}" for c in extras(k)[0]]
    s = [", ".join(base[:-1]) + " and " + base[-1] + " were recorded at baseline, before {T}.",
         "{P1} and {P2} are two separate, imperfect measurements of {U}, which itself is not recorded.",
         "{R_TEXT}"]
    chance = k["z_u"] == 0 and not (hard and k.get("z_natural"))
    if k["z_kind"] == "binary":
        s.append("{Z_TEXT}" + (" It was determined by chance." if chance else ""))
    else:
        s.append("{ZC_TEXT}" + (" It is unrelated to the {unit}'s unrecorded characteristics." if chance else ""))
    s.append("{Z2_TEXT}")
    drivers = ("information recorded at baseline" if hard else _drivers(k))
    assign = {
        "random": "{T} was assigned by a computer-generated lottery.",
        "index": "{T} was chosen by the units and the staff working with them; the choice took account of "
                 + drivers + ".",
        "sharp": "{T} was given to every unit with {R} at or above {R=0} and to no unit below it.",
        "onesided": "{T} was available only to units that received {Z}; those units chose whether "
                    "to take it up, taking account of " + drivers + ".",
        "ddd": "{T} was introduced only in some areas ({A} = 1) and, within those areas, only for eligible units "
               "({B} = 1).",
        "fuzzydid": "Some units already had {T} at the first measurement ({Tpre}). Between the two measurements, "
                    "take-up rose sharply in one group of units ({G} = 1) and little elsewhere.",
    }[mode]
    if samp == "transport":
        assign = ("The data combine two groups ({S}): a trial ({S} = 1), in which {T} was assigned by lottery and "
                  "{Y} was recorded, and a second population ({S} = 0) for which only baseline measurements are "
                  "available. The question concerns the second population.")
    elif samp == "surrogate":
        assign = ("The data combine two groups ({S}): a trial ({S} = 1) in which {T} was assigned by lottery and "
                  "{M} was recorded but follow-up ended before {Y}; and an earlier cohort ({S} = 0), before {T} "
                  "existed, in which both {M} and {Y} were recorded.")
    elif samp == "pn":
        assign = ("The data combine a trial ({S} = 1), in which {T} was assigned by lottery, and an observational "
                  "sample ({S} = 0), in which units chose {T} themselves. {Y} is recorded as yes or no in both.")
    if mode in ("index", "onesided") and not samp:
        assign += (" The choice also depended on {U}, which was not recorded." if k["t_u"] else
                   " Nothing else entered the choice.")
    s.append(assign)
    if k["m_mode"] == "natural" and k["m_w"] and k["y_w"]:
        s.append("{M} also depended on {W}, which was not recorded and which also shapes {Y}.")
    if k["m_mode"] == "random":
        s.append("{M} was set by the study team at random for each unit, independently of {T}.")
    s.append("{Ypre} is the same outcome as {Y}, measured once earlier; " +
             ("units learned their {T} status before it was measured." if k["ant"] else
              "it was measured before {T} began."))
    s.append("{L} and {M} were measured after {T} began and before {Y}.")
    if k.get("collider"):
        s.append("{K} comes from the follow-up survey." if hard else
                 "{K} was recorded at the follow-up, at the same time as {Y}.")
    # untestable assumptions that hold, stated as facts (only those about released variables survive the filter)
    hetero = any(k[x] != 0 for x in ("tau_x2", "tau_u", "tau_r", "tau_rank", "b_tm"))
    natural_m = k["m_mode"] == "natural"
    direct = k["tau"] != 0 or hetero or (k["l_t"] != 0 and k["l_y"] != 0)
    facts = []
    if k["y_z"] == 0:
        facts.append("Apart from its effect on {T}, {Z} has no effect on {Y}.")
    if k["defier"] == 0 and mode in ("index", "onesided"):
        facts.append("No {unit} is less likely to take {T} because of {Z}.")
    if not hetero:
        facts.append("{T} has the same effect on {Y} for every {unit}.")
    if k["y_e"] == 0:
        facts.append("Nothing else changes for {units} at the cutoff of {R}.")
    if _pt_holds(k):
        facts.append("Without {T}, the change from {Ypre} to {Y} would on average have been the same for {units} "
                     "that took {T} as for comparable {units} that did not.")
    if natural_m and not direct:
        facts.append("{T} affects {Y} only through {M}.")
    if natural_m and not (k["m_w"] and k["y_w"]) and not k["m_u"]:
        facts.append("Nothing unrecorded affects both {M} and {Y}.")
    if k["y_p1"] == 0:
        facts.append("{P1} and {P2} have no effect on {Y} themselves.")
    if k["y_z2"] == 0:
        facts.append("Apart from its effect on {M}, {Z2} has no effect on {Y}.")
    return s + facts


# Questions use natural phrases ({ROLE:q}), never column names: the model maps them to columns via the variable table.
QUESTION = {
    "ATE": "What is the average effect of {T:q} on {Y:lab} across all {units}{pop}?",
    "ATT": "What is the average effect of {T:q} on {Y:lab} among the {units} who actually received it?",
    "CATE": "What is the average effect of {T:q} on {Y:lab} {sub}?",
    "LATE": "What is the average effect of {T:q} on {Y:lab} {compliers}?",
    "QTE": "By how much does {T:q} shift the {q}th percentile of {Y:lab}, comparing everyone receiving it with no one "
           "receiving it?",
    "CDE": "If {M:lab} were held at {M=1.0} for everyone, what would be the average effect of {T:q} on {Y:lab}?",
    "NDE": "What is the average effect of {T:q} on {Y:lab} that does not run through {M:lab}, that is, with {M:lab} kept at "
           "the value it would take without the treatment?",
    "NIE": "What is the average effect on {Y:lab} of changing {M:lab} from its value without the treatment ({T:q}) to its "
           "value with it, for {units} who receive the treatment?",
    "PN": "Among {units} in the observational sample who chose the treatment ({T:q}) and for whom \"{Y:lab}\" was yes, "
          "what is the probability that it would have been no without the treatment?",
}


def question(k: dict, estimand: str) -> str:
    q = QUESTION[estimand]
    sub = {"x2": "among {X2:q}",
           "cutoff": "for all {units} exactly at the threshold value {R=0} of {R:q} (every such {unit}, whatever its "
                     "treatment would have been)",
           "window": "for {units} whose value of {R:q} lies within {Rw} of the threshold {R=0}"}[k["cate_pop"]]
    comp = {"z": "among the {units} who would receive the treatment ({T:q}) if {Z:q}, and would not receive it "
                 "otherwise",
            "e": "among the {units} at the threshold value {R=0} of {R:q} who would receive the treatment ({T:q}) if "
                 "they were above the threshold, and would not receive it otherwise",
            "switch": "among the {units} in {G:q} who started the treatment ({T:q}) between the two measurements "
                      "because take-up rose there"}[k["late_pop"]]
    pop = " in the second population (the {units} who were not in the trial)" if k["sample"] == "transport" else ""
    if k["sample"] == "surrogate" and estimand == "ATT":
        q = "What is the average effect of {T:q} on {Y:lab} among the trial {units} who actually received it?"
    return (q.replace("{sub}", sub).replace("{compliers}", comp).replace("{pop}", pop)
            .replace("{q}", str(int(k["q"] * 100))))

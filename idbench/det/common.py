"""Shared pieces of the deterministic world generator: seeded jitter, small estimators, catalog lookups.

Nothing here calls a language model. Every number comes from a fixed table plus seeded jitter.
"""

from __future__ import annotations

from functools import lru_cache

import numpy as np

from .. import catalog

MASTER_SEED = 20261114


def sig(x):
    return 1 / (1 + np.exp(-x))


class Jitter:
    """Seeded noise on structural parameters: j(center, rel) = center * (1 + Uniform(-rel, rel))."""

    def __init__(self, *seed):
        self.rng = np.random.default_rng([MASTER_SEED, *seed])

    def __call__(self, center: float, rel: float = 0.2, nd: int = 2) -> float:
        return round(float(center * (1 + self.rng.uniform(-rel, rel))), nd)

    def pick(self, options: list):
        return options[int(self.rng.integers(len(options)))]


def rotate(options: list, rep: int, shift: int = 0):
    """Deterministic rotation over a menu: replicate `rep` gets option (rep + shift) mod len."""
    return options[(rep + shift) % len(options)]


# ---------------------------------------------------------------------------------------------- linear algebra

def X_(d, cols, intercept=True):
    m = np.column_stack([np.asarray(d[c], float) for c in cols]) if cols else np.empty((len(d), 0))
    return np.column_stack([np.ones(len(m)), m]) if intercept else m


def ols(X, y):
    return np.linalg.lstsq(X, np.asarray(y, float), rcond=None)[0]


def coef(d, y, cols, of):
    """OLS of y on cols (with intercept); returns the coefficient(s) of `of`."""
    b = ols(X_(d, cols), d[y] if isinstance(y, str) else y)
    if isinstance(of, str):
        return float(b[1 + cols.index(of)])
    return [float(b[1 + cols.index(c)]) for c in of]


def tsls(y, endog, exog, instr):
    """Two-stage least squares. endog/exog/instr are 2-D arrays (exog includes the intercept).
    Returns coefficients ordered [endog..., exog...]."""
    Zm = np.column_stack([instr, exog])
    Xm = np.column_stack([endog, exog])
    Xhat = Zm @ np.linalg.lstsq(Zm, Xm, rcond=None)[0]
    return np.linalg.lstsq(Xhat, np.asarray(y, float), rcond=None)[0]


def logit_p(X, y, iters=30):
    """Logistic regression by Newton steps; returns fitted probabilities."""
    X, y = np.asarray(X, float), np.asarray(y, float)
    b = np.zeros(X.shape[1])
    for _ in range(iters):
        p = sig(X @ b)
        w = np.clip(p * (1 - p), 1e-6, None)
        step = np.linalg.solve(X.T @ (X * w[:, None]) + 1e-6 * np.eye(X.shape[1]), X.T @ (y - p))
        b += step
        if np.abs(step).max() < 1e-8:
            break
    return np.clip(sig(X @ b), 1e-4, 1 - 1e-4)


def wquantile(y, w, q):
    o = np.argsort(y)
    cw = np.cumsum(w[o]) / np.sum(w)
    return float(y[o][np.searchsorted(cw, q)])


def first_stage_f(z, t):
    z, t = np.asarray(z, float), np.asarray(t, float)
    r = np.corrcoef(z, t)[0, 1]
    return float(r * r * (len(z) - 2) / max(1 - r * r, 1e-12))


def boot_se(fn, d, reps=120, seed=0, cluster=None):
    """Bootstrap SE of fn(d). With `cluster`, whole clusters are resampled."""
    rng = np.random.default_rng([MASTER_SEED, seed, 99])
    vals = []
    if cluster is None:
        n = len(d)
        for _ in range(reps):
            vals.append(fn(d.iloc[rng.integers(n, size=n)]))
    else:
        groups = [g for _, g in d.groupby(cluster, sort=False)]
        import pandas as pd
        for _ in range(reps):
            idx = rng.integers(len(groups), size=len(groups))
            vals.append(fn(pd.concat([groups[i].assign(**{cluster: j}) for j, i in enumerate(idx)],
                                     ignore_index=True)))
    vals = np.asarray(vals, float)
    vals = vals[np.isfinite(vals)]
    return float(np.std(vals, ddof=1)) if len(vals) > 5 else float("nan")


# ---------------------------------------------------------------------------------------------- catalog

POINT_STRATEGIES = ("S1 S2 S4 S6 S7 S11 S12 S13 S14 S15 S16 S18 S19 S20 S23 S24 S29 S30 S31 S32 S34 S35 S36 S37 "
                    "S38 S39 S41 S42 S43 S44 S45 S48 S49 S50 S51 S55 S56 S59").split()
FINAL_ESTIMANDS = "ATE ATT CATE LATE QTE DOSE_RESPONSE DTR CDE NDE NIE SPILLOVER PN".split()


@lru_cache
def assumption(aid: str) -> dict:
    a = catalog.assumptions().set_index("id").loc[aid]
    return {"id": aid, "assumption": a["assumption"], "status": a["status"]}


@lru_cache
def strategy_name(code: str) -> str:
    return catalog.strategy(code)["strategy"]


@lru_cache
def interference_id(code: str) -> str | None:
    """The id of a strategy's no-interference / no-spillover assumption, if it has one."""
    for a in catalog.strategy_assumptions(code):
        if a["assumption"].startswith(("No interference", "No spillovers")):
            return a["id"]
    return None


@lru_cache
def links(code: str) -> dict:
    """estimand -> 'main' | 'added' for the 12 final estimands (S48 -> DTR is kept as 'added')."""
    out = {}
    for key in FINAL_ESTIMANDS:
        c = catalog.candidates(key, final=True).get(code)
        if c and c["link"] in ("main", "added"):
            out[key] = c["link"]
    return out


def viol(aid: str, mechanism: str, term: str = "", shows: str = "description", **knobs) -> dict:
    """One violated assumption: what was done, the structural term, the parameter values, where it shows."""
    return {**assumption(aid), "mechanism": mechanism, "scm_term": term, "knobs": knobs, "shows_in": shows}


def absent(reason: str) -> dict:
    return {"kind": "absent", "reason": reason, "violations": []}


# What each strategy needs in the data. Used for `absent` records in worlds built on a different design.
NEEDS = {
    "S1": "a binary treatment assigned at random", "S2": "a multi-level dose assigned at random",
    "S4": "treatment randomized at two stages", "S6": "clusters with randomly assigned coverage",
    "S7": "a single treatment decision with recorded pre-treatment covariates",
    "S11": "a recorded exposure to other units' treatment", "S12": "a separate target population",
    "S13": "an experimental sample with a short-term surrogate and a second sample with the long-term outcome",
    "S14": "a mediator that carries the effect", "S15": "two proxies of the hidden confounder",
    "S16": "an instrument for a binary treatment", "S18": "an instrument for a binary treatment",
    "S19": "a continuous instrument for a binary treatment", "S20": "an encouragement with one-sided take-up",
    "S23": "a continuous instrument for a continuous dose", "S24": "an instrument for a binary treatment",
    "S29": "a score with a cutoff that sets treatment", "S30": "a score with a cutoff that shifts treatment",
    "S31": "a score with a cutoff that sets treatment", "S32": "a score with a cutoff that sets treatment",
    "S34": "treated and untreated groups observed before and after one treatment date",
    "S35": "units adopting treatment at different dates, with never-treated units",
    "S36": "an untreated subgroup inside the treated group", "S37": "groups whose treatment uptake changes over time",
    "S38": "a continuous dose with untreated units observed before and after",
    "S39": "treated and untreated groups observed before and after one treatment date",
    "S41": "one treated unit, a donor pool and a long pre-treatment series",
    "S42": "a long panel with untreated units", "S43": "a treated unit, a donor pool and a long pre-treatment series",
    "S44": "a long pre-treatment time series", "S45": "a treatment given at several times",
    "S48": "an assigned multi-stage strategy with recorded adherence",
    "S49": "a treatment and a mediator both assigned at random", "S50": "a mediator recorded after a single treatment",
    "S51": "a mediator recorded after a single treatment", "S55": "separate instruments for treatment and mediator",
    "S56": "a mediator and an earlier outcome measurement", "S59": "a binary outcome in experimental and observational samples",
}


def lacks(code: str, here: str) -> dict:
    """An `absent` record: the world's design does not contain what the strategy needs."""
    return absent(f"{here} The strategy needs {NEEDS[code]}.")


def finish(v: dict, out: dict) -> dict:
    """Turn lists of violations into holds / violated records and merge with the absent ones."""
    for c, lst in v.items():
        out[c] = {"kind": "violated" if lst else "holds", "violations": lst}
    missing = [c for c in POINT_STRATEGIES if c not in out]
    assert not missing, missing
    return {c: out[c] for c in POINT_STRATEGIES}


def simplex_weights(X, y, ridge=0.0):
    """argmin ||y - X w||^2  subject to  w >= 0, sum(w) = 1   (X: periods x donors)."""
    from scipy.optimize import nnls
    big = 1e3 * max(float(np.abs(X).max()), 1.0)
    A = np.vstack([X, big * np.ones((1, X.shape[1]))])
    b = np.concatenate([y, [big]])
    if ridge > 0:
        A = np.vstack([A, np.sqrt(ridge) * np.eye(X.shape[1])])
        b = np.concatenate([b, np.zeros(X.shape[1])])
    w = nnls(A, b)[0]
    return w / w.sum()

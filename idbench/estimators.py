"""Reference estimators used to verify items: the target strategy must recover the truth and each
decoy that has its data must miss it. All return a point estimate of the ATT unless noted."""

from __future__ import annotations

import numpy as np
import pandas as pd


def _ols_predict(X_fit: np.ndarray, y_fit: np.ndarray, X_new: np.ndarray) -> np.ndarray:
    A = np.column_stack([np.ones(len(X_fit)), X_fit])
    beta, *_ = np.linalg.lstsq(A, y_fit, rcond=None)
    return np.column_stack([np.ones(len(X_new)), X_new]) @ beta


def naive_difference(df, t, y):
    return df.loc[df[t] == 1, y].mean() - df.loc[df[t] == 0, y].mean()


def backdoor_att(df, t, y, covariates):
    """Regression imputation: fit E[Y | X, T=0] on controls, impute Y(0) for the treated."""
    c, tr = df[df[t] == 0], df[df[t] == 1]
    y0_hat = _ols_predict(c[covariates].to_numpy(), c[y].to_numpy(), tr[covariates].to_numpy())
    return float((tr[y].to_numpy() - y0_hat).mean())


def did_att(df, t, y, y_pre):
    d = df[y] - df[y_pre]
    return d[df[t] == 1].mean() - d[df[t] == 0].mean()


def itt(df, z, y):
    return df.loc[df[z] == 1, y].mean() - df.loc[df[z] == 0, y].mean()


def wald(df, z, t, y):
    """IV ratio. With no always-takers (T=0 whenever Z=0) it identifies the ATT."""
    return itt(df, z, y) / (df.loc[df[z] == 1, t].mean() - df.loc[df[z] == 0, t].mean())


def worst_case_att_bounds(df, t, y, lo, hi):
    """ATT = E[Y|T=1] - E[Y(0)|T=1], with E[Y(0)|T=1] anywhere in [lo, hi]."""
    m1 = df.loc[df[t] == 1, y].mean()
    return (m1 - hi, m1 - lo)


# ---------------------------------------------------------------- per-protocol effect (sustained adherence)

def _logit_fit_predict(X: np.ndarray, y: np.ndarray) -> np.ndarray:
    """P(y=1 | X) from a logistic regression fitted by Newton-Raphson (no regularisation)."""
    A = np.column_stack([np.ones(len(X)), X])
    beta = np.zeros(A.shape[1])
    for _ in range(50):
        p = 1 / (1 + np.exp(-np.clip(A @ beta, -30, 30)))
        W = p * (1 - p) + 1e-9
        step = np.linalg.solve(A.T @ (A * W[:, None]) + 1e-8 * np.eye(A.shape[1]), A.T @ (y - p))
        beta += step
        if np.abs(step).max() < 1e-8:
            break
    return 1 / (1 + np.exp(-np.clip(A @ beta, -30, 30)))


def per_protocol_ipw(df, z, adherence, history, y):
    """Inverse probability weighting for adherence (Hernán & Robins). Within each arm z, follow units while
    they adhere (A_k = z); at each period fit P(A_k = z | history_k) on units still adherent and weight
    full adherers by the product of inverse probabilities. Returns E[Y(z=1, adhere)] - E[Y(z=0, adhere)].

    adherence: list of period columns A_1..A_K; history: list of covariate lists, one per period."""
    means = {}
    for arm in (0, 1):
        d = df[df[z] == arm]
        w = np.ones(len(d))
        alive = np.ones(len(d), bool)
        for a_col, h_cols in zip(adherence, history):
            follows = (d[a_col].to_numpy() == arm)
            idx = np.where(alive)[0]
            p = _logit_fit_predict(d.iloc[idx][h_cols].to_numpy(float), follows[idx].astype(float))
            w[idx] /= np.clip(p, 1e-3, 1)
            alive &= follows
        yv = d[y].to_numpy(float)
        means[arm] = np.sum(w[alive] * yv[alive]) / np.sum(w[alive])
    return means[1] - means[0]


def naive_per_protocol(df, z, adherence, y):
    """Compare units who adhered throughout in each arm, without weighting."""
    full = {arm: (df[z] == arm) & (df[adherence] == arm).all(axis=1) for arm in (0, 1)}
    return df.loc[full[1], y].mean() - df.loc[full[0], y].mean()


def as_treated(df, adherence, y, covariates):
    """Compare units exposed in every period with units never exposed, adjusting for baseline covariates."""
    always, never = (df[adherence] == 1).all(axis=1), (df[adherence] == 0).all(axis=1)
    d = df[always | never].assign(_t=always[always | never].astype(int))
    return backdoor_att(d, "_t", y, covariates)


def regression_coef(df, y, columns, coef_of):
    """Coefficient sum for `coef_of` columns in an OLS of y on `columns`."""
    A = np.column_stack([np.ones(len(df)), df[columns].to_numpy(float)])
    beta, *_ = np.linalg.lstsq(A, df[y].to_numpy(float), rcond=None)
    return float(sum(beta[1 + columns.index(c)] for c in coef_of))


# ---------------------------------------------------------------- ATE under backdoor adjustment

def aipw_ate(T: np.ndarray, Y: np.ndarray, X_out: np.ndarray, X_ps: np.ndarray, clip: float = 0.01) -> float:
    """Augmented IPW (doubly robust) ATE: separate outcome regressions per arm on X_out, logistic propensity
    on X_ps."""
    T, Y = np.asarray(T, float), np.asarray(Y, float)
    m1 = _ols_predict(X_out[T == 1], Y[T == 1], X_out)
    m0 = _ols_predict(X_out[T == 0], Y[T == 0], X_out)
    e = np.clip(_logit_fit_predict(X_ps, T), clip, 1 - clip)
    return float(np.mean(m1 - m0 + T * (Y - m1) / e - (1 - T) * (Y - m0) / (1 - e)))


def ols_treatment_coef(T: np.ndarray, Y: np.ndarray, X: np.ndarray) -> float:
    """Coefficient on T in a linear, additive regression of Y on T and X."""
    A = np.column_stack([np.ones(len(T)), T, X])
    beta, *_ = np.linalg.lstsq(A, np.asarray(Y, float), rcond=None)
    return float(beta[1])


def first_stage_f(z: np.ndarray, t: np.ndarray) -> float:
    """F statistic for a single instrument in a regression of treatment on instrument."""
    z, t = np.asarray(z, float), np.asarray(t, float)
    A = np.column_stack([np.ones(len(z)), z])
    beta, *_ = np.linalg.lstsq(A, t, rcond=None)
    resid = t - A @ beta
    sigma2 = resid @ resid / (len(t) - 2)
    se = np.sqrt(sigma2 / np.sum((z - z.mean()) ** 2))
    return float((beta[1] / se) ** 2)


def bootstrap_se(fn, df: pd.DataFrame, reps: int = 300, seed: int = 0) -> float:
    rng = np.random.default_rng(seed)
    n = len(df)
    vals = [fn(df.iloc[rng.integers(0, n, n)]) for _ in range(reps)]
    return float(np.std(vals, ddof=1))

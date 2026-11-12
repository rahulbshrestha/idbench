"""A small structural causal model (SCM) with explicit equations, hidden variables and do-interventions.

Each node draws its noise from its own random stream (seeded by (seed, node index)), so sampling the
same seed with and without do(T=t) reuses every unit's exogenous noise. That gives each unit's
potential outcomes, from which the true estimand is computed exactly.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

import numpy as np
import pandas as pd


@dataclass
class Node:
    name: str
    f: Callable[[dict, np.random.Generator, int], np.ndarray]  # f(values so far, rng, n)
    eq: str  # human-readable structural equation
    observed: bool = True  # released in the dataset?
    column: str | None = None  # column name in the released dataset
    role: str | None = None  # treatment / outcome / instrument / covariate / pre_outcome / latent


class SCM:
    def __init__(self, nodes: list[Node]):
        self.nodes = nodes
        self.by_name = {n.name: n for n in nodes}

    def sample(self, n: int, seed: int, do: dict | None = None) -> pd.DataFrame:
        do = do or {}
        v: dict[str, np.ndarray] = {}
        for i, node in enumerate(self.nodes):
            if node.name in do:
                v[node.name] = np.full(n, float(do[node.name]))
            else:
                rng = np.random.default_rng([seed, i])
                v[node.name] = np.asarray(node.f(v, rng, n), dtype=float)
        return pd.DataFrame(v)

    def potential_outcomes(self, n: int, seed: int, treatment: str, outcome: str) -> pd.DataFrame:
        """Natural values plus Y(1) and Y(0) for the same units (same exogenous noise)."""
        nat = self.sample(n, seed)
        nat["Y1"] = self.sample(n, seed, do={treatment: 1})[outcome]
        nat["Y0"] = self.sample(n, seed, do={treatment: 0})[outcome]
        return nat

    def release(self, df: pd.DataFrame, id_col: str = "unit_id") -> pd.DataFrame:
        """The dataset a model sees: observed nodes only, renamed to their public column names."""
        cols = [n for n in self.nodes if n.observed]
        out = df[[n.name for n in cols]].rename(columns={n.name: n.column or n.name for n in cols})
        for col in out.columns:  # write whole-number columns (binary flags, ages, scores) as integers
            if np.all(np.mod(out[col].to_numpy(), 1) == 0):
                out[col] = out[col].astype(int)
        out.insert(0, id_col, np.arange(1, len(out) + 1))
        return out

    def columns(self, role: str) -> list[str]:
        return [n.column or n.name for n in self.nodes if n.observed and n.role == role]

    def describe(self) -> list[dict]:
        return [{"node": n.name, "equation": n.eq, "observed": n.observed, "column": n.column, "role": n.role}
                for n in self.nodes]

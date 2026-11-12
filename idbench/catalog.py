"""Read the ground truth in data/ground_truth: estimands.csv, strategies.csv, assumptions.csv
(see its README for the schema)."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
GT = ROOT / "data" / "ground_truth"
LINKS = ("main", "added", "bounds")


def _split(cell: str) -> list[str]:
    return [x for x in cell.split(";") if x]


@lru_cache
def estimands() -> pd.DataFrame:
    return pd.read_csv(GT / "estimands.csv", dtype=str).fillna("")


@lru_cache
def strategies() -> pd.DataFrame:
    return pd.read_csv(GT / "strategies.csv", dtype=str).fillna("")


@lru_cache
def assumptions() -> pd.DataFrame:
    return pd.read_csv(GT / "assumptions.csv", dtype=str).fillna("")


def estimand(key: str) -> dict:
    return estimands().set_index("key").loc[key].to_dict()


def strategy(code: str) -> dict:
    return strategies().set_index("code").loc[code].to_dict()


def candidates(key: str) -> dict[str, dict]:
    """Every strategy the ground truth links to this estimand: code -> {link, local, strategy}."""
    row, names = estimand(key), strategies().set_index("code")["strategy"]
    out = {}
    for link in LINKS:
        local = set(_split(row[f"{link}_local"]))
        for code in _split(row[f"{link}_strategies"]):
            out[code] = {"link": link, "local": code in local, "strategy": names[code]}
    return out


def strategy_assumptions(code: str) -> list[dict]:
    a = assumptions()
    return a[a["code"] == code].to_dict("records")

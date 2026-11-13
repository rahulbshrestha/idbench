"""Build the final, non-overlapping design from the full catalog:

    data/ground_truth/estimands_final.csv   12 estimands, no two of which answer the same causal question
    data/ground_truth/strategies_final.csv  every strategy linked to them, with links recomputed

The 12 were chosen so that each pair differs in population or in quantity. Dropped estimands are either special
cases or relabelings of a kept one (listed in `absorbs`), or are niche. Some strategies whose estimand was dropped are
reattached to a kept estimand so the benchmark keeps those designs (listed in `reattached`).
assumptions.csv is unchanged: assumptions are keyed by strategy code.

    python -m idbench.final_design
"""

from __future__ import annotations

import pandas as pd

from . import catalog, logs

FINAL = ["ATE", "ATT", "CATE", "LATE", "QTE", "DOSE_RESPONSE", "DTR", "CDE", "NDE", "NIE", "SPILLOVER", "PN"]

# Strategies moved from a dropped estimand to a kept one: estimand -> [(code, link, local, came_from)]
REATTACH = {
    "CATE": [("S29", "added", True, "ATE_CUTOFF"), ("S31", "added", True, "ATE_CUTOFF")],
    "LATE": [("S30", "added", True, "LATE_CUTOFF")],
    "DTR": [("S48", "added", False, "PER_PROTOCOL")],
    "ATT": [("S44", "added", False, "SINGLE_UNIT")],
}

# How a causal question signals this estimand rather than a neighbouring one.
FEATURE = {
    "ATE": "Whole population; binary treatment; everyone treated vs no one treated.",
    "ATT": "Only those who actually received the treatment (including one treated unit, or one adoption cohort).",
    "CATE": "A subgroup defined by pre-treatment covariates, including units exactly at the threshold of an "
            "assignment rule.",
    "LATE": "Those whose treatment was changed by an instrument, encouragement, cutoff or policy change "
            "(compliers or switchers); the question names what changed their treatment.",
    "QTE": "A percentile of the outcome distribution, not its mean.",
    "DOSE_RESPONSE": "A continuous or multi-valued treatment; average outcome at each level.",
    "DTR": "Two or more decision points; compares strategies over time (always vs never, rule-based, or "
           "following an assigned protocol).",
    "CDE": "The mediator is set to one fixed value for everyone.",
    "NDE": "The effect that does not go through the mediator; the mediator stays at its natural untreated value.",
    "NIE": "The part of the effect that goes through the mediator.",
    "SPILLOVER": "Other people's treatment, with the person's own treatment held at untreated.",
    "PN": "One treated case that had the outcome: would it have been avoided without treatment?",
}

# Dropped estimands that are special cases or relabelings of the kept one: questions of that kind map here.
ABSORBS = {
    "ATE": "ITT (treatment = the offer); SURVIVAL (outcome = event by time t); TOTAL_INTERFERENCE and "
           "DIRECT_INTERFERENCE (no interference); ATO (constant propensity); PNS (monotone binary outcome)",
    "ATT": "ATT_GT (one adoption cohort and period); SINGLE_UNIT (one treated unit)",
    "CATE": "ATE_CUTOFF (subgroup S = c); INTERACTION when the second exposure is only observed",
    "LATE": "LATE_CUTOFF (compliers at the cutoff); PSE with strata defined by treatment uptake; "
            "effect among switchers (fuzzy DiD)",
    "DOSE_RESPONSE": "INCREMENTAL_DOSE (the slope of the curve)",
    "DTR": "SUSTAINED_REGIME (static rules); PER_PROTOCOL (static regime that includes trial assignment)",
    "NIE": "PATH_SPECIFIC with a single mediator",
}

NOTES = {
    "CATE": "S29 and S31 (from ATE_CUTOFF) identify the CATE only at the cutoff value (local).",
    "LATE": "S37 (fuzzy DiD) identifies the effect among switchers; S30 (fuzzy RDD) among compliers at the cutoff. "
            "Both are local: the causal question must name that population.",
    "DTR": "Requires at least two decision points; one-period contrasts are ATE or CATE. S48 (from PER_PROTOCOL) "
           "covers static regimes inside a randomized trial.",
    "ATT": "S44 (from SINGLE_UNIT) applies when one unit or one cohort is treated and observed over time.",
}

LINKS = ("main", "added", "bounds")


def _split(cell: str) -> list[str]:
    return [x for x in cell.split(";") if x]


def build_estimands() -> pd.DataFrame:
    full = catalog.estimands().set_index("key")
    rows = []
    for i, key in enumerate(FINAL, 1):
        r = full.loc[key].to_dict()
        links = {l: _split(r[f"{l}_strategies"]) for l in LINKS}
        local = {l: _split(r[f"{l}_local"]) for l in LINKS}
        moved = []
        for code, link, is_local, src in REATTACH.get(key, []):
            links[link].append(code)
            if is_local:
                local[link].append(code)
            moved.append(f"{code} from {src}")
        for l in LINKS:
            r[f"{l}_strategies"] = ";".join(links[l])
            r[f"{l}_local"] = ";".join(local[l])
        r["notes"] = " ".join(x for x in (r["notes"], NOTES.get(key, "")) if x)
        rows.append({"key": key, **r, "row": i, "row_full": full.index.get_loc(key) + 1,
                     "distinguishing_feature": FEATURE[key], "absorbs": ABSORBS.get(key, ""),
                     "reattached": "; ".join(moved)})
    cols = ["key", "row", "row_full"] + [c for c in full.columns if c != "row"] + \
           ["distinguishing_feature", "absorbs", "reattached"]
    return pd.DataFrame(rows)[cols]


def build_strategies(est: pd.DataFrame) -> pd.DataFrame:
    links = {}  # code -> {link: [keys], link_local: [keys]}
    for r in est.itertuples():
        for l in LINKS:
            loc = set(_split(getattr(r, f"{l}_local")))
            for code in _split(getattr(r, f"{l}_strategies")):
                d = links.setdefault(code, {f"{x}{s}": [] for x in LINKS for s in ("_for", "_for_local")})
                d[f"{l}_for"].append(r.key)
                if code in loc:
                    d[f"{l}_for_local"].append(r.key)
    full = catalog.strategies()
    out = full[full["code"].isin(links)].copy()
    for col in [f"{x}{s}" for x in LINKS for s in ("_for", "_for_local")]:
        out[col] = out["code"].map(lambda c: ";".join(links[c][col]))
    out["n_final_estimands"] = out["code"].map(lambda c: len(set(sum((links[c][f"{l}_for"] for l in LINKS), []))))
    return out.reset_index(drop=True)


def main():
    logs.start("final_design", outputs=str(catalog.GT))
    est = build_estimands()
    strat = build_strategies(est)
    est.to_csv(catalog.GT / "estimands_final.csv", index=False)
    strat.to_csv(catalog.GT / "strategies_final.csv", index=False)
    point = sum(len(_split(r.main_strategies)) + len(_split(r.added_strategies)) for r in est.itertuples())
    print(f"estimands_final.csv: {len(est)} estimands, {point} point-identifying links")
    print(f"strategies_final.csv: {len(strat)} strategies "
          f"(of {len(catalog.strategies())}); {sum(strat.bounds_for.ne('') & strat.main_for.eq('') & strat.added_for.eq(''))} bounds-only")


if __name__ == "__main__":
    main()

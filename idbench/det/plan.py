"""The deterministic world plan.

single: every point-identification strategy (main and added-assumption links to the 12 final estimands, no bounds)
        x 10 replicates = 38 x 10 = 380 worlds. In each, the target holds and every other strategy is violated,
        absent (the data lack what it needs) or logically entailed by the target (listed with the reason).
multi:  10 worlds per estimand in which 2-3 strategies hold by design. PN has a single strategy (S59), so no
        multi-strategy PN world is possible: 11 x 10 = 110 worlds.

Each replicate gets a different domain (all 10 domains per strategy), a different estimand where the strategy
serves several, and a different decoy violation from each family's menu.

    python -m idbench.det.plan          # writes data/worlds_det/plan.csv
"""

from __future__ import annotations

import zlib

import pandas as pd

from .. import catalog
from .common import POINT_STRATEGIES
from .skins import DOMAINS

REPS = 10
HARD_REPS = 5  # hard-tier base worlds per strategy / estimand
OUT = catalog.ROOT / "data" / "worlds_det"

ARCHE = {**{c: "xs" for c in "S1 S7 S12 S13 S14 S15 S16 S18 S19 S20 S24 S29 S30 S31 S32 S34 S36 S37 S39 S49 S50 "
                               "S51 S55 S56 S59".split()},
         **{c: "dose" for c in ("S2", "S23", "S38")}, **{c: "seq" for c in ("S4", "S45", "S48")},
         **{c: "cluster" for c in ("S6", "S11")}, **{c: "panel" for c in ("S35", "S41", "S42", "S43", "S44")}}
assert set(ARCHE) == set(POINT_STRATEGIES)

# Strategy sets that hold together, per estimand (archetype, strategies). Rotated over the 10 replicates.
MULTI = {
    "ATE": [("xs", ["S7", "S18"]), ("xs", ["S1", "S7"]), ("xs", ["S7", "S14"]), ("xs", ["S7", "S39"])],
    "ATT": [("xs", ["S7", "S34"]), ("xs", ["S1", "S7", "S34"])],
    "CATE": [("xs", ["S1", "S7"]), ("xs", ["S29", "S31"])],
    "LATE": [("xs", ["S16", "S30"])],
    "QTE": [("xs", ["S1", "S7"]), ("xs", ["S7", "S24"])],
    "DOSE_RESPONSE": [("dose", ["S2", "S7"]), ("dose", ["S7", "S23"]), ("dose", ["S7", "S38"])],
    "DTR": [("seq", ["S4", "S45"]), ("seq", ["S45", "S48"])],
    "CDE": [("xs", ["S49", "S50"]), ("xs", ["S50", "S55"])],
    "NDE": [("xs", ["S51", "S55"]), ("xs", ["S51", "S56"])],
    "NIE": [("xs", ["S51", "S55"]), ("xs", ["S51", "S56"])],
    "SPILLOVER": [("cluster", ["S6", "S11"])],
}
# Strategies that a combination implies although no single member does (with the reason).
MULTI_ALLOWED = {
    ("S7", "S14"): {
        "S50": "Treatment unconfounded given covariates (S7) plus an unconfounded mediator (front-door) is sequential "
               "ignorability, which identifies the controlled direct effect.",
        "S51": "The same two no-confounding conditions, with no treatment-induced mediator-outcome confounder, "
               "identify the natural effects."},
    ("S16", "S30"): {
        "S32": "With constant effects, the effect at the cutoff equals the effect everywhere."},
}

MULTI_NOTE = {"PN": "Only S59 identifies PN among the point strategies, so a world with 2-3 valid strategies for PN "
                    "cannot be built."}


def seed_of(world_id: str) -> int:
    return zlib.crc32(world_id.encode())


def target_estimands(arche: str, code: str) -> list[str]:
    from importlib import import_module
    return import_module(f".{arche}", __package__).TARGETS[code]["estimands"]


MODE_KEY = {"dose": "d_mode", "seq": "mode", "cluster": "mode", "panel": "mode"}
VMODES = ["dataonly", "full"]  # every world comes in both versions: data-only violations, and data + description


def compatible(arche: str, codes: list[str], estimand: str) -> list[str]:
    """Stories that can carry these target strategies (their roles and design modes)."""
    from copy import deepcopy
    from importlib import import_module

    from .common import Jitter
    from .stories import STORIES
    from .storyworld import fit_xs
    mod = import_module(f".{arche}", __package__)
    k0 = mod.configure(codes, Jitter(1), 0)[0] if codes else mod.defaults(Jitter(1))
    out = []
    for s in STORIES:
        if s["arche"] != arche:
            continue
        if arche == "xs":
            try:
                fit_xs(mod, deepcopy(k0), s, estimand, codes, Jitter(1), 1)
            except ValueError:
                continue
        elif k0[MODE_KEY[arche]] not in s["modes"]:
            continue
        out.append(s["id"])
    return out


from .stories import BY_ID  # noqa: E402


class _Picker:
    """Deterministic story choice: least-used story first, then least-used topic, then a fixed order."""

    def __init__(self):
        from collections import Counter

        from .stories import BY_ID
        self.by_id, self.n_story, self.n_topic = BY_ID, Counter(), Counter()

    def pick(self, options: list[str], salt: str) -> str:
        best = min(options, key=lambda s: (self.n_story[s], self.n_topic[self.by_id[s]["topic"]],
                                           zlib.crc32((salt + s).encode())))
        self.n_story[best] += 1
        self.n_topic[self.by_id[best]["topic"]] += 1
        return best


def build() -> pd.DataFrame:
    rows, picker = [], _Picker()
    for code in POINT_STRATEGIES:
        ests = target_estimands(ARCHE[code], code)
        for rep in range(REPS):
            est = ests[rep % len(ests)]
            opts = compatible(ARCHE[code], [code], est)
            if not opts:
                raise RuntimeError(f"no story can carry {code} for {est}")
            base = f"s_{code}_{rep:02d}"
            story = picker.pick(opts, base)
            for vm in VMODES:
                rows.append(dict(world_id=f"{base}_{vm}", base_id=base, set="single", archetype=ARCHE[code],
                                 strategies=code, estimand=est, story=story, domain=story, mode=vm, rep=rep,
                                 seed=seed_of(base)))
    for est, combos in MULTI.items():
        for rep in range(REPS):
            arche, codes = combos[rep % len(combos)]
            opts = compatible(arche, codes, est)
            if not opts:
                raise RuntimeError(f"no story can carry {codes} for {est}")
            base = f"m_{est}_{rep:02d}"
            story = picker.pick(opts, base)
            for vm in VMODES:
                rows.append(dict(world_id=f"{base}_{vm}", base_id=base, set="multi", archetype=arche,
                                 strategies="+".join(codes), estimand=est, story=story, domain=story, mode=vm,
                                 rep=rep, seed=seed_of(base)))
    from .storyworld import NONID_EST, NONID_NEEDS
    for est in NONID_EST:
        opts = [s for s in compatible("xs", [], est)
                if all(r in BY_ID[s]["roles"] for r in NONID_NEEDS.get(est, []))]
        for rep in range(REPS):
            base = f"n_{est}_{rep:02d}"
            story = picker.pick(opts, base)
            for vm in VMODES:
                rows.append(dict(world_id=f"{base}_{vm}", base_id=base, set="nonid", archetype="xs", strategies="",
                                 estimand=est, story=story, domain=story, mode=vm, rep=rep, seed=seed_of(base)))
    for r in rows:
        r.setdefault("tier", "standard")
    # hard tier: cross-sectional worlds only (smaller samples, nonlinear confounding, subtler violations, vaguer facts)
    for code in [c for c in POINT_STRATEGIES if ARCHE[c] == "xs"]:
        ests = target_estimands("xs", code)
        for rep in range(HARD_REPS):
            est = ests[rep % len(ests)]
            base = f"hs_{code}_{rep:02d}"
            story = picker.pick(compatible("xs", [code], est), base)
            for vm in VMODES:
                rows.append(dict(world_id=f"{base}_{vm}", base_id=base, set="single", archetype="xs", strategies=code,
                                 estimand=est, story=story, domain=story, mode=vm, rep=rep, seed=seed_of(base),
                                 tier="hard"))
    for est, combos in MULTI.items():
        combos = [c for c in combos if c[0] == "xs"]
        for rep in range(HARD_REPS if combos else 0):
            arche, codes = combos[rep % len(combos)]
            base = f"hm_{est}_{rep:02d}"
            story = picker.pick(compatible(arche, codes, est), base)
            for vm in VMODES:
                rows.append(dict(world_id=f"{base}_{vm}", base_id=base, set="multi", archetype=arche,
                                 strategies="+".join(codes), estimand=est, story=story, domain=story, mode=vm, rep=rep,
                                 seed=seed_of(base), tier="hard"))
    for est in NONID_EST:
        opts = [s for s in compatible("xs", [], est) if all(r in BY_ID[s]["roles"] for r in NONID_NEEDS.get(est, []))]
        for rep in range(HARD_REPS):
            base = f"hn_{est}_{rep:02d}"
            story = picker.pick(opts, base)
            for vm in VMODES:
                rows.append(dict(world_id=f"{base}_{vm}", base_id=base, set="nonid", archetype="xs", strategies="",
                                 estimand=est, story=story, domain=story, mode=vm, rep=rep, seed=seed_of(base),
                                 tier="hard"))
    return pd.DataFrame(rows)


def main():
    from .. import logs
    logs.start("det_plan")
    p = build()
    OUT.mkdir(parents=True, exist_ok=True)
    p.to_csv(OUT / "plan.csv", index=False)
    print(p.groupby(["tier", "set"]).size().to_string())
    print(p.groupby(["set", "estimand"]).size().unstack(0).fillna(0).astype(int).to_string())
    from .stories import BY_ID
    one = p[p["mode"] == "full"]
    print("stories used:", one.story.nunique(), "/ 100;  worlds per topic:",
          one.story.map(lambda s: BY_ID[s]["topic"]).value_counts().to_dict())
    for k, v in MULTI_NOTE.items():
        print(f"note: {k}: {v}")
    print(f"wrote {OUT / 'plan.csv'}")
    logs.note(n_worlds=len(p))


if __name__ == "__main__":
    main()

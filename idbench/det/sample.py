"""Stratified evaluation sample that extends an existing sample to N worlds while matching the full dataset.

Strata (world level):
    single-strategy worlds: tier x version x target strategy
    multi / non-identified: tier x set x version x estimand
Each stratum's target is its share of the full 1,550 worlds times N. The worlds already in the base sample count
toward the targets; the new worlds fill each stratum's shortfall (largest-remainder allocation of the remaining
slots, capped by what the stratum has left). New picks exclude worlds with hidden violations
(record.hidden_violations); among equal candidates, a world whose other version is already in the sample comes first
(more matched pairs), then a fixed seeded order.

    python -m idbench.det.sample --n 500 --base 200
Writes data/worlds_det/sample_<n>.txt (one "set/world_id" per line; the base sample's worlds first, in their order)
and prints the balance against the full set.
"""

from __future__ import annotations

import argparse
import json
import random

import pandas as pd

from .evaluate import WORLDS, worlds


def all_worlds() -> pd.DataFrame:
    rows = []
    for w in worlds():
        r = json.loads((w / "record.json").read_text())
        target = next((c for c, s in r["strategies"].items() if s["kind"] == "target"), None)
        tier = r.get("tier", "standard")
        key = (tier, r["mode"], "single", target) if r["set"] == "single" else (tier, r["mode"], r["set"], r["estimand"])
        rows.append({"path": f"{w.parent.name}/{w.name}", "world": w.name,
                     "base": w.name.rsplit("_", 1)[0], "tier": tier, "kind": r["set"], "mode": r["mode"],
                     "estimand": r["estimand"], "archetype": r["archetype"], "target": target,
                     "topic": r["story"]["topic"], "stratum": "|".join(map(str, key)),
                     "hidden": bool(r.get("hidden_violations"))})
    return pd.DataFrame(rows)


def allocate(target: pd.Series, have: pd.Series, avail: pd.Series, need: int) -> pd.Series:
    """Give `need` new slots to strata in proportion to their remaining shortfall (target - have), capped by what is
    available; once every shortfall is met, spread the rest by target size."""
    have = have.reindex(target.index, fill_value=0)
    avail = avail.reindex(target.index, fill_value=0)
    short = (target - have).clip(lower=0)
    alloc = pd.Series(0, index=target.index)
    while alloc.sum() < need:
        left = need - alloc.sum()
        room = (avail - alloc).clip(lower=0)
        if room.sum() == 0:
            break
        w = short.where(room > 0, 0)
        if w.sum() <= 0:
            w = target.where(room > 0, 0)
        share = w / w.sum() * left
        add = share.astype(int).clip(upper=room)
        rem = left - add.sum()
        for st in (share - share.astype(int)).sort_values(ascending=False).index:
            if rem <= 0:
                break
            if add[st] < room[st]:
                add[st] += 1
                rem -= 1
        alloc += add
        short = (short - add).clip(lower=0)
    return alloc


def extend(base_paths: list[str], n: int, seed: int = 20261116) -> tuple[list[str], pd.DataFrame]:
    full = all_worlds()
    full["coarse"] = full.tier + "|" + full["mode"] + "|" + full.kind
    have = full[full.path.isin(base_paths)]
    pool = full[~full.path.isin(base_paths) & ~full.hidden]
    # level 1: tier x version x set matches the full set as closely as the base allows
    coarse = allocate(full.groupby("coarse").size() / len(full) * n, have.groupby("coarse").size(),
                      pool.groupby("coarse").size(), n - len(have))
    rng = random.Random(seed)
    bases_in = set(have.base)
    new = []
    for c, q in coarse[coarse > 0].items():
        # level 2: within the group, estimand / target strategy in proportion to the full set
        fg, hg, pg = full[full.coarse == c], have[have.coarse == c], pool[pool.coarse == c]
        tot = len(hg) + q
        fine = allocate(fg.groupby("stratum").size() / len(fg) * tot, hg.groupby("stratum").size(),
                        pg.groupby("stratum").size(), q)
        for st, k in fine[fine > 0].items():
            g = pg[pg.stratum == st].copy()
            g["pair"] = [-(b in bases_in) for b in g.base]
            g["rnd"] = [rng.random() for _ in range(len(g))]
            new += list(g.sort_values(["pair", "rnd"]).head(k).path)
    return list(base_paths) + new, full


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--n", type=int, default=500)
    ap.add_argument("--base", type=int, default=200, help="keep baselines.sample(<base>) as the first worlds")
    a = ap.parse_args()
    from .baselines import sample
    base_paths = [f"{w.parent.name}/{w.name}" for w in sample(a.base)]
    paths, full = extend(base_paths, a.n)
    out = WORLDS / f"sample_{a.n}.txt"
    out.write_text("\n".join(paths) + "\n")
    s = full.set_index("path").loc[paths].reset_index()
    pairs = s.groupby("base").size().eq(2).sum()
    print(f"wrote {out}: {len(paths)} worlds = {a.base} kept + {len(paths) - a.base} new; "
          f"matched version pairs: {pairs}; hidden-violation worlds: {int(s.hidden.sum())} (all from the base)")
    for col in ["tier", "kind", "mode", "estimand", "archetype", "topic"]:
        t = pd.concat({"full %": full[col].value_counts(normalize=True) * 100,
                       "sample %": s[col].value_counts(normalize=True) * 100,
                       "sample n": s[col].value_counts()}, axis=1).fillna(0).round(1)
        print(f"\n{col}\n{t.to_string()}")
    print(f"\nsingle-strategy targets covered: {s[s.kind == 'single'].target.nunique()} of "
          f"{full[full.kind == 'single'].target.nunique()}")


if __name__ == "__main__":
    main()

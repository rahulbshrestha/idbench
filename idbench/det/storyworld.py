"""Story-based worlds: fit an archetype world to a study story, and the two violation modes.

in play   the strategies that could answer the question: those linked to the estimand in the catalog, plus the
          naive ones (S1 randomization, S7 adjustment), plus the targets. Only their variables are released, and
          only their violations are recorded and described. Every other strategy is absent ("identifies a
          different estimand" or "the data lack ..."), so a world carries no unrelated traps.
extras    10-20 columns per cross-sectional world: the story's own roles, plus recorded confounders (they drive
          treatment and outcome, so adjustment needs them), irrelevant baseline covariates, and one post-treatment
          measure (moved by treatment and the outcome: a bad control). Names come from the story topic's pool.
modes     full      violations are injected as before and shown in the data and/or the description; exactly
                    one strategy (plus logical entailments) holds.
          dataonly  every violation that only words could reveal is switched off in the SCM; violations visible
                    in the data stay. The description states design facts only. Several strategies may hold: the
                    record lists all of them.
"""

from __future__ import annotations

import math

import numpy as np

from .common import POINT_STRATEGIES, absent, links
from .stories import BY_ID, EXTRAS

NAIVE = ["S1", "S7"]

# knobs whose violations only words can reveal; dataonly mode sets them to 0
NEUTRAL = ["t_u", "z_u", "y_z", "defier", "y_e", "tau_x2", "tau_u", "tau_r", "tau_rank", "b_tm", "utrend", "ant",
           "trend_r", "m_w", "m_u", "l_t", "y_z2", "y_p1", "tau", "trend_ab", "g_trend", "shock", "drift",
           "d_u", "g_u"]


HARD_N = 1500  # rows in a hard-tier cross-sectional world


def harden(k: dict, J) -> dict:
    """Hard tier (cross-sectional worlds): subtler violations, nonlinear confounding. Every violation stays a true
    assumption failure, only smaller: half-size exclusion, confounding, trend, anticipation and cutoff effects, and
    rare score manipulation. Nonlinear terms enter treatment and both outcome periods (so DiD stays valid)."""
    k["hard"] = True
    for kn in ("y_z", "z_u", "utrend", "ant", "y_e", "trend_r", "y_p1", "g_trend", "trend_ab", "t_u", "m_w", "m_u"):
        if k.get(kn):
            k[kn] = 0.5 * k[kn]
    if k.get("manip"):
        k["manip"] = J(0.25, 0.1)
    k["nl_t"], k["nl_y"] = J(0.5), J(0.8)
    return k


def in_play(estimand: str, codes: list[str]) -> list[str]:
    return [c for c in POINT_STRATEGIES if c in codes or c in NAIVE or estimand in links(c)]


def _available(story: dict, k: dict) -> set[str]:
    """Model variables the story can supply under this world's design."""
    r = set(story["roles"])
    av = {x for x in ("R", "Ypre", "M", "L", "Z2", "P1", "P2", "A", "B", "G", "Tpre") if x in r}
    if ("Z" in r and k["z_kind"] == "binary") or ("Zc" in r and k["z_kind"] == "cont"):
        av.add("Z")
    samp = {"transport": "S_tr", "surrogate": "S_sur", "pn": "S_pn"}.get(k["sample"])
    if samp and samp in r:
        av.add("S")
    return av


def fit_xs(mod, k: dict, story: dict, estimand: str, codes: list[str], J, seed: int) -> dict:
    """Release only the in-play strategies' variables, neutralise unreleased designs, add the extras."""
    av = _available(story, k)
    k["z_natural"] = story.get("z_natural", False)
    play = in_play(estimand, codes)
    rel = set()
    for c in play:
        need = mod.NEED_ROLES.get(c, [])
        if all(x in av for x in need):
            rel |= set(need)
        elif c in codes:
            raise ValueError(f"story {story['id']} cannot carry target {c}: lacks {set(need) - av}")
    if k["t_mode"] in ("sharp",):
        rel.add("R")
    if "R" not in rel:  # an unreleased cutoff must not confound: drop its effect on treatment
        k.update(t_e=0.0, manip=0.0, y_e=0.0, trend_r=0.0, tau_r=0.0)
    # an unreleased variable must not reach the outcome on its own (it would be a hidden confounder or trend)
    if "Z" not in rel:
        k.update(y_z=0.0, z_u=0.0)
    if "Z2" not in rel:
        k.update(y_z2=0.0)
    if "P1" not in rel:
        k.update(y_p1=0.0)
    if "M" in rel and "L" in av:
        rel.add("L")
    k["released"] = sorted(rel)
    # extras: total columns drawn in [10, 18]
    rng = np.random.default_rng([seed, 77])
    base = len(mod.observed(k))
    taken0 = {v.split("|")[0] for v in story["roles"].values() if isinstance(v, str)}
    room = len([e for e in EXTRAS[story["topic"]]["pre"] if e.split("|")[0] not in taken0]) + 1
    n_extra = min(room, max(3, int(rng.integers(10, 19)) - base))
    n_conf = math.ceil((n_extra - 1) / 2)
    n_noise = n_extra - 1 - n_conf
    k["c_t"] = [J(0.4) * (1 if i % 2 == 0 else -1) for i in range(n_conf)]
    k["c_y"] = [J(0.5) for _ in range(n_conf)]
    k["n_noise"], k["collider"] = n_noise, True
    taken = {v.split("|")[0] for v in story["roles"].values() if isinstance(v, str)}
    pool = [e for e in EXTRAS[story["topic"]]["pre"] if e.split("|")[0] not in taken]
    pool = [pool[i] for i in rng.permutation(len(pool))]
    pre_names = [f"C{j + 1}" for j in range(n_conf)] + [f"N{j + 1}" for j in range(n_noise)]
    if len(pool) < len(pre_names):
        raise ValueError(f"extras pool too small for {story['id']}")
    post = [e for e in EXTRAS[story["topic"]]["post"] if e.split("|")[0] not in taken][0]
    k["extra_roles"] = {**dict(zip(pre_names, pool)), "K": post}
    k["binary_extras"] = [nm for nm, e in zip(pre_names, pool) if len(e.split("|")) < 5]
    return k


def restrict(a: dict, estimand: str, codes: list[str]) -> dict:
    """Strategies outside play are absent: they answer a different question."""
    play = set(in_play(estimand, codes))
    for c in POINT_STRATEGIES:
        if c not in play and a[c]["kind"] != "absent":
            ests = ", ".join(sorted(links(c))) or "none of the final estimands"
            a[c] = absent(f"Identifies a different estimand ({ests}), not the one asked for.")
    return a


# violations the description states as design facts (how treatment and the mediator were chosen), so they are
# knowable in dataonly worlds even though the data cannot show them
DESIGN_STATED = {"S1.2", "S49.2", "S56.2", "S7.2", "S50.2", "S51.2", "S50.3", "S51.3", "S14.5",
                 # stated by the other archetypes' design paragraphs: assignment of dose / stages / arms, measurement
                 # timing of time-varying confounders, and cluster structure with others' treatment recorded
                 "S2.2", "S4.2", "S48.2", "S7.3", "S1.7", "S7.6", "S6.2"}


def hidden(a: dict, play: list[str]) -> dict:
    """In-play strategies whose every violation is invisible: not in the data, not stated as a design fact."""
    out = {}
    for c in play:
        r = a[c]
        if r["kind"] == "violated" and not any("data" in v["shows_in"] or v["id"] in DESIGN_STATED
                                               for v in r["violations"]):
            out[c] = [v["id"] for v in r["violations"]]
    return out


def drop_unprovable(mod, k: dict, play: list[str]) -> list[str]:
    """dataonly, non-identified: a two-period DiD that could only fail invisibly is made absent by not releasing
    the earlier outcome (the question never needs it). Returns the roles withheld."""
    h = hidden(mod.assess(k), play)
    if any(c in h for c in ("S34", "S39", "S56")) and "Ypre" in k["released"]:
        k["released"] = [r for r in k["released"] if r != "Ypre"]
        return ["Ypre"]
    return []


NONID_EST = ["ATE", "ATT", "CATE", "LATE", "QTE", "CDE", "NDE", "NIE"]
NONID_NEEDS = {"LATE": ["Z"], "CDE": ["M"], "NDE": ["M"], "NIE": ["M"]}


def configure_nonid(mod, J, rep: int, estimand: str) -> tuple[dict, dict]:
    """No target: the baseline observational world, with one violation per design family. Data-visible
    violations are preferred (weak instrument, no jump or manipulation at the cutoff); a LATE question needs a
    working first stage, so there the instrument breaks exclusion instead."""
    k = mod.defaults(J)
    iv = "excl" if estimand == "LATE" else "weak"
    rd = ["nojump", "manip"][rep % 2]
    for fam, opt in (("iv", iv), ("rd", rd), ("did", "trend")):
        mod.MENUS[fam][opt](k, J)
    return k, {"iv": iv, "rd": rd, "did": "trend"}


def strip(mod, k: dict, codes: list[str], play: list[str], nonid: bool = False) -> dict:
    """dataonly: switch off every violation that does not show in the data, except what the targets need (e.g.
    proximal inference needs the hidden confounder its proxies measure). Returns {knob: old value}."""
    off, keep = {}, set()

    def targets_hold(kk):  # targets still hold; in a non-identified world, still nothing in play holds
        a = mod.assess(kk)
        if nonid:
            return not any(a[c]["kind"] == "holds" for c in play)
        return all(a[c]["kind"] == "holds" for c in codes)
    while True:
        changed = False
        a_now = mod.assess(k)
        for v in (x for c in play for x in a_now[c].get("violations", [])):  # only strategies in play
            if True:
                if "data" in v["shows_in"]:
                    continue
                for kn in v["knobs"]:
                    if (kn not in NEUTRAL or kn in keep or kn not in k or not isinstance(k[kn], (int, float))
                            or not k[kn] or (kn == "tau" and getattr(mod, "NAME", "") != "xs")):
                        continue
                    old_v, k[kn] = k[kn], 0.0
                    if targets_hold(k):
                        off[kn] = old_v
                        changed = True
                    else:
                        k[kn] = old_v
                        keep.add(kn)
        if not changed:
            return off


def story_of(row: dict) -> dict | None:
    sid = row.get("story")
    return BY_ID[sid] if isinstance(sid, str) and sid else None

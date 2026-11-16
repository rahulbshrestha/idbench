"""Build, verify and release the deterministic worlds. No language model is involved at any step.

    python -m idbench.det.generate                       # all 490 worlds (380 single + 110 multi), 8 workers
    python -m idbench.det.generate --set single --only S7 S16
    python -m idbench.det.generate --ids s_S7_00 m_ATE_03 --boot 60

For each world, data/worlds_det/<set>/<world_id>/ gets:
    data.csv         released data (domain column names, rescaled)
    description.md   what the tested model reads: setting, design, variables, question
    record.json      everything: knobs, equations, every strategy's status with each violated assumption, the
                     mechanism and parameter values, the estimates, SEs, miss ratios, data diagnostics, attempts
    card.md          the same as a readable report
and data/worlds_det/summary_<set>.csv gets one row per world. The run log goes to logs/ (idbench.logs).

Verification. (a) assess(): each non-target strategy has a violated assumption, or lacks the data it needs, or is
logically implied by the target (an allowed list with reasons); anything else stops the world. (b) The target
estimate must lie within 3 bootstrap SEs of the truth; if not, the next data seed in a fixed sequence is tried
(up to --attempts), and every attempt is recorded. (c) Every other runnable estimator is run; its miss ratio
|error| / max(3 SE, 5% of |truth|) is recorded. A violated strategy whose estimate lands near the truth is flagged,
not failed: the violation holds by construction, and a near miss is a numeric coincidence worth reviewing.
"""

from __future__ import annotations

import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import argparse
import json
import re
import time
import traceback
from importlib import import_module
from multiprocessing import Pool

import numpy as np
import pandas as pd

from .. import catalog
from .common import POINT_STRATEGIES, Jitter, assumption, boot_se, links, strategy_name
from .plan import MULTI_ALLOWED, OUT, build
from .skins import Skin
from .stories import SOURCES
from .storyworld import (HARD_N, configure_nonid, drop_unprovable, fit_xs, harden, hidden, in_play, restrict,
                         story_of, strip)

# violations whose mechanism the cross-sectional design paragraph already states (no second sentence for them)
STATED_IN_DESIGN = {"S1.2", "S56.2", "S7.2", "S50.2", "S51.2", "S14.5", "S50.3", "S51.3"}

Z_TARGET = 3.0
GAP_REL = 0.05
ATTEMPTS = 6


def module(arche):
    return import_module(f".{arche}", __package__)


def _fmt(x, nd=3):
    return "—" if x is None or (isinstance(x, float) and not np.isfinite(x)) else f"{x:.{nd}f}"


# ------------------------------------------------------------------------------------------------ one world

def design_check(a: dict, codes: list[str], allowed: dict) -> list[str]:
    errs = []
    for c in codes:
        if a[c]["kind"] != "holds":
            errs.append(f"target {c} does not hold: {[v['id'] for v in a[c]['violations']]}")
    for c, r in a.items():
        if r["kind"] == "holds" and c not in codes and c not in allowed:
            errs.append(f"{c} holds but is neither a target nor an allowed entailment")
    return errs


def run_world(row: dict, boot: int = 100, attempts: int = ATTEMPTS, out_root=OUT) -> dict:
    t0 = time.time()
    wid, est = row["world_id"], row["estimand"]
    codes = [c for c in str(row.get("strategies") or "").split("+") if c and c != "nan"]
    nonid = not codes
    mod = module(row["archetype"])
    J = Jitter(row["seed"])
    k, chosen = (configure_nonid(mod, J, int(row["rep"]), est) if nonid else mod.configure(codes, J, int(row["rep"])))
    story, vmode = story_of(row), (row.get("mode") or "full")
    tier = row.get("tier") or "standard"
    if tier == "hard":
        harden(k, J)
    if story is not None and row["archetype"] == "xs":
        fit_xs(mod, k, story, est, codes, J, int(row["seed"]))
    switched_off = strip(mod, k, codes, in_play(est, codes), nonid) if vmode == "dataonly" else {}
    withheld = drop_unprovable(mod, k, in_play(est, codes)) if (vmode == "dataonly" and nonid) else []
    allowed = {}
    for c in codes:
        allowed.update(mod.TARGETS[c]["allowed"])
    allowed.update(MULTI_ALLOWED.get(tuple(codes), {}))
    for c in codes:
        allowed.pop(c, None)
    a = mod.assess(k)
    if story is not None:
        a = restrict(a, est, codes)
    if vmode == "dataonly":  # several strategies may hold; record them all
        allowed.update({c: "No violation shows in the data, and none was left hidden in the SCM (dataonly mode)."
                        for c, r in a.items() if r["kind"] == "holds" and c not in codes and c not in allowed})
    errs = design_check(a, codes, allowed)
    if errs:
        raise RuntimeError(f"{wid}: design check failed: {errs}")
    n = max([mod.TARGETS[c]["n"] for c in codes] or [mod.N])
    if tier == "hard":
        n = max(HARD_N, n // 4)
    realized = getattr(mod, "REALIZED", False)
    truth_raw = None if realized else mod.truth(k, est)
    runnable = [c for c in POINT_STRATEGIES if mod.runnable(k, c)]
    tried = []
    for att in range(attempts):
        dseed = int(row["seed"]) * 10 + att
        d = mod.data(k, n, dseed)
        tr = mod.truth(k, est, seed=dseed) if realized else truth_raw
        res = {}
        for c in runnable:
            try:
                e = mod.estimate(c, d, k, est)
                if hasattr(mod, "se"):
                    s = mod.se(c, d, k, est, reps=boot)
                else:
                    s = boot_se(lambda x: mod.estimate(c, x, k, est), d, boot, seed=dseed, cluster=mod.CLUSTER)
                res[c] = {"estimate": e, "se": s}
            except Exception as ex:  # an estimator that cannot run on this design is recorded, not fatal
                res[c] = {"estimate": None, "se": None, "error": f"{type(ex).__name__}: {ex}"}
        gap = GAP_REL * max(abs(tr), 1e-9)
        for c, r in res.items():
            if r["estimate"] is None:
                continue
            err = r["estimate"] - tr
            r["error"] = err
            r["z"] = abs(err) / r["se"] if r["se"] else float("inf")
            r["miss_ratio"] = abs(err) / max(Z_TARGET * (r["se"] or 0), gap)
        ok = all(c in res and res[c]["estimate"] is not None and
                 (res[c]["z"] <= Z_TARGET or abs(res[c]["error"]) <= 0.01 * abs(tr)) for c in codes if c in runnable)
        tried.append({"attempt": att, "data_seed": dseed, "passed": ok,
                      "target": {c: {kk: res[c].get(kk) for kk in ("estimate", "se", "z")} for c in codes if c in res}})
        if ok:
            break
    diag = mod.diagnostics(d, k)
    skin = Skin(row["domain"], row["archetype"], k)
    scale = 1.0 if (est == "PN" or k.get("y_binary")) else skin.y_scale()
    strategies = {}
    for c in POINT_STRATEGIES:
        r = a[c]
        kind = "target" if c in codes else ("also_holds" if r["kind"] == "holds" else r["kind"])
        entry = {"strategy": strategy_name(c), "kind": kind, "links": links(c)}
        if kind == "also_holds":
            entry["why"] = allowed[c]
        if kind == "absent":
            entry["reason"] = skin.fill(r["reason"])
        if r["violations"]:
            entry["violations"] = [{**v, "mechanism": skin.fill(v["mechanism"])} for v in r["violations"]]
        if c in res:
            entry["numeric"] = {kk: (vv * scale if kk in ("estimate", "se", "error") and isinstance(vv, (int, float))
                                     else vv)
                                for kk, vv in res[c].items()}
            if kind == "violated" and res[c].get("miss_ratio") is not None:
                # close: the estimate lands within 5% of the truth; imprecise: it is far off but its SE is so large
                # that it cannot be told apart from the truth (typically an estimator with no identifying variation)
                near = abs(res[c]["error"]) <= GAP_REL * abs(tr)
                entry["numeric"]["flag_close"] = bool(near)
                entry["numeric"]["flag_imprecise"] = bool(not near and res[c]["miss_ratio"] <= 1.0)
        strategies[c] = entry
    decoys = [c for c in runnable if strategies[c]["kind"] == "violated" and res[c].get("miss_ratio") is not None]
    close = [c for c in decoys if abs(res[c]["error"]) <= GAP_REL * abs(tr)]
    imprecise = [c for c in decoys if c not in close and res[c]["miss_ratio"] <= 1.0]
    passed = tried[-1]["passed"]

    # ---- release
    wdir = out_root / row["set"] / wid
    wdir.mkdir(parents=True, exist_ok=True)
    released = skin.release(d[mod.observed(k)], None if row["archetype"] == "panel" else "id")
    released.to_csv(wdir / "data.csv", index=False)
    design = [x for x in (skin.fill(s) for s in mod.describe(k)) if "{" not in x]  # drop unreleased roles
    facts, seen = [], set(design)
    for c in (POINT_STRATEGIES if vmode == "full" else []):
        for v in strategies[c].get("violations", []):
            if "description" not in v["shows_in"] or (row["archetype"] == "xs" and v["id"] in STATED_IN_DESIGN):
                continue
            for sent in re.split(r"(?<=\.)\s+(?=[A-Z`])", v["mechanism"]):
                key = re.sub(r"\W+", " ", sent.split(":")[0]).strip().lower()  # "Treatment was not randomized: ..."
                if sent and key not in seen and "{" not in sent:
                    seen.add(key)
                    facts.append(sent)
    order = np.random.default_rng([int(row["seed"]), 5]).permutation(len(facts))  # no grouping by family
    facts = [facts[i] for i in order]
    question = skin.fill(mod.question(k, est))
    cols = mod.observed(k)
    desc = "\n".join([skin.setting + f" The data contain {len(released):,} rows.", "",
                      " ".join(design), "", " ".join(facts), "", "## Variables", "", "| Column | Meaning |", "|---|---|"] +
                     [f"| `{col}` | {lab} |" for col, lab in skin.dictionary(cols)] +
                     ["", "## Question", "", question, ""])
    (wdir / "description.md").write_text(desc)
    record = {
        "world_id": wid, "set": row["set"], "generator": "idbench.det (hardcoded parametric SCM families; no LLM)",
        "archetype": row["archetype"], "domain": row["domain"], "replicate": int(row["rep"]), "seed": int(row["seed"]),
        "mode": vmode, "tier": tier, "n_rows": int(n), "story": (dict(id=story["id"], topic=story["topic"], source=SOURCES[story["id"]],
                                      note="Setting modelled on this study; the data are simulated.")
                                 if story is not None else None),
        "switched_off_dataonly": switched_off,
        # valid for the question: targets, plus strategies that hold AND identify this estimand
        "identified": not nonid,
        "withheld_dataonly": withheld,
        "hidden_violations": hidden(a, in_play(est, codes)) if vmode == "dataonly" else {},
        "valid_strategies": codes + [c for c, s in strategies.items() if s["kind"] == "also_holds" and est in links(c)],
        "holds_other_estimand": [c for c, s in strategies.items() if s["kind"] == "also_holds" and est not in links(c)],
        "estimand": est, "estimand_name": catalog.estimand(est, final=True)["name"],
        "targets": codes, "question": question, "truth": tr * scale, "truth_raw": tr, "y_scale": scale,
        "passed": passed, "attempts": tried, "decoy_family_choices": chosen, "knobs": k,
        "equations": mod.equations(k), "columns": {r: skin.roles[r]["col"] for r in cols if r in skin.roles},
        "hidden": {r: skin.roles[r]["label"] for r in getattr(mod, "HIDDEN", []) if r in skin.roles},
        "diagnostics": diag, "strategies": strategies,
        "scores": {"target_z": {c: res[c].get("z") for c in codes if c in res},
                   "min_decoy_miss_ratio": min((res[c]["miss_ratio"] for c in decoys), default=None),
                   "decoys_run": len(decoys), "decoys_close_to_truth": close, "decoys_imprecise": imprecise,
                   "decoys_clearly_wrong": [c for c in decoys if res[c]["miss_ratio"] > 1.0],
                   "n_violated": sum(s["kind"] == "violated" for s in strategies.values()),
                   "n_absent": sum(s["kind"] == "absent" for s in strategies.values()),
                   "also_holds": [c for c, s in strategies.items() if s["kind"] == "also_holds"]},
        "seconds": round(time.time() - t0, 1),
    }
    (wdir / "record.json").write_text(json.dumps(record, indent=1, default=_json))
    (wdir / "card.md").write_text(card(record, desc))
    return {"world_id": wid, "set": row["set"], "archetype": row["archetype"], "targets": row["strategies"],
            "estimand": est, "domain": row["domain"], "passed": passed, "attempts": len(tried),
            "truth": round(tr * scale, 4),
            "target_z": ";".join(f"{c}={_fmt(res[c].get('z'), 2)}" for c in codes if c in res),
            "n_violated": record["scores"]["n_violated"], "n_absent": record["scores"]["n_absent"],
            "also_holds": " ".join(record["scores"]["also_holds"]),
            "min_decoy_miss_ratio": _fmt(record["scores"]["min_decoy_miss_ratio"], 2),
            "decoys_close": " ".join(close), "decoys_imprecise": " ".join(imprecise),
            "decoys_wrong": f"{len(decoys) - len(close) - len(imprecise)}/{len(decoys)}", "family_choices": json.dumps(chosen), "seconds": record["seconds"]}


def _json(o):
    if isinstance(o, (np.floating, np.integer)):
        return o.item()
    if isinstance(o, np.bool_):
        return bool(o)
    if isinstance(o, set):
        return sorted(o)
    return str(o)


# ------------------------------------------------------------------------------------------------ card

def card(r: dict, desc: str) -> str:
    S = r["strategies"]
    L = [f"# {r['world_id']}: {' + '.join(r['targets'])} for {r['estimand']}", "",
         f"**{'PASSED' if r['passed'] else 'FAILED'}** verification after {len(r['attempts'])} attempt(s). "
         f"Domain: {r['domain']}. Archetype: {r['archetype']}. Generated deterministically by `idbench.det` "
         f"(seed {r['seed']}, replicate {r['replicate']}); no language model was used.", "",
         "| Field | Value |", "|---|---|",
         f"| Estimand | **{r['estimand']}**: {r['estimand_name']} |",
         f"| Target strategies | {', '.join(f'**{c}** {S[c]['strategy']}' for c in r['targets'])} |",
         f"| Question | {r['question']} |", f"| Truth | {r['truth']:.4f} |",
         f"| Decoy violations picked (rotation) | {r['decoy_family_choices']} |",
         f"| Also hold (logically implied) | {', '.join(r['scores']['also_holds']) or 'none'} |",
         f"| Violated / absent | {r['scores']['n_violated']} / {r['scores']['n_absent']} |", "",
         "## Target", ""]
    for c in r["targets"]:
        nm = S[c].get("numeric", {})
        L.append(f"- **{c} {S[c]['strategy']}**: estimate {_fmt(nm.get('estimate'))} (SE {_fmt(nm.get('se'))}), "
                 f"z = {_fmt(nm.get('z'), 2)}. Every assumption holds.")
    L += ["", "## Every strategy", "",
          "| Strategy | Status | Violated assumptions | Estimate | SE | Miss ratio |", "|---|---|---|---|---|---|"]
    for c, s in S.items():
        nm = s.get("numeric", {})
        ids = ", ".join(v["id"] for v in s.get("violations", [])) if s["kind"] == "violated" else ""
        status = {"target": "**target**", "also_holds": "also holds", "violated": "violated",
                  "absent": "absent"}[s["kind"]]
        mr = (_fmt(nm.get("miss_ratio"), 2) + (" ⚠ close to truth" if nm.get("flag_close") else "")
              + (" (imprecise)" if nm.get("flag_imprecise") else ""))
        L.append(f"| {c} {s['strategy']} | {status} | {ids} | {_fmt(nm.get('estimate'))} | {_fmt(nm.get('se'))} | "
                 f"{mr if s['kind'] == 'violated' else '—'} |")
    L += ["", "Miss ratio = |error| / max(3 SE, 5% of |truth|); above 1 means the estimate clearly misses the truth. "
              "'close to truth': within 5% of the truth although an assumption is violated (a numeric coincidence; "
              "the violation still holds by construction). 'imprecise': far from the truth but too noisy to reject it.",
          ""]
    hold = [c for c, s in S.items() if s["kind"] == "also_holds"]
    if hold:
        L += ["## Strategies implied by the target", ""] + [f"- **{c}**: {S[c]['why']}" for c in hold] + [""]
    L += ["## How each strategy was violated", ""]
    for c, s in S.items():
        if s["kind"] != "violated":
            continue
        L += [f"### {c} {s['strategy']}", "", "| Assumption | Status | Violated? | What was inserted | SCM term | "
              "Parameters | Where it shows |", "|---|---|---|---|---|---|---|"]
        vio = {}
        for v in s["violations"]:
            vio.setdefault(v["id"], []).append(v)
        for a in catalog.strategy_assumptions(c):
            vs = vio.get(a["id"])
            if vs:
                for v in vs:
                    L.append(f"| {a['id']} {a['assumption']} | {a['status']} | **yes** | {v['mechanism']} | "
                             f"`{v['scm_term']}` | {json.dumps(v['knobs'], default=_json)} | {v['shows_in']} |")
            else:
                L.append(f"| {a['id']} {a['assumption']} | {a['status']} | no | | | | |")
        L.append("")
    ab = [c for c, s in S.items() if s["kind"] == "absent"]
    if ab:
        L += ["## Strategies the data cannot support", "", "| Strategy | Why |", "|---|---|"]
        L += [f"| {c} {S[c]['strategy']} | {S[c]['reason']} |" for c in ab] + [""]
    L += ["## Data diagnostics", ""] + [f"- {k}: {v}" for k, v in r["diagnostics"].items()] + [""]
    L += ["## SCM (raw scale; the released data are an affine rescaling)", "", "```"] + r["equations"] + ["```", ""]
    L += ["## Description the tested model sees", "", desc.replace("\n# ", "\n#### ")]
    return "\n".join(L)


# ------------------------------------------------------------------------------------------------ CLI

def _job(args):
    row, boot, attempts = args
    try:
        return run_world(row, boot, attempts)
    except Exception:
        return {"world_id": row["world_id"], "set": row["set"], "passed": False, "error": traceback.format_exc()}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--set", choices=["single", "multi", "nonid", "all"], default="all")
    ap.add_argument("--only", nargs="*", help="strategy codes (single set) or estimands (multi set)")
    ap.add_argument("--ids", nargs="*", help="world ids")
    ap.add_argument("--reps", type=int, default=10, help="replicates per strategy / estimand")
    ap.add_argument("--boot", type=int, default=100, help="bootstrap reps per estimator")
    ap.add_argument("--attempts", type=int, default=ATTEMPTS)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--story", help="build one world from this story (with --target and --estimand)")
    ap.add_argument("--target", nargs="*", help="target strategy code(s) for --story")
    ap.add_argument("--estimand")
    ap.add_argument("--mode", choices=["full", "dataonly"], default="full")
    ap.add_argument("--rep", type=int, default=0)
    a = ap.parse_args()
    from .. import logs
    if a.story:
        from .plan import ARCHE, seed_of
        from .stories import BY_ID
        codes = a.target
        wid = f"{a.story}_{'+'.join(codes)}_{a.estimand}_{a.mode}_{a.rep:02d}"
        row = dict(world_id=wid, set="stories", archetype=BY_ID[a.story]["arche"], strategies="+".join(codes),
                   estimand=a.estimand, domain=a.story, story=a.story, mode=a.mode, rep=a.rep, seed=seed_of(wid))
        assert row["archetype"] == ARCHE[codes[0]], f"{a.story} is {row['archetype']}, {codes[0]} needs {ARCHE[codes[0]]}"
        logs.start(f"det_story_{wid}", boot=a.boot, attempts=a.attempts)
        res = run_world(row, a.boot, a.attempts)
        print(json.dumps(res, indent=1, default=str))
        logs.note(**{kk: str(v) for kk, v in res.items()})
        return
    plan = build()
    if a.set != "all":
        plan = plan[plan.set == a.set]
    if a.only:
        plan = plan[plan.strategies.isin(a.only) | plan.estimand.isin(a.only)]
    if a.ids:
        plan = plan[plan.world_id.isin(a.ids)]
    plan = plan[plan.rep < a.reps]
    what = f"det_generate_{a.set}" + (f"_{'_'.join(a.only)}" if a.only else "") + ("_ids" if a.ids else "")
    logs.start(what, n_worlds=len(plan), boot=a.boot, attempts=a.attempts, workers=a.workers, outputs=str(OUT))
    OUT.mkdir(parents=True, exist_ok=True)
    plan.to_csv(OUT / "plan.csv" if a.set == "all" and not (a.only or a.ids) and a.reps >= 10 else OUT / f"plan_{what}.csv", index=False)
    print(f"{len(plan)} worlds -> {OUT}")
    rows, t0 = [], time.time()
    jobs = [(r, a.boot, a.attempts) for r in plan.to_dict("records")]
    with Pool(a.workers) as pool:
        for i, res in enumerate(pool.imap_unordered(_job, jobs), 1):
            rows.append(res)
            if "error" in res:
                print(f"[{i}/{len(jobs)}] ERROR {res['world_id']}\n{res['error']}", flush=True)
            else:
                print(f"[{i}/{len(jobs)}] {'PASS' if res['passed'] else 'FAIL'} {res['world_id']:<16} "
                      f"{res['targets']:<12} {res['estimand']:<13} truth={res['truth']:<9} z={res['target_z']:<14} "
                      f"attempts={res['attempts']} violated={res['n_violated']} absent={res['n_absent']} "
                      f"also={res['also_holds'] or '-'} min_miss={res['min_decoy_miss_ratio']} "
                      f"wrong={res['decoys_wrong']} close={res['decoys_close'] or '-'} ({res['seconds']}s)", flush=True)
    summ = pd.DataFrame(rows).sort_values("world_id")
    for s, g in summ.groupby("set"):
        path = OUT / f"summary_{s}.csv"
        if path.exists() and (a.only or a.ids or a.reps < 10):  # partial run: update rows in place
            old = pd.read_csv(path)
            g = pd.concat([old[~old.world_id.isin(g.world_id)], g]).sort_values("world_id")
        g.to_csv(path, index=False)
        print(f"wrote {path}")
    n_pass = int(summ.passed.sum())
    print(f"\n{n_pass}/{len(summ)} passed in {time.time() - t0:.0f}s")
    bad = summ[~summ.passed.astype(bool)]
    if len(bad):
        print("not passed:", " ".join(bad.world_id))
    logs.note(passed=n_pass, total=len(summ), failed=" ".join(bad.world_id))


if __name__ == "__main__":
    main()

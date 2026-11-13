"""World cards: one record per generated world, written after every generation round.

For each world:
  - estimand and target strategy, with every target assumption (testable / untestable), why it holds, and the
    target's estimate vs the truth,
  - each strategy the world violates (decoy), with ALL its assumptions split into testable and untestable, the
    violated ones marked with the mechanism injected in the SCM, where it shows, and the data check for it,
  - the story, the causal question, the SCM equations,
  - scores (diagnostics, not a quality grade):
      target_z           |target error| / SE                          must be <= 3
      decoy miss_ratio   |decoy error| / max(3 SE, MIN_GAP)           must be > 1; higher = fails more clearly
      detected_in_data   a standard data check flags the violation    expected when visibility includes data
      checks_passed      passed / all verification checks

Outputs: data/worlds_gen/<model>/<world_id>/card.md and card.json, and data/worlds_gen/<model>/cards.csv.

    python -m idbench.cards --model fable                 # (re)write cards for every generated world
    python -m idbench.cards --model fable --world w_006
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

import pandas as pd

from . import catalog, logs, plan

OUT = catalog.ROOT / "data" / "worlds_gen"
MODELS = {"opus": "azure/claude-opus-5-5", "fable": "azure/claude-fable-5-2"}


def _split_ids(s) -> list[str]:
    return [x.strip() for x in re.split(r"[;,]", str(s or "")) if x.strip()]


def _latest_round(wdir: Path) -> int | None:
    ks = [int(m.group(1)) for f in wdir.glob("round_*.json") if (m := re.match(r"round_(\d+)\.json", f.name))]
    return max(ks) if ks else None


def build_card(world_id: str, model: str, story_model: str = "azure/claude-opus-5-5") -> dict:
    from .generate import load_module, load_story  # local import: generate imports this module
    wdir = OUT / model.split("/")[-1] / world_id
    k = _latest_round(wdir)
    if k is None:
        raise FileNotFoundError(f"no rounds in {wdir}")
    rec = json.loads((wdir / f"round_{k}.json").read_text())
    report = rec.get("report") or {}
    row = plan.load().set_index("world_id").loc[world_id].to_dict() | {"world_id": world_id}
    story = load_story(world_id, story_model)
    target = row["strategy"]

    mod, assess, question, eqs, min_gap = None, {}, story.get("causal_question"), [], None
    if (wdir / f"round_{k}.py").exists():
        try:
            mod = load_module(wdir / f"round_{k}.py", f"{world_id}_card")
            assess = mod.assess({}) or {}
            question = getattr(mod, "QUESTION", question)
            eqs = mod.build_scm({}).describe()
            min_gap = getattr(mod, "MIN_GAP", None)
        except Exception as e:  # the module may not run (failed round); the card still records what exists
            assess = {"_error": str(e)}
    checks = report.get("checks") or []
    truth = (report.get("truth") or {}).get("value")

    # ---- target
    tgt_checks = [c for c in checks if c.get("role") == "target"]
    why = {a.get("id"): a.get("why_holds") for a in story.get("target_assumptions") or [] if isinstance(a, dict)}
    t_assess = assess.get(target, {}) if isinstance(assess, dict) else {}
    t_why_mod = t_assess.get("assumptions", {}) if isinstance(t_assess.get("assumptions"), dict) else {}
    target_block = {
        "code": target, "strategy": catalog.strategy(target)["strategy"],
        "assumptions": [{"id": a["id"], "assumption": a["assumption"], "status": a["status"],
                         "why_holds": t_why_mod.get(a["id"]) or why.get(a["id"]),
                         "data_check": _checks_for(checks, a["id"])}
                        for a in catalog.strategy_assumptions(target)],
        "estimates": [{"estimator": c["estimator"], "estimate": c["estimate"], "se": c["se"], "error": c["error"],
                       "target_z": round(abs(c["error"]) / c["se"], 2) if c["se"] else None, "passed": c["passed"]}
                      for c in tgt_checks],
    }

    # ---- decoys: union of story decoys, assess() failures and decoy estimators
    story_decoys = {d["code"]: d for d in story.get("decoys") or [] if isinstance(d, dict)}
    codes = list(dict.fromkeys(
        list(story_decoys) + [c for c, a in assess.items() if isinstance(a, dict) and a.get("verdict") == "fails"]
        + [c["strategy"] for c in checks if c.get("role") == "decoy" and c.get("strategy")]))
    codes = [c for c in codes if c != target and c in set(catalog.strategies()["code"])]
    decoys = []
    for code in codes:
        a_mod = assess.get(code, {}) if isinstance(assess.get(code), dict) else {}
        sd = story_decoys.get(code, {})
        violated = set(_split_ids(a_mod.get("assumption_id"))) | set(_split_ids(sd.get("assumption_id")))
        ests = [c for c in checks if c.get("role") == "decoy" and c.get("strategy") == code]
        assumptions = []
        for a in catalog.strategy_assumptions(code):
            v = a["id"] in violated
            dc = _checks_for(checks, a["id"])
            assumptions.append({
                "id": a["id"], "assumption": a["assumption"], "status": a["status"], "violated": v,
                **({"mechanism": a_mod.get("mechanism") or a_mod.get("reason") or sd.get("how_it_fails"),
                    "where_it_shows": a_mod.get("where_it_shows") or sd.get("where_it_shows"),
                    "data_check": dc,
                    "detected_in_data": any(c["violated"] for c in dc) if dc else False} if v else {}),
            })
        miss = [round(abs(c["error"]) / max(3 * c["se"], min_gap or 0), 2) for c in ests if c["se"] is not None]
        decoys.append({
            "code": code, "strategy": catalog.strategy(code)["strategy"],
            "linked_to_estimand": code in catalog.candidates(row["estimand"], final=True),
            "failure": a_mod.get("failure") or ("wrong_estimand" if "wrong_estimand" in violated else "assumption"),
            "violated_ids": sorted(violated),
            "testable": [x for x in assumptions if x["status"] == "Testable"],
            "untestable": [x for x in assumptions if x["status"] == "Untestable"],
            "by_design": [x for x in assumptions if x["status"] not in ("Testable", "Untestable")],
            "estimates": [{"estimator": c["estimator"], "estimate": c["estimate"], "se": c["se"],
                           "error": c["error"], "miss_ratio": m, "passed": c["passed"]} for c, m in zip(ests, miss)],
            "score": {"min_miss_ratio": min(miss) if miss else None,
                      "detected_in_data": any(x.get("detected_in_data") for x in assumptions if x["violated"])},
        })

    n_pass = sum(bool(c.get("passed")) for c in checks)
    card = {
        "world_id": world_id, "model": model, "round": k, "passed": bool(report.get("passed")),
        "estimand": row["estimand"], "estimand_name": catalog.estimand(row["estimand"], final=True)["name"],
        "domain": row["domain"], "visibility": row["visibility"],
        "causal_question": question, "truth": truth, "other_truths": report.get("truth"),
        "n_variables": report.get("n_variables"), "min_gap": min_gap,
        "target": target_block, "decoys": decoys,
        "story": {k_: story.get(k_) for k_ in ("title", "setting", "unit", "treatment", "outcome",
                                                "data_structure", "design_feature", "hidden_factor")},
        "description": report.get("description"),
        "scm": eqs,
        "naive": [c for c in checks if c.get("role") in ("decoy",) and not c.get("strategy")],
        "scores": {"target_z": target_block["estimates"][0]["target_z"] if target_block["estimates"] else None,
                   "min_decoy_miss_ratio": min([d["score"]["min_miss_ratio"] for d in decoys
                                                if d["score"]["min_miss_ratio"] is not None], default=None),
                   "decoys_detected_in_data": sum(d["score"]["detected_in_data"] for d in decoys),
                   "n_decoys": len(decoys),
                   "checks_passed": f"{n_pass}/{len(checks)}"},
        "problems": report.get("problems"),
    }
    (wdir / "card.json").write_text(json.dumps(card, indent=1, ensure_ascii=False, default=str))
    (wdir / "card.md").write_text(to_markdown(card))
    return card


def _checks_for(checks, aid) -> list[dict]:
    return [{"check": c["check"], "value": c["value"], "rule": c.get("rule"), "violated": c["violated"],
             "expected": c["expected"], "passed": c["passed"]}
            for c in checks if c.get("role") == "data check" and aid in _split_ids(c.get("assumption_id"))]


def _fmt_check(dc) -> str:
    return "; ".join(f"{c['check']} = {c['value']} ({'violated' if c['violated'] else 'holds'}, "
                     f"expected {'violated' if c['expected'] else 'holds'}{'' if c['passed'] else ', FAILED'})"
                     for c in dc) or "—"


def to_markdown(c: dict) -> str:
    s = c["scores"]
    L = [f"# {c['world_id']}: {c['story']['title']}", "",
         f"**{'PASSED' if c['passed'] else 'NOT PASSED'}** verification (round {c['round']}, generated by "
         f"`{c['model']}`). Domain: {c['domain']}. Violations meant to show in: **{c['visibility']}**.", "",
         "| Field | Value |", "|---|---|",
         f"| Estimand | **{c['estimand']}**: {c['estimand_name']} |",
         f"| Target strategy | **{c['target']['code']}** {c['target']['strategy']} |",
         f"| Violated strategies | " + ", ".join(f"{d['code']} {d['strategy']} ({', '.join(d['violated_ids'])})"
                                             for d in c["decoys"]) + " |",
         f"| Causal question | {c['causal_question']} |",
         f"| True value | {c['truth']} |",
         f"| Released variables | {c['n_variables']} |", "",
         "## Scores", "",
         "| Score | Value | Meaning |", "|---|---|---|",
         f"| Target z | {s['target_z']} | target error in SEs; must be ≤ 3 |",
         f"| Min decoy miss ratio | {s['min_decoy_miss_ratio']} | weakest decoy's error / max(3 SE, MIN_GAP); must be > 1 |",
         f"| Decoys detected in data | {s['decoys_detected_in_data']} / {s['n_decoys']} | a data check flags the violation |",
         f"| Checks passed | {s['checks_passed']} | all verification checks |", ""]
    if c.get("problems"):
        L += ["**Problems:**", ""] + [f"- {p[:500]}" for p in c["problems"]] + [""]

    t = c["target"]
    L += [f"## Target: {t['code']} {t['strategy']} (must work)", ""]
    for e in t["estimates"]:
        L.append(f"Estimate **{e['estimate']}** (SE {e['se']}) vs truth {c['truth']}: error {e['error']}, "
                 f"z = {e['target_z']}.")
    L += ["", "| Assumption | Status | Why it holds | Data check |", "|---|---|---|---|"]
    for a in t["assumptions"]:
        L.append(f"| {a['id']} {a['assumption']} | {a['status']} | {a['why_holds'] or '—'} | "
                 f"{_fmt_check(a['data_check'])} |")

    L += ["", "## Strategies this world violates", ""]
    for d in c["decoys"]:
        L += [f"### {d['code']} {d['strategy']}"
              f"{'' if d['linked_to_estimand'] else ' (not linked to this estimand)'}", "",
              f"Failure: **{d['failure']}**, violated: **{', '.join(d['violated_ids']) or '—'}**. "
              f"Min miss ratio: {d['score']['min_miss_ratio']}; detected in data: {d['score']['detected_in_data']}.", ""]
        for e in d["estimates"]:
            L.append(f"- {e['estimator']}: {e['estimate']} (SE {e['se']}), error {e['error']}, "
                     f"miss ratio {e['miss_ratio']} {'✓' if e['passed'] else '✗'}")
        for kind in ("testable", "untestable", "by_design"):
            if not d[kind]:
                continue
            L += ["", f"**{kind.replace('_', ' ').capitalize()} assumptions**", "", "| Assumption | Violated? | Inserted violation | Where it shows | Data check |",
                  "|---|---|---|---|---|"]
            for a in d[kind]:
                if a["violated"]:
                    L.append(f"| {a['id']} {a['assumption']} | **yes** | {a.get('mechanism') or '—'} | "
                             f"{a.get('where_it_shows') or '—'} | {_fmt_check(a.get('data_check') or [])} |")
                else:
                    L.append(f"| {a['id']} {a['assumption']} | no | | | |")
        L.append("")

    L += ["## Story", "", f"**Setting.** {c['story']['setting']}", "",
          f"**Design feature.** {c['story']['design_feature']}", "",
          f"**Hidden factor.** {c['story']['hidden_factor']}", ""]
    if c.get("description"):
        L += ["## Description the tested model sees", "", c["description"], ""]
    if c.get("scm"):
        L += ["## SCM", "", "```"] + [f"{e['node']:<10} {'' if e['observed'] else '[hidden] '}{e['equation']}"
                                     for e in c["scm"]] + ["```", ""]
    return "\n".join(L)


def write_index(model: str):
    rows = []
    for f in sorted((OUT / model.split("/")[-1]).glob("*/card.json")):
        c = json.loads(f.read_text())
        rows.append({"world_id": c["world_id"], "passed": c["passed"], "round": c["round"],
                     "estimand": c["estimand"], "target": c["target"]["code"],
                     "violated": "; ".join(f"{d['code']}:{','.join(d['violated_ids'])}" for d in c["decoys"]),
                     "domain": c["domain"], "visibility": c["visibility"], "truth": c["truth"],
                     **c["scores"], "title": c["story"]["title"]})
    if rows:
        pd.DataFrame(rows).to_csv(OUT / model.split("/")[-1] / "cards.csv", index=False)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default="fable")
    ap.add_argument("--world", default="all")
    ap.add_argument("--story-model", default="opus")
    a = ap.parse_args(argv)
    model = MODELS.get(a.model, a.model)
    logs.start(f"cards_{model.split('/')[-1]}_{a.world}", model=model, outputs=str(OUT / model.split('/')[-1]))
    worlds = ([a.world] if a.world != "all" else
              sorted(p.name for p in (OUT / model.split("/")[-1]).iterdir() if p.is_dir()))
    for w in worlds:
        c = build_card(w, model, MODELS.get(a.story_model, a.story_model))
        print(f"{w}: passed={c['passed']} scores={c['scores']}")
    write_index(model)


if __name__ == "__main__":
    main()

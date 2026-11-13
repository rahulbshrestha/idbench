"""Step 1 of model-generated worlds: one study "story" per planned world (data/plan/plan.csv).

A story is a realistic study setting in which the planned target strategy works for the planned estimand, plus
2-3 tempting decoy strategies, each with the assumption that fails and where that shows (as the plan's
`visibility` asks). The world generator (next step) turns a story into an SCM, dataset and description.

The plan fixes estimand, strategy, domain and visibility. Rows are sent in small batches, grouped by domain; batches
in one domain run in sequence and see the titles already written, so stories within a domain don't repeat.

    python -m idbench.plan                                    # first: write data/plan/plan.csv
    python -m idbench.stories --model opus                    # all 125 -> data/stories/claude-opus-5-5/
    python -m idbench.stories --model fable                   # Claude Fable 5.2 -> data/stories/claude-fable-5-2/
    python -m idbench.stories --model opus --worlds w_001,w_002   # only some worlds (a cheap test)
    python -m idbench.stories --model opus --redo-failed      # regenerate stories that failed validation

Outputs per model: raw/<domain>_<world ids>.json (prompt, reply, reasoning, usage), stories.jsonl, stories.csv.
"""

from __future__ import annotations

import argparse
import json
import math
import re
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd

import estimand_bench as eb
from . import catalog, logs, plan

OUT = catalog.ROOT / "data" / "stories"
BATCH = 4  # stories per call

MODELS = {"opus": "azure/claude-opus-5-5", "fable": "azure/claude-fable-5-2"}  # short names for --model

FIELDS = ["title", "setting", "unit", "n_units_typical", "treatment", "treatment_type", "outcome", "outcome_type",
          "data_structure", "design_feature", "causal_question", "target_assumptions", "decoys", "hidden_factor",
          "covariates", "post_treatment_variables"]

SYSTEM = ("You are an applied causal-inference researcher who designs realistic study scenarios for a benchmark. "
          "You know study designs across the social, health and natural sciences and write precisely.")


# ---------------------------------------------------------------- prompt

def _assumptions(code: str) -> list[dict]:
    return [{"id": a["id"], "assumption": a["assumption"]} for a in catalog.strategy_assumptions(code)]


def _decoy_catalog() -> str:
    """Point-identifying strategies of the final design, with data needs and assumption ids."""
    s = catalog.strategies(final=True)
    s = s[(s.main_for != "") | (s.added_for != "")]
    lines = []
    for r in s.itertuples():
        a = "; ".join(f"{x['id']} {x['assumption']}" for x in _assumptions(r.code))
        lines.append(f"{r.code} {r.strategy} (needs: {r.data_requirements}) — assumptions: {a}")
    return "\n".join(lines)


def _row_block(row: dict) -> str:
    e = catalog.estimand(row["estimand"], final=True)
    s = catalog.strategy(row["strategy"])
    a = "\n".join(f"      {x['id']}: {x['assumption']}" for x in _assumptions(row["strategy"]))
    return (f"- world_id {row['world_id']}\n"
            f"  estimand: {row['estimand']} — {e['name']}. Definition: {e['po_equation']}.\n"
            f"    The causal question must single it out: {e['distinguishing_feature']}\n"
            f"  target strategy (must WORK): {row['strategy']} {s['strategy']}. Data it needs: "
            f"{s['data_requirements']}\n"
            f"    Its assumptions, all of which must hold in the story:\n{a}\n"
            f"  visibility of decoy violations: {row['visibility']} — {plan.VISIBILITY[row['visibility']]}")


def build_prompt(domain: str, rows: list[dict], written: list[str]) -> str:
    blocks = "\n".join(_row_block(r) for r in rows)
    avoid = ("\nStories already written in this domain (do not repeat their setting, unit or treatment):\n"
             + "\n".join(f"- {t}" for t in written)) if written else ""
    return f"""\
Write {len(rows)} study stories, one per world below. Each story is the seed for a synthetic benchmark item: we
will later write a structural causal model that matches the story, simulate 10-20 recorded variables from it, and
ask a model under test to answer the causal question from the data and a description. In that item the target
strategy must work, and every decoy strategy must fail because one of its assumptions is broken.

DOMAIN: {plan.DOMAIN_DESC[domain]}

WORLDS:
{blocks}
{avoid}
STRATEGIES AVAILABLE AS DECOYS (code, data needs, assumption ids):
{_decoy_catalog()}

Rules for each story:
- Realistic and specific: a plausible place, period, population and data source a researcher could actually get.
  Invent names of places, programs and organizations; no real companies, people or brands.
- Stories must differ from each other in setting, unit of analysis and treatment.
- Units can be people, households, firms, schools, villages, counties, stores, websites, plots of land, etc.
- design_feature: what in the story makes the target strategy work (a lottery, randomized rollout, recorded
  confounders, a recorded mediator, a two-stage randomization, repeated decisions, ...).
- causal_question: plain domain language, no technical terms, and it must pin down the estimand exactly (who it is
  about, which contrast, which outcome and when), using the estimand's distinguishing feature.
- target_assumptions: for EVERY assumption id of the target strategy, one sentence on why it holds in this story.
- decoys: 2-3 strategies a researcher would plausibly try on this data (not the target), each with the ONE
  assumption id (from that strategy's list) that fails, how the story makes it fail, and where it shows, following
  the world's visibility rule. A decoy may also fail because it answers a different estimand; then use
  assumption_id "wrong_estimand".
- hidden_factor: one plausible unrecorded variable, and say which decoy it breaks.
- covariates: 5-12 recorded pre-treatment variables. post_treatment_variables: 0-3 recorded variables affected by
  treatment (traps for adjustment).

Return only JSON: {{"stories": [ {{...}}, ... ]}}, one object per world, with exactly these keys:
world_id, title (short), setting (3-5 sentences: who, where, when, what happened, how the data were collected),
unit, n_units_typical (integer), treatment, treatment_type (binary | multi-valued | continuous | time-varying),
outcome, outcome_type (continuous | binary | count | time-to-event), data_structure, design_feature,
causal_question, target_assumptions (list of {{"id", "why_holds"}}), decoys (list of {{"code", "assumption_id",
"how_it_fails", "where_it_shows"}}), hidden_factor, covariates (list of strings), post_treatment_variables (list of
strings).
"""


# ---------------------------------------------------------------- parse and validate

def _parse(text: str) -> list[dict]:
    m = re.search(r"\{.*\}", text or "", re.S)
    if not m:
        raise ValueError("no JSON object in the reply")
    raw = re.sub(r",\s*([}\]])", r"\1", m.group(0))  # tolerate trailing commas
    return json.loads(raw)["stories"]


def validate(story: dict, row: dict) -> list[str]:
    """Problems with one story (empty list = fine)."""
    probs = [f"missing {f}" for f in FIELDS if f not in story or story[f] in (None, "")]
    need = {a["id"] for a in _assumptions(row["strategy"])}
    got = {a.get("id") for a in story.get("target_assumptions") or [] if isinstance(a, dict)}
    if need - got:
        probs.append(f"target assumptions not addressed: {sorted(need - got)}")
    codes = set(catalog.strategies()["code"])
    decoys = story.get("decoys") or []
    if not 2 <= len(decoys) <= 3:
        probs.append(f"{len(decoys)} decoys, expected 2-3")
    for d in decoys:
        c, aid = (d.get("code"), d.get("assumption_id")) if isinstance(d, dict) else (d, None)
        if c not in codes:
            probs.append(f"decoy {c} not in catalog")
        elif c == row["strategy"]:
            probs.append("decoy equals target")
        elif aid != "wrong_estimand" and not str(aid).startswith(f"{c}."):
            probs.append(f"decoy {c}: assumption {aid} is not one of its assumptions")
    return probs


# ---------------------------------------------------------------- generation

def generate_batch(client, model, domain, rows, written, effort, temperature, tries=3) -> dict:
    prompt = build_prompt(domain, rows, written)
    ids = [r["world_id"] for r in rows]
    last = None
    for attempt in range(tries):
        t0 = time.time()
        out = eb.chat_full(client, model, SYSTEM, prompt, effort, temperature=temperature)
        rec = {"domain": domain, "world_ids": ids, "attempt": attempt + 1, "model": model, "effort": effort,
               "temperature": temperature, "seconds": round(time.time() - t0, 1), "prompt": prompt, **out}
        try:
            stories = {s.get("world_id"): s for s in _parse(out["text"])}
            if set(stories) != set(ids):
                raise ValueError(f"world ids {sorted(stories)} != {ids}")
            rec["stories"] = [stories[i] for i in ids]
            rec["problems"] = {r["world_id"]: p for r in rows if (p := validate(stories[r["world_id"]], r))}
            if not rec["problems"]:
                return rec
        except Exception as e:  # unparsable, truncated, wrong ids: retry
            rec["parse_error"] = f"{type(e).__name__}: {e}" + (
                f" (gateway: {out['error']})" if out.get("error") else "") + (
                " (reply cut off at max tokens)" if out.get("finish_reason") == "length" else "")
        last = rec
        print(f"    {domain} {ids}: attempt {attempt + 1} not clean "
              f"({rec.get('parse_error') or rec.get('problems')})", flush=True)
    return last


def model_dir(model: str) -> Path:
    return OUT / model.split("/")[-1]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default="opus", help=f"short name {sorted(MODELS)} or a gateway id")
    ap.add_argument("--effort", default="none", help="reasoning effort (low/medium/high) or none")
    ap.add_argument("--temperature", type=float, default=1.0, help="sampling temperature when --effort is none")
    ap.add_argument("--worlds", default="all", help="comma-separated world ids, or all")
    ap.add_argument("--redo-failed", action="store_true", help="only worlds with no clean story yet")
    ap.add_argument("--workers", type=int, default=5, help="domains generated in parallel")
    ap.add_argument("--max-tokens", type=int, default=32000)
    ap.add_argument("--timeout", type=float, default=900, help="seconds per gateway call")
    args = ap.parse_args(argv)
    model = MODELS.get(args.model, args.model)
    effort = None if args.effort == "none" else args.effort
    eb.MAX_TOKENS = args.max_tokens

    logs.start(f"stories_{model.split('/')[-1]}_{'all' if args.worlds == 'all' else args.worlds}"
               f"{'_redo-failed' if args.redo_failed else ''}",
               model=model, args=vars(args), outputs=str(model_dir(model)))
    p = plan.load()
    if args.worlds != "all":
        p = p[p.world_id.isin(args.worlds.split(","))]
    out_dir = model_dir(model)
    (out_dir / "raw").mkdir(parents=True, exist_ok=True)
    if args.redo_failed:
        done = {s["world_id"] for s in _clean_stories(out_dir)}
        p = p[~p.world_id.isin(done)]
    if p.empty:
        print("nothing to generate")
        return collect(out_dir)
    client = eb.make_client(timeout=args.timeout)
    print(f"model {model}: {len(p)} worlds in {p.domain.nunique()} domains -> {out_dir}", flush=True)

    def one_domain(domain):
        rows = p[p.domain == domain].to_dict("records")
        n_b = math.ceil(len(rows) / BATCH)
        batches = [rows[i::n_b] for i in range(n_b)]  # even split; spreads estimands across batches
        written = [s["title"] for s in _clean_stories(out_dir) if s.get("domain") == domain]
        for b in batches:
            rec = generate_batch(client, model, domain, b, written, effort, args.temperature)
            name = f"{domain}_{'-'.join(r['world_id'] for r in b)}.json"
            (out_dir / "raw" / name).write_text(json.dumps(rec, indent=1, ensure_ascii=False))
            written += [s.get("title", "") for s in rec.get("stories") or []]
            n_ok = len(rec.get("stories") or []) - len(rec.get("problems") or {})
            u = rec.get("usage") or {}
            print(f"  {domain} {[r['world_id'] for r in b]}: {n_ok}/{len(b)} clean, attempt {rec['attempt']}, "
                  f"{rec['seconds']}s, tokens in/out {u.get('input_tokens')}/{u.get('output_tokens')}"
                  f"{' — ' + rec['parse_error'] if rec.get('parse_error') else ''}", flush=True)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(one_domain, sorted(p.domain.unique())))
    collect(out_dir)


def _clean_stories(out_dir: Path) -> list[dict]:
    """Latest clean story per world id across raw files (later files win)."""
    best = {}
    for f in sorted((out_dir / "raw").glob("*.json"), key=lambda f: f.stat().st_mtime):
        rec = json.loads(f.read_text())
        probs = rec.get("problems") or {}
        for s in rec.get("stories") or []:
            wid = s.get("world_id")
            if wid and wid not in probs:
                best[wid] = {**s, "domain": rec["domain"], "model": rec["model"]}
    return list(best.values())


def collect(out_dir: Path):
    """Join the latest clean story for each world with its plan row -> stories.jsonl and stories.csv."""
    stories = {s["world_id"]: s for s in _clean_stories(out_dir)}
    p = plan.load()
    rows = [{**r, **{k: stories[r["world_id"]].get(k) for k in FIELDS}, "model": stories[r["world_id"]]["model"]}
            for r in p.to_dict("records") if r["world_id"] in stories]
    missing = [w for w in p.world_id if w not in stories]
    if not rows:
        print("no clean stories yet")
        return
    with open(out_dir / "stories.jsonl", "w") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    flat = pd.DataFrame(rows)
    for c in ("target_assumptions", "decoys", "covariates", "post_treatment_variables"):
        flat[c] = flat[c].apply(lambda v: json.dumps(v, ensure_ascii=False))
    flat.to_csv(out_dir / "stories.csv", index=False)
    print(f"wrote {len(rows)} clean stories to {out_dir / 'stories.csv'}; "
          f"{len(missing)} planned worlds still without one")
    logs.note(clean_stories=len(rows), missing=len(missing), stories_csv=str(out_dir / "stories.csv"))


if __name__ == "__main__":
    main()

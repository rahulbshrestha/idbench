"""Step 2 of model-generated worlds: turn a story (data/stories/<model>/stories.jsonl) into a world module, then
verify it by simulation, feeding failures back to the model for repair.

The generated module follows the same contract as the hand-written worlds (see idbench/build.py and
idbench/worlds/*.py). Verification is the one build.py uses: the target strategy's estimate lands within 3 bootstrap
SEs of the true estimand, every decoy misses by more than 3 SEs and MIN_GAP, and every data check comes out as
declared. A world passes only if all of that holds on a fresh dataset.

Generated code is checked statically before it runs: only numpy, pandas, math and the idbench helpers may be
imported, and no file, OS, network or eval/exec access is allowed.

    python -m idbench.generate --world w_006 --model fable
    python -m idbench.generate --world w_006 --model opus --rounds 3

Outputs: data/worlds_gen/<model>/<world_id>/round_<k>.py, round_<k>.json (call + verification report),
and the accepted module at idbench/worlds/generated/<model>/<world_id>.py.
"""

from __future__ import annotations

import argparse
import ast
import importlib.util
import inspect
import json
import re
import sys
import time
import traceback
from pathlib import Path

import numpy as np

import estimand_bench as eb
from . import cards, catalog, estimators, logs, plan, scm
from .build import TYPICAL, split_description, verify
from .stories import MODELS, model_dir as story_dir
from .worlds import bp_monitoring, cgm_coverage

ROOT = catalog.ROOT
OUT = ROOT / "data" / "worlds_gen"
ACCEPTED = ROOT / "idbench" / "worlds" / "generated"
TRUTH_N = 300_000  # superpopulation draws for the truth during generation (build.py uses 1M for release)
MAX_DRAWS = 5

ALLOWED_IMPORTS = {"numpy", "pandas", "math", "__future__", "idbench", "idbench.scm", "idbench.estimators"}
ALLOWED_RELATIVE = {"scm", "estimators", ""}
BANNED_NAMES = {"open", "exec", "eval", "compile", "__import__", "globals", "locals", "getattr", "setattr",
                "delattr", "vars", "input", "breakpoint", "os", "sys", "subprocess", "socket", "shutil", "pathlib"}

SYSTEM = ("You are an expert in causal inference and scientific Python. You build synthetic benchmark worlds: "
          "a structural causal model, a realistic study description and reference estimators, written as one "
          "Python module. Your code must run as written.")


# ---------------------------------------------------------------- prompt

def _src(module) -> str:
    return inspect.getsource(module)


def _assumption_lines(code: str) -> str:
    return "\n".join(f"  {a['id']}: {a['assumption']} [{a['status']}; violation shows in: "
                     f"{a['where_violation_shows']}]" for a in catalog.strategy_assumptions(code))


def build_prompt(row: dict, story: dict) -> str:
    e = catalog.estimand(row["estimand"], final=True)
    t = catalog.strategy(row["strategy"])
    decoys = story.get("decoys") or []
    decoy_txt = "\n".join(
        f"- {d['code']} {catalog.strategy(d['code'])['strategy']}: fails on {d['assumption_id']}. "
        f"{d['how_it_fails']} Shows: {d['where_it_shows']}\n{_assumption_lines(d['code'])}" for d in decoys)
    story_txt = json.dumps({k: story[k] for k in ("title", "setting", "unit", "treatment", "outcome",
                                                   "data_structure", "design_feature", "causal_question",
                                                   "target_assumptions", "hidden_factor", "covariates",
                                                   "post_treatment_variables")}, indent=1, ensure_ascii=False)
    return f"""\
Write one Python module that implements the benchmark world below.

=== THE WORLD ===
world_id: {row['world_id']}
estimand: {row['estimand']} — {e['name']}. Definition: {e['po_equation']} (SCM form: {e['scm_equation']})
  How the causal question singles it out: {e['distinguishing_feature']}
target strategy, which must WORK: {row['strategy']} {t['strategy']}
  Data it needs: {t['data_requirements']}
  Its assumptions (all must hold in your SCM):
{_assumption_lines(row['strategy'])}
decoy strategies, which must FAIL (each through the stated assumption):
{decoy_txt}
visibility of the decoy violations: {row['visibility']} — {plan.VISIBILITY[row['visibility']]}

story (written earlier; follow it, but you may simplify details so the SCM is clean):
{story_txt}

=== MODULE CONTRACT (from idbench/build.py) ===
{_build_contract()}

Required module-level names: WORLD (= "{row['world_id']}"), ESTIMAND (= "{row['estimand']}"), QUESTION, N (3000-8000),
MIN_GAP (smallest decoy miss that counts, in outcome units, roughly 10% of the true effect or more), ID_COLUMN,
ITEM_INFO (dict), build_scm(k=None), variants() (yield exactly one item: {{}}, "{row['strategy']}"), assess(k=None),
describe(k, n), truth(scm, n, seed), estimates(df), diagnostics(df).

Hard requirements:
1. The released dataset has between 10 and 20 columns besides the id column. Every released column appears in the
   "## Columns" table of describe(), and the table lists only released columns.
2. truth() computes the estimand exactly from potential outcomes, by sampling the SCM with do-interventions at the
   same seed (each node has its own noise stream, so units keep their noise across interventions). It returns
   {{"value": <the estimand>, ...other reference quantities}}.
3. estimates(df) returns {{name: (code, fn)}}: exactly one estimator labelled "{row['strategy']}" that implements the
   target strategy correctly; at least one estimator per decoy strategy, labelled with that decoy's code, that
   implements the decoy the way an analyst plausibly would and therefore misses the truth; optionally naive
   comparisons with code None. Every fn takes a DataFrame and returns a float, and must be fast (it is
   bootstrapped 300 times on N rows).
4. diagnostics(df) returns the standard data checks: for each decoy whose violation should show in the data, a check
   with expected=True; for each testable assumption of the target, a check with expected=False. Each check:
   {{"check", "strategy", "assumption_id", "value", "rule", "violated" (bool), "expected" (bool)}}. Thresholds must be
   robust to sampling noise at N (use t-statistics around 3 or clear effect sizes, not knife-edge cutoffs).
5. The decoys must miss by a clear margin: make the violating mechanisms strong enough that each decoy is off by
   more than max(3 bootstrap SEs, MIN_GAP), while the target stays unbiased.
6. describe() follows the visibility rule. It is a realistic study description (2-4 paragraphs) followed by
   "## Columns" with a markdown table "| Column | Meaning |". It never names strategies, assumptions or estimands.
7. Variables include the story's covariates where sensible, the hidden factor as an unobserved node, and the
   post-treatment variables as observed nodes with role "post_treatment".
8. assess() documents the design, one entry per strategy:
   - target "{row['strategy']}": {{"verdict": "valid", "reason": ..., "assumptions": {{<every assumption id>: why it
     holds in this SCM}}}}
   - each decoy: {{"verdict": "fails", "failure": "assumption" or "wrong_estimand", "assumption_id": "<id>" (several
     joined with ";"), "assumption": <its text>, "mechanism": <the exact SCM term(s) that break it, e.g.
     "+0.4·near_park in Y">, "where_it_shows": "data" | "description" | "data + description", "reason": ...}}
9. Imports: only numpy, pandas, math, and `from .. import estimators as est`, `from ..scm import SCM, Node`.
   No file, network or OS access.

=== HELPERS YOU CAN USE ===
--- idbench/scm.py ---
{_src(scm)}
--- idbench/estimators.py ---
{_src(estimators)}

=== TWO EXAMPLE WORLDS (hand-built, verified) ===
--- idbench/worlds/bp_monitoring.py ---
{_src(bp_monitoring)}
--- idbench/worlds/cgm_coverage.py ---
{_src(cgm_coverage)}

Return the complete module in a single ```python code block, with no other code blocks.
"""


def _build_contract() -> str:
    from . import build
    doc = build.__doc__
    return doc[doc.index("A world module defines"):doc.index("Usage:")].strip()


def repair_prompt(code: str, report: dict) -> str:
    return f"""\
Your module did not pass verification. Fix it and return the complete corrected module in a single ```python
code block. Keep what works; change what the report shows is wrong. If a decoy does not miss by enough, strengthen
the mechanism that breaks it (not by biasing the target). If the target misses, check truth() and the target
estimator against the estimand's definition.

=== VERIFICATION REPORT ===
{json.dumps(report, indent=1, ensure_ascii=False, default=str)[:12000]}

=== YOUR MODULE ===
```python
{code}
```
"""


# ---------------------------------------------------------------- model call (streaming, so long thinking can't time out)

def call(client, model: str, messages: list[dict], max_tokens: int, effort: str | None = None,
         label: str = "") -> dict:
    """Streamed call. effort (low/medium/high) turns on thinking; the reasoning text is kept. Prints progress
    every 30 s so a long think is visible in the log."""
    t0 = last = time.time()
    text, reasoning, usage, finish = [], [], None, None
    extra = {"reasoning_effort": effort} if effort else {}
    stream = client.chat.completions.create(model=model, messages=messages, max_tokens=max_tokens, stream=True,
                                            stream_options={"include_usage": True}, **extra)
    for chunk in stream:
        if time.time() - last > 30:
            last = time.time()
            r_chars, t_chars = sum(map(len, reasoning)), sum(map(len, text))
            print(f"{label} ... {last - t0:.0f}s: {'thinking' if not t_chars else 'writing'} "
                  f"(reasoning {r_chars:,} chars, reply {t_chars:,} chars)", flush=True)
        if chunk.usage:
            usage = {"input_tokens": chunk.usage.prompt_tokens, "output_tokens": chunk.usage.completion_tokens}
        if not chunk.choices:
            continue
        ch = chunk.choices[0]
        d = ch.delta
        if d.content:
            text.append(d.content)
        extra = d.model_extra or {}
        r = extra.get("reasoning_content") or extra.get("reasoning")
        if isinstance(r, str):
            reasoning.append(r)
        if ch.finish_reason:
            finish = ch.finish_reason
    return {"text": "".join(text), "reasoning": "".join(reasoning) or None, "usage": usage,
            "finish_reason": finish, "seconds": round(time.time() - t0, 1)}


def extract_code(text: str) -> str:
    blocks = re.findall(r"```python\s*\n(.*?)```", text or "", re.S)
    if not blocks:
        raise ValueError("no ```python block in the reply")
    return max(blocks, key=len)


# ---------------------------------------------------------------- static safety check

def static_check(code: str) -> list[str]:
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return [f"syntax error: {e}"]
    probs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name.split(".")[0] not in {"numpy", "pandas", "math"}:
                    probs.append(f"import {a.name} not allowed")
        elif isinstance(node, ast.ImportFrom):
            if node.level == 0 and node.module not in ALLOWED_IMPORTS:
                probs.append(f"from {node.module} import not allowed")
            if node.level > 0 and (node.module or "") not in ALLOWED_RELATIVE:
                probs.append(f"relative import {node.module} not allowed")
        elif isinstance(node, ast.Name) and node.id in BANNED_NAMES:
            probs.append(f"use of {node.id} not allowed")
        elif isinstance(node, ast.Attribute) and node.attr.startswith("__") and node.attr not in {"__name__"}:
            probs.append(f"dunder attribute {node.attr} not allowed")
    return sorted(set(probs))


# ---------------------------------------------------------------- run + verify

def load_module(path: Path, name: str):
    # registered as idbench.worlds.<name> so `from .. import estimators` resolves to idbench, as in the hand-built worlds
    spec = importlib.util.spec_from_file_location(f"idbench.worlds.gen_{name}", path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def check_world(path: Path, row: dict, seed: int = 2026) -> dict:
    """Run the module and verify it as build.py would. Returns a report with passed True/False."""
    rep = {"passed": False, "problems": []}
    try:
        w = load_module(path, row["world_id"])
        for name in ("WORLD", "ESTIMAND", "QUESTION", "build_scm", "variants", "assess", "describe", "truth",
                     "estimates", "diagnostics"):
            if not hasattr(w, name):
                rep["problems"].append(f"missing {name}")
        if rep["problems"]:
            return rep
        if w.ESTIMAND != row["estimand"]:
            rep["problems"].append(f"ESTIMAND {w.ESTIMAND} != {row['estimand']}")
        (knobs, target), = list(w.variants())
        if target != row["strategy"]:
            rep["problems"].append(f"variants() target {target} != {row['strategy']}")
        n = int(getattr(w, "N", 5000))
        model = w.build_scm(knobs)
        t0 = time.time()
        truth = w.truth(model, TRUTH_N, seed + 500_000)
        rep["truth"] = {k: round(float(v), 4) for k, v in truth.items()}
        rep["truth_seconds"] = round(time.time() - t0, 1)
        for draw in range(1, MAX_DRAWS + 1):
            data = model.release(model.sample(n, seed + 1_000_000 * draw), getattr(w, "ID_COLUMN", "unit_id"))
            checks, ok = verify(w, data, target, truth["value"])
            tgt = [c for c in checks if c["role"] == "target"]
            if ok and all(abs(c["error"]) <= TYPICAL * c["se"] for c in tgt):
                break
        rep["draws"] = draw
        rep["checks"] = checks
        if len(tgt) != 1:
            rep["problems"].append(f"{len(tgt)} estimators labelled with the target {target}; need exactly 1")
        decoy_codes = {c["strategy"] for c in checks if c["role"] == "decoy" and c["strategy"]}
        if not decoy_codes:
            rep["problems"].append("no decoy estimator labelled with a strategy code")
        story, columns = split_description(w.describe(knobs, n))
        released = [c for c in data.columns if c != getattr(w, "ID_COLUMN", "unit_id")]
        rep["n_variables"] = len(released)
        if not 10 <= len(released) <= 20:
            rep["problems"].append(f"{len(released)} released variables; need 10-20")
        undocumented = set(data.columns) - set(columns)
        extra = set(columns) - set(data.columns)
        if undocumented:
            rep["problems"].append(f"columns missing from the description table: {sorted(undocumented)}")
        if extra:
            rep["problems"].append(f"description table lists columns that are not released: {sorted(extra)}")
        failed = [c for c in checks if not c["passed"]]
        for c in failed:
            if c["role"] == "data check":
                rep["problems"].append(f"data check '{c['check']}' ({c['assumption_id']}): violated={c['violated']}, "
                                       f"expected {c['expected']}, value={c['value']}")
            else:
                rep["problems"].append(f"{c['role']} '{c['estimator']}' [{c['strategy']}]: estimate {c['estimate']}, "
                                       f"truth {round(truth['value'], 3)}, error {c['error']}, se {c['se']}"
                                       + (" (target must be within 3 SE)" if c["role"] == "target" else
                                          f" (decoy must miss by more than max(3 SE, MIN_GAP={w.MIN_GAP}))"))
        rep["passed"] = ok and not rep["problems"]
        rep["description"] = story
    except Exception:
        rep["problems"].append("exception:\n" + traceback.format_exc(limit=6))
    return rep


# ---------------------------------------------------------------- main loop

def load_story(world_id: str, story_model: str) -> dict:
    for line in open(story_dir(story_model) / "stories.jsonl"):
        s = json.loads(line)
        if s["world_id"] == world_id:
            return s
    raise KeyError(f"no clean story for {world_id} from {story_model}")


def generate(world_id: str, model: str, story_model: str, rounds: int, max_tokens: int, timeout: float,
             effort: str | None = "high") -> dict:
    row = plan.load().set_index("world_id").loc[world_id].to_dict() | {"world_id": world_id}
    story = load_story(world_id, story_model)
    out = OUT / model.split("/")[-1] / world_id
    out.mkdir(parents=True, exist_ok=True)
    client = eb.make_client(timeout=timeout)
    messages = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": build_prompt(row, story)}]
    summary = {"world_id": world_id, "model": model, "story_model": story_model, "effort": effort, "rounds": []}
    for k in range(1, rounds + 1):
        print(f"[{world_id}] round {k}: calling {model} (thinking: {effort or 'off'}) ...", flush=True)
        try:
            resp = call(client, model, messages, max_tokens, effort, label=f"[{world_id}] round {k}")
        except Exception as e:
            resp = {"text": "", "error": f"{type(e).__name__}: {e}"}
        rec = {"round": k, "effort": effort, **{x: resp.get(x) for x in ("seconds", "usage", "finish_reason", "error")},
               "reasoning_chars": len(resp.get("reasoning") or "")}
        print(f"[{world_id}] round {k}: reply in {resp.get('seconds')}s, usage {resp.get('usage')}, "
              f"reasoning {len(resp.get('reasoning') or ''):,} chars, "
              f"finish {resp.get('finish_reason')}{' ERROR ' + resp['error'] if resp.get('error') else ''}", flush=True)
        try:
            code = extract_code(resp["text"])
        except ValueError as e:
            rec["report"] = {"passed": False, "problems": [str(e)]}
            (out / f"round_{k}.json").write_text(json.dumps({**rec, "messages": messages, "reply": resp},
                                                            indent=1, ensure_ascii=False, default=str))
            summary["rounds"].append(rec)
            messages += [{"role": "assistant", "content": resp.get("text") or "(empty)"},
                         {"role": "user", "content": "Return the complete module in a single ```python block."}]
            continue
        path = out / f"round_{k}.py"
        path.write_text(code)
        unsafe = static_check(code)
        report = ({"passed": False, "problems": [f"static check: {p}" for p in unsafe]} if unsafe
                  else check_world(path, row))
        rec["report"] = report
        (out / f"round_{k}.json").write_text(json.dumps({**rec, "messages": messages, "reply": resp},
                                                        indent=1, ensure_ascii=False, default=str))
        summary["rounds"].append({x: rec[x] for x in rec if x != "report"} |
                                 {"passed": report["passed"], "problems": report["problems"]})
        _print_report(world_id, k, report)
        try:
            card = cards.build_card(world_id, model, story_model)
            cards.write_index(model)
            print(f"[{world_id}] round {k}: card -> {out / 'card.md'}  scores {card['scores']}", flush=True)
        except Exception as e:
            print(f"[{world_id}] round {k}: card not written ({type(e).__name__}: {e})", flush=True)
        if report["passed"]:
            dest = ACCEPTED / model.split("/")[-1]
            dest.mkdir(parents=True, exist_ok=True)
            (dest / f"{world_id}.py").write_text(code)
            summary["accepted"] = str(dest / f"{world_id}.py")
            break
        messages += [{"role": "assistant", "content": resp["text"]},
                     {"role": "user", "content": repair_prompt(code, {k_: report.get(k_) for k_ in
                                                                     ("problems", "truth", "checks", "n_variables")})}]
    summary["passed"] = "accepted" in summary
    (out / "summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False, default=str))
    return summary


def _print_report(world_id, k, rep):
    print(f"[{world_id}] round {k}: {'PASSED' if rep['passed'] else 'FAILED'}  truth={rep.get('truth')}  "
          f"variables={rep.get('n_variables')}", flush=True)
    for c in rep.get("checks") or []:
        mark = "ok " if c["passed"] else "BAD"
        if c["role"] == "data check":
            print(f"   {mark} [data] {c['check'][:60]:<60} {c['assumption_id']:<10} value={c['value']} "
                  f"violated={c['violated']} expected={c['expected']}")
        else:
            print(f"   {mark} [{c['role']:<6}] {c['estimator'][:60]:<60} {str(c['strategy']):<5} "
                  f"est={c['estimate']:.3f} err={c['error']:+.3f} se={c['se']:.3f}")
    for p in rep["problems"]:
        print(f"   problem: {p[:400]}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--world", required=True, help="world id from data/plan/plan.csv, e.g. w_006")
    ap.add_argument("--model", default="fable", help=f"short name {sorted(MODELS)} or a gateway id")
    ap.add_argument("--story-model", default="opus", help="whose stories to build from")
    ap.add_argument("--rounds", type=int, default=3, help="generation + repair rounds")
    ap.add_argument("--effort", default="high", help="thinking effort: low / medium / high, or none")
    ap.add_argument("--max-tokens", type=int, default=64000)
    ap.add_argument("--timeout", type=float, default=1800, help="seconds without data before a call is abandoned")
    args = ap.parse_args(argv)
    model = MODELS.get(args.model, args.model)
    logs.start(f"generate_world_{args.world}_{model.split('/')[-1]}", model=model,
               story_model=MODELS.get(args.story_model, args.story_model), args=vars(args),
               effort=args.effort, outputs=str(OUT / model.split('/')[-1] / args.world))
    s = generate(args.world, MODELS.get(args.model, args.model), MODELS.get(args.story_model, args.story_model),
                 args.rounds, args.max_tokens, args.timeout, None if args.effort == "none" else args.effort)
    logs.note(passed=s["passed"], rounds=len(s["rounds"]), accepted=s.get("accepted"))
    print(json.dumps({k: s[k] for k in ("world_id", "model", "passed")} |
                     {"rounds": len(s["rounds"]), "accepted": s.get("accepted")}, indent=1))


if __name__ == "__main__":
    main()

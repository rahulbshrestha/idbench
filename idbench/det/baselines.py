"""Three prompting baselines on the deterministic worlds. Every baseline gives the model a Python sandbox holding
the full CSV, the dataset description and the causal question.

    A  open:        description + CSV + question. "Answer the question." Nothing about estimands or strategies.
    B  no list:     A + "name the estimand, say which identification strategies are valid here, pick one". No lists;
                    the model names things in its own words.
    C  with lists:  A + the estimand list and the full list of 38 identification strategies; answer with codes.

A and B answers are free text, so a judge model (azure/claude-sonnet-5-5) maps each transcript to catalog codes:
the estimand, the strategies the model said are valid, the one it used, and whether it said "not answerable".
C answers with codes directly. All three are then scored by evaluate.score_one, on the same world sample.

    python -m idbench.det.baselines --model azure/gpt-5-mini --baseline A --limit 200
    python -m idbench.det.baselines --score runs/det/base_A_azure_gpt-5-mini     # re-score
"""

from __future__ import annotations

import argparse
import json
import random
import re
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd

from .. import catalog, logs
from .common import FINAL_ESTIMANDS, POINT_STRATEGIES, strategy_name
from .evaluate import (JUDGE_MODEL, RUNS, SYSTEM, build_code_prompt, metrics, parse, score_one,
                       worlds)

MAX_OUT = 32000
ESTS = lambda: "\n".join(f"{e}: {catalog.estimand(e, final=True)['name']}" for e in FINAL_ESTIMANDS)  # noqa: E731
STRATS = lambda: "\n".join(f"{c}: {strategy_name(c)}" for c in POINT_STRATEGIES)  # noqa: E731


def desc_of(w: Path) -> str:
    return re.sub(r"^# \S+\n", "", (w / "description.md").read_text()).strip()


def prompt_A(w: Path, path: str) -> str:
    return f"""{desc_of(w)}

The data are in a CSV file at {path} in your Python environment.

Answer the question. When you are done, end with this JSON object (answerable = false and nulls if the question \
cannot be answered from these data):
{{"answerable": true or false, "estimate": <number or null>, "ci_95": [<lower>, <upper>] or null}}
"""


def prompt_B(w: Path, path: str) -> str:
    return f"""{desc_of(w)}

The data are in a CSV file at {path} in your Python environment.

1. Name the causal estimand the question asks for.
2. Think about which identification strategies could identify it here. For each, state its assumptions and check \
them: test in Python every assumption the data can test, and use the description for the rest.
3. List every identification strategy whose assumptions hold here and that identifies that estimand. If none \
works, say the estimand is not identified.
4. Pick the one strategy you would use and estimate the estimand with it, with a 95% confidence interval, in the \
outcome's units.

When you are done, end with this JSON object (name things in your own words):
{{"estimand": "<name>", "identified": true or false, "valid_strategies": ["<name>", "..."], \
"chosen_strategy": "<name or none>", "estimate": <number or null>, "ci_95": [<lower>, <upper>] or null}}
"""


PROMPTS = {"A": prompt_A, "B": prompt_B, "C": build_code_prompt}


NOTES = {
    "A": "The model was not asked to list valid strategies; valid_strategies is the ones it explicitly endorsed, "
         "else just the one it used.",
    "CAIS": "The transcript is the output of an automated pipeline (CAIS). valid_strategies = the strategies it "
            "retained as candidates or used. If it stopped without an estimate, said_not_answerable = true. Add two "
            "keys to the JSON: \"estimate\": <its point estimate or null> and \"ci_95\": [lo, hi] or null.",
}


def judge(client, baseline: str, transcript: str) -> dict | None:
    from estimand_bench import chat_full
    prompt = f"""Below is the transcript of a model answering a causal question from a dataset. Lines after \
[ran Python] are code it executed, with the printed output.

Map the model's final answer to the lists below. Use only what the model said or did; do not judge whether it was \
right. Reply with only this JSON object:
{{"estimand": "<code of the estimand the model said it targets or actually estimated, or none>",
  "valid_strategies": ["<codes of every strategy the model explicitly said is valid / its assumptions hold here>"],
  "chosen_strategy": "<code of the strategy the model used for its final answer, or none>",
  "said_not_answerable": true or false,
  "note": "<one sentence; say if a mapping was ambiguous>"}}

{NOTES.get(baseline, "")}

## Estimands
{ESTS()}

## Identification strategies
{STRATS()}

## Transcript
{transcript}
"""
    for _ in range(3):
        out = chat_full(client, JUDGE_MODEL, "You grade transcripts of an AI model doing a causal analysis. "
                        "Be exact and literal.", prompt)
        j = parse(out["text"])
        if j:
            return j
    return None


def run_one(args) -> dict:
    client, model, baseline, w, out = args
    f = out / "replies" / f"{w.name}.json"
    if f.exists():
        return json.loads(f.read_text())
    from ..run import GATEWAY, steps_from, transcript_text
    t0 = time.time()
    try:
        container = client.containers.create(name=f"idb-{baseline}-{w.name}"[:60], extra_body=GATEWAY)
        cfile = client.containers.files.create(container.id, file=open(w / "data.csv", "rb"), extra_body=GATEWAY)
    except Exception as e:
        return {"world_id": w.name, "set": w.parent.name, "error": f"container: {e}"}
    prompt = PROMPTS[baseline](w, cfile.path)
    params = {"model": model, "tools": [{"type": "code_interpreter", "container": container.id}],
              "include": ["code_interpreter_call.outputs"], "max_output_tokens": MAX_OUT}
    history = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt}]
    steps, usage, text, err = [], {"input_tokens": 0, "output_tokens": 0}, "", None
    try:
        for turn in range(3):
            for wait in (15, 30, 60, 120, 180, 240, 300, 300, 0):
                try:
                    resp = client.responses.create(input=history, **params)
                    break
                except Exception as e:
                    if wait == 0 or not any(s in str(e) for s in ("429", "rate limit", "timed out", "500", "502", "503")):
                        raise
                    time.sleep(wait)
            new = steps_from(resp)
            steps += new
            usage["input_tokens"] += resp.usage.input_tokens
            usage["output_tokens"] += resp.usage.output_tokens
            text = resp.output_text or ""
            if parse(text):
                break
            history.append({"role": "assistant", "content": transcript_text(new)})
            history.append({"role": "user", "content": "Please finish and end with the JSON object in the requested format."})
    except Exception as e:
        err = f"{type(e).__name__}: {e}"
    try:
        client.containers.delete(container.id, extra_query=GATEWAY)
    except Exception:
        pass
    rec = {"world_id": w.name, "set": w.parent.name, "model": model, "baseline": baseline, "prompt": prompt,
           "reply": text, "usage": usage, "error": err, "code_runs": sum(s["type"] == "code" for s in steps),
           "seconds": round(time.time() - t0, 1), "steps": steps}
    if baseline in ("A", "B") and not err:
        rec["judge"] = judge(client, baseline, transcript_text(steps))
    TRANSIENT = ("Connection error", "timed out", "429", "rate limit", "504", "502", "503")
    if not (err and any(t in err for t in TRANSIENT)):
        f.write_text(json.dumps(rec, indent=1, default=str))
    else:
        print(f"{w.name}: {err[:200]} (not saved; retried on resume)", flush=True)
    return rec


def to_answer(rec: dict) -> dict | None:
    """The answer in C's code format, so evaluate.score_one scores all three baselines the same way."""
    own = parse(rec.get("reply")) or {}
    if rec.get("baseline") == "C" or "judge" not in rec:
        return own or None
    j = rec.get("judge")
    if not j:
        return None
    no = bool(j.get("said_not_answerable")) or own.get("answerable") is False or own.get("identified") is False
    chosen = str(j.get("chosen_strategy") or "none")
    valid = [] if no else (j.get("valid_strategies") or ([chosen] if chosen.lower() != "none" else []))
    return {"estimand": j.get("estimand"), "identified": not no, "valid_strategies": valid,
            "chosen_strategy": "none" if no else chosen, "estimate": own.get("estimate"), "ci_95": own.get("ci_95")}


def score_dir(out: Path) -> str:
    recs = [json.loads(f.read_text()) for f in sorted((out / "replies").glob("*.json"))]
    rows = []
    for r in recs:
        ans = to_answer(r)
        rows.append(score_one({**r, "reply": json.dumps(ans) if ans else None}))
    df = pd.DataFrame(rows)
    if df.empty or "parsed" not in df:
        return "no scored replies yet"
    df.to_csv(out / "results.csv", index=False)
    usage = pd.DataFrame([r.get("usage") or {} for r in recs])
    m = metrics(df) + (f"\nTokens: {int(usage.input_tokens.sum()):,} in, {int(usage.output_tokens.sum()):,} out; "
                       f"errors: {sum(bool(r.get('error')) for r in recs)}\n" if "input_tokens" in usage else "")
    (out / "metrics.md").write_text(m)
    return m


def score_cais(cdir: Path, workers: int = 8) -> str:
    """CAIS records (from cais_run.py): the judge reads CAIS's result and explanation, maps them to codes and pulls
    out the estimate; the mapping is cached next to each record. Scored like A and B."""
    from estimand_bench import make_client
    client = make_client(300)
    files = sorted(f for f in cdir.glob("*.json") if not f.name.endswith(".judge.json"))

    def one(f):
        r = json.loads(f.read_text())
        jf = f.with_suffix(".judge.json")
        if jf.exists():
            j = json.loads(jf.read_text())
        elif r.get("error"):
            j = None
        else:
            codes = json.loads((Path(__file__).parent / "cais_estimands.json").read_text())
            names = "\n".join(f"{k}: {v}" for k, v in codes.items())
            j = judge(client, "CAIS", f"CAIS estimand codes:\n{names}\n\n"
                      f"CAIS result:\n{json.dumps(r.get('result'), default=str)[:12000]}")
            if j:
                jf.write_text(json.dumps(j, indent=1))
        return r, j

    with ThreadPoolExecutor(workers) as ex:
        pairs = list(ex.map(one, files))
    rows = []
    for r, j in pairs:
        ans = None
        if j:
            res = r.get("result") or {}
            status = (res.get("status") or (res.get("results") or {}).get("status")) if isinstance(res, dict) else None
            # indeterminate / unsupported = CAIS could not choose or has no estimator; neither is a claim that the
            # estimand is not identified. "not_identified" (patched CAIS) is such a claim.
            indeterminate = status in ("indeterminate_identification_strategy", "unsupported_estimand_or_design")
            # indeterminate = CAIS kept several candidates and could not choose; that is not a "not identified" claim
            no = bool(j.get("said_not_answerable")) and not indeterminate
            chosen = str(j.get("chosen_strategy") or "none")
            ans = {"estimand": j.get("estimand"), "identified": not no,
                   "valid_strategies": [] if no else (j.get("valid_strategies") or ([chosen] if chosen.lower() != "none" else [])),
                   "chosen_strategy": "none" if no else chosen, "estimate": j.get("estimate"), "ci_95": j.get("ci_95")}
            # Patched CAIS reports its list itself: use it as is rather than the judge's reading.
            if isinstance(res, dict) and isinstance(res.get("valid_strategies"), list):
                ans["valid_strategies"] = [] if no else res["valid_strategies"]
                if res.get("chosen_strategy"):
                    ans["chosen_strategy"] = res["chosen_strategy"]
        rows.append(score_one({"world_id": r["world_id"], "set": r["set"], "reply": json.dumps(ans) if ans else None}))
    df = pd.DataFrame(rows)
    if df.empty or "parsed" not in df:
        return "no scored records yet"
    df.to_csv(cdir / "results.csv", index=False)
    m = metrics(df) + f"\nCAIS errors: {sum(bool(r.get('error')) for r, _ in pairs)} of {len(pairs)}\n"
    (cdir / "metrics.md").write_text(m)
    return m


def sample(limit: int | None) -> list[Path]:
    ws = worlds()
    random.Random(20261116).shuffle(ws)
    return ws[:limit] if limit else ws


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model")
    ap.add_argument("--baseline", choices=["A", "B", "C"])
    ap.add_argument("--limit", type=int)
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--score")
    ap.add_argument("--score-cais", help="a runs/det/cais_<routing>_<model> directory")
    a = ap.parse_args()
    if a.score_cais:
        print(score_cais(Path(a.score_cais)))
        return
    if a.score:
        print(score_dir(Path(a.score)))
        return
    from estimand_bench import make_client
    out = RUNS / f"base_{a.baseline}_{a.model.replace('/', '_')}"
    (out / "replies").mkdir(parents=True, exist_ok=True)
    ws = sample(a.limit)
    logs.start(f"det_base_{a.baseline}_{a.model.replace('/', '_')}", model=a.model, baseline=a.baseline,
               n_worlds=len(ws), outputs=str(out))
    client, t0 = make_client(900), time.time()
    with ThreadPoolExecutor(a.workers) as ex:
        for i, rec in enumerate(ex.map(run_one, [(client, a.model, a.baseline, w, out) for w in ws]), 1):
            if i % 10 == 0 or i == len(ws):
                print(f"[{i}/{len(ws)}] {time.time() - t0:.0f}s", flush=True)
    print(score_dir(out))
    logs.note(outputs=str(out))


if __name__ == "__main__":
    main()

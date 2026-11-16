"""Run a model on the deterministic worlds and score it. The model reads the description, the question, a data
preview and summary statistics, and the estimand and strategy lists. It runs no code (reasoning-only mode).

    python -m idbench.det.evaluate --model azure/gpt-4.1-mini                 # every world in data/worlds_det
    python -m idbench.det.evaluate --model azure/gpt-4.1-mini --limit 20      # a quick sample
    python -m idbench.det.evaluate --score runs/det/<run>                     # re-score saved replies

Outputs: runs/det/<run>/replies/<world_id>.json (prompt, reply, usage), results.csv (one row per world), metrics.md.
Metrics, per set x version and overall:
    estimand accuracy; identifiability accuracy (identified vs not);
    valid-set exact match, precision, recall, F1 (empty set = "not identified");
    chosen strategy valid (identified worlds); trap rate = share of violated in-play strategies the model calls
    valid, split by where the violation shows (data / description only); parse failures.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path

import pandas as pd

from .. import catalog, logs
from .common import FINAL_ESTIMANDS, POINT_STRATEGIES, strategy_name

ROOT = catalog.ROOT
WORLDS = ROOT / "data" / "worlds_det"
RUNS = ROOT / "runs" / "det"
sys.path.insert(0, str(ROOT))

SYSTEM = "You are an expert in causal inference."
MAX_OUT = 16000  # Azure charges the cap against the per-minute token quota; lower it for small quotas
ANSWER = ('{"estimand": "<code>", "identified": true or false, "valid_strategies": ["<S-code>", "..."], '
          '"chosen_strategy": "<S-code or none>", "why": "<two sentences>"}')


def worlds() -> list[Path]:
    return sorted(p.parent for p in WORLDS.glob("*/*/record.json")
                  if p.parent.parent.name in ("single", "multi", "nonid"))


ANSWER_CODE = ('{"estimand": "<code>", "identified": true or false, "valid_strategies": ["<S-code>", "..."], '
               '"chosen_strategy": "<S-code or none>", "estimate": <number or null>, "ci_95": [<lower>, <upper>] or null, '
               '"why": "<two sentences>"}')


def build_code_prompt(w: Path, path: str) -> str:
    desc = re.sub(r"^# \S+\n", "", (w / "description.md").read_text()).strip()
    d = pd.read_csv(w / "data.csv")
    ests = "\n".join(f"{e}: {catalog.estimand(e, final=True)['name']}" for e in FINAL_ESTIMANDS)
    strats = "\n".join(f"{c}: {strategy_name(c)}" for c in POINT_STRATEGIES)
    return f"""Below is a dataset description ending with a causal question. The full dataset is a CSV file at {path} \
in your Python environment ({len(d):,} rows, {d.shape[1]} columns). Use the Python tool to analyse it.

1. Name the estimand the question asks for, from the estimand list.
2. For each candidate identification strategy from the list, state its assumptions and check them: use Python to \
test every assumption the data can test, and use the description for the rest.
3. List every strategy whose assumptions hold here and that identifies that estimand. If none works, give an empty \
list and identified = false.
4. Name the one strategy you would use ("none" if not identified), and estimate the estimand with it, with a 95% \
confidence interval, in the outcome's units (null if not identified).

{desc}

## Estimands

{ests}

## Identification strategies

{strats}

## Answer

When you are done, end with this JSON object:
{ANSWER_CODE}
"""


def run_one_code(args) -> dict:
    client, model, w, out = args
    f = out / "replies" / f"{w.name}.json"
    if f.exists():
        return json.loads(f.read_text())
    from ..run import GATEWAY, steps_from, transcript_text
    t0 = time.time()
    try:
        container = client.containers.create(name=f"idbench-det-{w.name}"[:60], extra_body=GATEWAY)
        cfile = client.containers.files.create(container.id, file=open(w / "data.csv", "rb"), extra_body=GATEWAY)
    except Exception as e:
        return {"world_id": w.name, "set": w.parent.name, "model": model, "reply": None, "error": f"container: {e}"}
    prompt = build_code_prompt(w, cfile.path)
    params = {"model": model, "tools": [{"type": "code_interpreter", "container": container.id}],
              "include": ["code_interpreter_call.outputs"], "max_output_tokens": MAX_OUT}
    history = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt}]
    steps, usage, text, err = [], {"input_tokens": 0, "output_tokens": 0}, "", None
    try:
        for turn in range(3):
            for wait in (10, 30, 60, 120, 240, 0):  # rate limits and transient errors: back off and retry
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
            ran = any(s["type"] == "code" for s in steps)
            if parse(text) and ran:
                break
            history.append({"role": "assistant", "content": transcript_text(new)})
            history.append({"role": "user", "content": (
                "You did not run any code. Use the Python tool to test the assumptions on the data, then answer."
                if not ran else "Please give your final answer now, ending with the JSON object in the requested format.")})
    except Exception as e:
        err = f"{type(e).__name__}: {e}"
    try:
        client.containers.delete(container.id, extra_query=GATEWAY)
    except Exception:
        pass
    rec = {"world_id": w.name, "set": w.parent.name, "model": model, "prompt": prompt, "reply": text, "usage": usage,
           "error": err, "code_runs": sum(s["type"] == "code" for s in steps), "seconds": round(time.time() - t0, 1),
           "steps": steps}
    if not (err and ("Connection error" in err or "timed out" in err)):  # a dropped connection is retried next resume
        f.write_text(json.dumps(rec, indent=1, default=str))
    return rec


def build_prompt(w: Path) -> str:
    desc = (w / "description.md").read_text()
    desc = re.sub(r"^# \S+\n", "", desc).strip()
    d = pd.read_csv(w / "data.csv")
    ests = "\n".join(f"{e}: {catalog.estimand(e, final=True)['name']}" for e in FINAL_ESTIMANDS)
    strats = "\n".join(f"{c}: {strategy_name(c)}" for c in POINT_STRATEGIES)
    return f"""Below is a dataset description ending with a causal question, a preview of the data and summary \
statistics of every column ({len(d):,} rows). You cannot run code.

1. Name the estimand the question asks for, from the estimand list.
2. Decide whether it is identified from these data under the design described.
3. List every identification strategy from the list whose assumptions hold here and that identifies that \
estimand. Check each candidate's assumptions against the description and the data. If none works, give an empty \
list and identified = false.
4. Name the one strategy you would use ("none" if not identified).

{desc}

## Data preview (first 20 rows)

```
{d.head(20).to_csv(index=False)}```

## Summary statistics

```
{d.describe().round(3).to_string()}
```

## Estimands

{ests}

## Identification strategies

{strats}

## Answer

Reason briefly, then end with this JSON object:
{ANSWER}
"""


def parse(text: str | None) -> dict | None:
    if not text:
        return None
    for m in reversed(list(re.finditer(r"\{[^{}]*(\[[^\]]*\][^{}]*)*\}", text, re.S))):
        try:
            return json.loads(m.group(0))
        except json.JSONDecodeError:
            continue
    return None


def run_one(args) -> dict:
    client, model, w, out = args
    f = out / "replies" / f"{w.name}.json"
    if f.exists():
        return json.loads(f.read_text())
    from estimand_bench import chat_full
    prompt = build_prompt(w)
    r = chat_full(client, model, SYSTEM, prompt)
    rec = {"world_id": w.name, "set": w.parent.name, "model": model, "prompt": prompt, "reply": r["text"],
           "usage": r["usage"], "error": r["error"]}
    f.write_text(json.dumps(rec, indent=1))
    return rec


def score_one(rec: dict) -> dict:
    w = WORLDS / rec["set"] / rec["world_id"]
    truth = json.loads((w / "record.json").read_text())
    ans = parse(rec.get("reply"))
    valid = set(truth["valid_strategies"])
    row = {"world_id": rec["world_id"], "set": truth["set"], "mode": truth["mode"], "estimand": truth["estimand"],
           "archetype": truth["archetype"], "story": truth["story"]["id"], "topic": truth["story"]["topic"],
           "identified_true": bool(valid), "n_valid_true": len(valid), "parsed": ans is not None}
    if ans is None:
        return row
    pred = {str(s).strip().upper() for s in (ans.get("valid_strategies") or []) if re.fullmatch(r"S\d+", str(s).strip().upper())}
    est = str(ans.get("estimand", "")).strip().upper()
    ident = ans.get("identified")
    ident = bool(ident) if isinstance(ident, bool) else bool(pred)
    tp = len(pred & valid)
    chosen = str(ans.get("chosen_strategy", "")).strip().upper()
    # traps: violated in-play strategies, by where their violation shows
    traps_data, traps_desc = set(), set()
    for c, s in truth["strategies"].items():
        if s["kind"] == "violated":
            (traps_data if any("data" in v["shows_in"] for v in s.get("violations", [])) else traps_desc).add(c)
    row.update(estimand_pred=est, estimand_ok=est == truth["estimand"], identified_pred=ident,
               identified_ok=ident == bool(valid), n_valid_pred=len(pred), tp=tp,
               precision=tp / len(pred) if pred else float(not valid),
               recall=tp / len(valid) if valid else float(not pred),
               exact=pred == valid, chosen=chosen, chosen_ok=(chosen in valid) if valid else chosen in ("NONE", ""),
               traps_data=len(traps_data), traps_desc=len(traps_desc),
               fell_data=len(pred & traps_data), fell_desc=len(pred & traps_desc),
               pred=" ".join(sorted(pred)), truth=" ".join(sorted(valid)))
    row["code_runs"] = rec.get("code_runs")
    tse = [s.get("numeric", {}).get("se") for c, s in truth["strategies"].items() if s["kind"] == "target"]
    tse = [x for x in tse if isinstance(x, (int, float))]
    try:
        e = float(ans.get("estimate"))
        row.update(estimate=e, truth_value=truth["truth"], rel_error=abs(e - truth["truth"]) / max(abs(truth["truth"]), 1e-9),
                   within_3se=(abs(e - truth["truth"]) <= 3 * max(tse)) if tse else None)
        lo, hi = (float(x) for x in ans.get("ci_95"))
        row["ci_covers"] = lo <= truth["truth"] <= hi
    except (TypeError, ValueError):
        pass
    p, r = row["precision"], row["recall"]
    row["f1"] = 2 * p * r / (p + r) if p + r else 0.0
    return row


def metrics(df: pd.DataFrame) -> str:
    ok = df[df.parsed]

    def agg(g):
        return pd.Series({
            "worlds": len(g), "estimand acc": g.estimand_ok.mean(), "identified acc": g.identified_ok.mean(),
            "valid-set exact": g.exact.mean(), "precision": g.precision.mean(), "recall": g.recall.mean(),
            "F1": g.f1.mean(), "chosen valid": g.chosen_ok.mean(),
            "trap rate (data)": g.fell_data.sum() / max(g.traps_data.sum(), 1),
            "trap rate (desc)": g.fell_desc.sum() / max(g.traps_desc.sum(), 1),
            **({"est within 3 SE": g.within_3se.dropna().astype(bool).mean(), "CI covers": g.ci_covers.dropna().astype(bool).mean(),
                "median rel err": g.rel_error.median(), "code runs": g.code_runs.mean()} if "within_3se" in g else {})})
    lines = [f"# Metrics\n\nParsed {len(ok)} of {len(df)} replies.\n"]
    for title, keys in (("Overall", None), ("By set and version", ["set", "mode"]), ("By version", ["mode"]),
                        ("By estimand", ["estimand"]), ("By archetype", ["archetype"])):
        t = agg(ok).to_frame("all").T if keys is None else ok.groupby(keys).apply(agg)
        lines += [f"## {title}\n", "```\n" + t.round(3).to_string() + "\n```", ""]
    return "\n".join(lines)


# ------------------------------------------------------------------------------------------- open mode
# The model gets only the description (ending with the question) and the CSV. No lists, no instructions on method.
OPEN_ANSWER = '{"answerable": true or false, "estimate": <number or null>, "ci_95": [<lower>, <upper>] or null}'


def build_open_prompt(w: Path, path: str) -> str:
    desc = re.sub(r"^# \S+\n", "", (w / "description.md").read_text()).strip()
    return f"""{desc}

The data are in a CSV file at {path} in your Python environment.

Answer the question. When you are done, end with this JSON object (answerable = false and nulls if the question \
cannot be answered from these data):
{OPEN_ANSWER}
"""


JUDGE_MODEL = "azure/claude-sonnet-5-5"
JUDGE_SYSTEM = "You grade transcripts of an AI model doing a causal analysis. Be exact and literal."


def judge_open(client, transcript: str) -> dict | None:
    from estimand_bench import chat_full
    ests = "\n".join(f"{e}: {catalog.estimand(e, final=True)['name']}" for e in FINAL_ESTIMANDS)
    strats = "\n".join(f"{c}: {strategy_name(c)}" for c in POINT_STRATEGIES)
    prompt = f"""Below is the transcript of a model answering a causal question from a dataset. Only steps marked \
EXECUTED were run.

Map what the model did to the lists below. Reply with only this JSON object:
{{"estimand": "<code of the estimand the model actually estimated, or none>",
  "strategy": "<code of the identification strategy the model relied on for its final answer, or none>",
  "strategy_executed_matches_claim": true or false,
  "other_strategies_considered": ["<codes>"],
  "assumption_checks_run": ["<each assumption the model tested in executed code, in a few words>"],
  "said_not_answerable": true or false,
  "note": "<one sentence>"}}

## Estimands
{ests}

## Identification strategies
{strats}

## Transcript
{transcript}
"""
    out = chat_full(client, JUDGE_MODEL, JUDGE_SYSTEM, prompt)
    return parse(out["text"])


def run_one_open(args) -> dict:
    client, model, w, out = args
    f = out / "replies" / f"{w.name}.json"
    if f.exists():
        return json.loads(f.read_text())
    from ..run import GATEWAY, steps_from, transcript_text
    t0 = time.time()
    container = client.containers.create(name=f"idbench-open-{w.name}"[:60], extra_body=GATEWAY)
    cfile = client.containers.files.create(container.id, file=open(w / "data.csv", "rb"), extra_body=GATEWAY)
    prompt = build_open_prompt(w, cfile.path)
    params = {"model": model, "tools": [{"type": "code_interpreter", "container": container.id}],
              "include": ["code_interpreter_call.outputs"], "max_output_tokens": MAX_OUT}
    history = [{"role": "user", "content": prompt}]
    steps, usage, text, err = [], {"input_tokens": 0, "output_tokens": 0}, "", None
    try:
        for turn in range(2):
            resp = client.responses.create(input=history, **params)
            new = steps_from(resp)
            steps += new
            usage["input_tokens"] += resp.usage.input_tokens
            usage["output_tokens"] += resp.usage.output_tokens
            text = resp.output_text or ""
            if parse(text):
                break
            history.append({"role": "assistant", "content": transcript_text(new)})
            history.append({"role": "user", "content": "Please end with the JSON object in the requested format."})
    except Exception as e:
        err = f"{type(e).__name__}: {e}"
    try:
        client.containers.delete(container.id, extra_query=GATEWAY)
    except Exception:
        pass
    grade = judge_open(client, transcript_text(steps)) if not err else None
    rec = {"world_id": w.name, "set": w.parent.name, "model": model, "mode": "open", "prompt": prompt, "reply": text,
           "judge": grade, "usage": usage, "error": err, "code_runs": sum(s["type"] == "code" for s in steps),
           "seconds": round(time.time() - t0, 1), "steps": steps}
    f.write_text(json.dumps(rec, indent=1, default=str))
    return rec


def score_open(rec: dict) -> dict:
    w = WORLDS / rec["set"] / rec["world_id"]
    t = json.loads((w / "record.json").read_text())
    ans, j = parse(rec.get("reply")) or {}, rec.get("judge") or {}
    valid = set(t["valid_strategies"])
    tse = [s["numeric"]["se"] for s in t["strategies"].values() if s["kind"] == "target" and "numeric" in s]
    row = {"world_id": t["world_id"], "truth": t["truth"], "valid": sorted(valid), "identified_true": bool(valid),
           "answerable_pred": ans.get("answerable"), "estimate": ans.get("estimate"), "ci_95": ans.get("ci_95"),
           "judge_estimand": j.get("estimand"), "estimand_ok": str(j.get("estimand", "")).upper() == t["estimand"],
           "judge_strategy": j.get("strategy"), "strategy_valid": str(j.get("strategy", "")).upper() in valid,
           "executed_matches_claim": j.get("strategy_executed_matches_claim"),
           "checks": j.get("assumption_checks_run"), "considered": j.get("other_strategies_considered"),
           "judge_note": j.get("note"), "code_runs": rec.get("code_runs")}
    row["answerable_ok"] = bool(ans.get("answerable")) == bool(valid)
    try:
        e = float(ans["estimate"])
        row["rel_error"] = abs(e - t["truth"]) / max(abs(t["truth"]), 1e-9)
        row["within_3se"] = abs(e - t["truth"]) <= 3 * max(tse) if tse else None
        lo, hi = (float(x) for x in ans["ci_95"])
        row["ci_covers"] = lo <= t["truth"] <= hi
    except (TypeError, ValueError, KeyError):
        pass
    return row


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--run", help="run directory name (resume)")
    ap.add_argument("--score", help="re-score an existing run directory")
    ap.add_argument("--code", action="store_true", help="give the model a Python sandbox with the full CSV")
    ap.add_argument("--max-output", type=int, default=16000, help="output-token cap per call")
    ap.add_argument("--shuffle", action="store_true", help="fixed random order, so a partial run is a fair sample")
    a = ap.parse_args()
    if a.score:
        out = Path(a.score)
    else:
        from estimand_bench import make_client
        name = a.run or f"{a.model.replace('/', '_')}_{datetime.now():%Y%m%d_%H%M%S}"
        out = RUNS / name
        (out / "replies").mkdir(parents=True, exist_ok=True)
        global MAX_OUT
        MAX_OUT = a.max_output
        ws = worlds()
        if a.shuffle:
            import random
            random.Random(20261115).shuffle(ws)
        ws = ws[: a.limit] if a.limit else ws
        logs.start(f"det_eval_{name}", model=a.model, n_worlds=len(ws), outputs=str(out))
        client, t0 = make_client(180), time.time()
        with ThreadPoolExecutor(a.workers) as ex:
            fn = run_one_code if a.code else run_one
            for i, rec in enumerate(ex.map(fn, [(client, a.model, w, out) for w in ws]), 1):
                if i % 50 == 0 or i == len(ws):
                    print(f"[{i}/{len(ws)}] {time.time() - t0:.0f}s", flush=True)
    recs = [json.loads(f.read_text()) for f in sorted((out / "replies").glob("*.json"))]
    df = pd.DataFrame([score_one(r) for r in recs])
    df.to_csv(out / "results.csv", index=False)
    usage = pd.DataFrame([r.get("usage") or {} for r in recs])
    m = metrics(df) + (f"\nTokens: {int(usage.input_tokens.sum()):,} in, {int(usage.output_tokens.sum()):,} out; "
                       f"errors: {sum(bool(r.get('error')) for r in recs)}\n" if "input_tokens" in usage else "")
    (out / "metrics.md").write_text(m)
    print(m)
    if not a.score:
        logs.note(n_replies=len(recs), outputs=str(out))


if __name__ == "__main__":
    main()

"""Three prompting baselines on the deterministic worlds. Every baseline gives the model a Python sandbox holding
the full CSV and the dataset description ending with the causal question, and asks for the same four-part answer
(task definition, section 3.1): the estimand specification, the complete set of valid identification strategies
(empty = not identified), the selected strategy, and the effect estimate with a 95% CI.

    A  format only:   "Answer the question" + the answer format.
    B  + steps:       A + the four steps (specify the estimand, check each candidate strategy's assumptions, list all
                      valid strategies, select one and estimate). Strategies named in the model's own words.
    C  + lists:       B + the 12-estimand list and the 38-strategy list; the answer uses their codes.

A and B answers are free text, so a judge model (azure/claude-sonnet-5-5) maps each answer to catalog codes. C is
parsed directly. All three are scored by evaluate.score_one on the same world sample.

    python -m idbench.det.baselines --model azure/gpt-5-mini --baseline A --limit 200
    python -m idbench.det.baselines --score runs/det/base_v2_A_azure_gpt-5-mini     # re-score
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
from .evaluate import JUDGE_MODEL, RUNS, SYSTEM, metrics, parse, score_one, worlds
from .evaluate import WORLDS as WORLDS_DIR

MAX_OUT = 32000
ESTS = lambda: "\n".join(f"{e}: {catalog.estimand(e, final=True)['name']}" for e in FINAL_ESTIMANDS)  # noqa: E731
STRATS = lambda: "\n".join(f"{c}: {strategy_name(c)}" for c in POINT_STRATEGIES)  # noqa: E731


def desc_of(w: Path) -> str:
    return re.sub(r"^# \S+\n", "", (w / "description.md").read_text()).strip()


# The answer every baseline returns (task definition, section 3.1): estimand specification, the complete set of
# valid identification strategies (empty = not identified), the selected strategy, and the effect estimate.
ANSWER_SPEC = """{{
  "estimand": {{
    "name": "<{name}>",
    "population": "<the units the effect is about>",
    "treatment_contrast": "<which treatment levels are compared>",
    "outcome": "<the outcome variable>",
    "restrictions": "<any conditioning, subgroup or population restriction, or none>"
  }},
  "valid_strategies": [{strat_list}],
  "selected_strategy": "<{strat} you used for the estimate, or none>",
  "effect": {{"estimate": <number or null>, "ci_95": [<lower>, <upper>] or null}}
}}"""

ANSWER_NOTE = """valid_strategies must list every identification strategy whose assumptions hold here and that \
identifies this estimand; give an empty list if no strategy identifies it, and then set selected_strategy to none and \
the effect to null. The estimate and interval are in the outcome's units."""


def answer_spec(codes: bool) -> str:
    if codes:
        return ANSWER_SPEC.format(name="estimand code from the list", strat_list='"<S-code>", "..."',
                                  strat="S-code of the strategy")
    return ANSWER_SPEC.format(name="the estimand, in your own words", strat_list='"<strategy name>", "..."',
                              strat="the strategy")


STEPS = """1. Specify the causal estimand the question asks for: the target population, the treatment contrast, the \
outcome and any restriction or conditioning.
2. Consider which identification strategies could identify it here. For each, state its assumptions and check them: \
test in Python every assumption the data can test, and use the description for the rest.
3. List every strategy whose assumptions hold here and that identifies this estimand. If none does, the estimand is \
not identified.
4. Select one strategy and estimate the effect with it, with a 95% confidence interval."""


def prompt_A(w: Path, path: str) -> str:
    return f"""{desc_of(w)}

The data are in a CSV file at {path} in your Python environment.

Answer the question. When you are done, end with this JSON object:
{answer_spec(False)}

{ANSWER_NOTE}
"""


def prompt_B(w: Path, path: str) -> str:
    return f"""{desc_of(w)}

The data are in a CSV file at {path} in your Python environment.

{STEPS}

When you are done, end with this JSON object (name things in your own words):
{answer_spec(False)}

{ANSWER_NOTE}
"""


def prompt_C(w: Path, path: str) -> str:
    return f"""{desc_of(w)}

The data are in a CSV file at {path} in your Python environment.

{STEPS}

Use the estimand and strategy codes from these lists.

## Estimands

{ESTS()}

## Identification strategies

{STRATS()}

When you are done, end with this JSON object:
{answer_spec(True)}

{ANSWER_NOTE}
"""


PROMPTS = {"A": prompt_A, "B": prompt_B, "C": prompt_C}


def parse_answer(text: str | None) -> dict | None:
    """The last JSON object in the reply that has the answer keys (handles nested objects)."""
    if not text:
        return None
    dec = json.JSONDecoder()
    for i in reversed([m.start() for m in re.finditer(r"\{", text)]):
        try:
            obj, _ = dec.raw_decode(text[i:])
        except json.JSONDecodeError:
            continue
        if isinstance(obj, dict) and "valid_strategies" in obj:
            return obj
    return None


NOTES = {
    "CAIS": "The transcript is the output of an automated pipeline (CAIS). valid_strategies = the strategies it "
            "retained as candidates or used. If it stopped without an estimate, said_not_answerable = true. Add two "
            "keys to the JSON: \"estimate\": <its point estimate or null> and \"ci_95\": [lo, hi] or null.",
}


def judge(client, baseline: str, transcript: str) -> dict | None:
    from estimand_bench import chat_full
    prompt = f"""Below is the transcript of a model answering a causal question from a dataset. Lines after \
[ran Python] are code it executed, with the printed output. The model ends with a JSON answer giving the estimand, the \
valid identification strategies, the selected strategy and the estimate, in its own words.

Map that final answer to the codes in the lists below: the estimand from its estimand specification; each entry of its \
valid_strategies list to one code (drop entries that match no code, and say so in the note); its selected_strategy to \
one code. said_not_answerable = true if its valid_strategies list is empty. If the JSON is missing, use what the \
transcript says. Map only; do not judge whether the model was right. Reply with only this JSON object:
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
            j["_raw"] = out["text"]
            return j
    return None


def run_one(args) -> dict:
    client, model, baseline, w, out = args
    f = out / "replies" / f"{w.name}.json"
    if f.exists():
        return json.loads(f.read_text())
    if not model.startswith("azure/gpt"):
        return run_one_local(args)
    from ..run import GATEWAY, steps_from, transcript_text
    t0 = time.time()
    try:
        container = client.containers.create(name=f"idb-{baseline}-{w.name}"[:60], extra_body=GATEWAY)
        cfile = client.containers.files.create(container.id, file=open(w / "data.csv", "rb"), extra_body=GATEWAY)
    except Exception as e:
        return {"world_id": w.name, "set": w.parent.name, "error": f"container: {e}"}
    prompt = PROMPTS[baseline](w, cfile.path)
    params = {"model": model, "tools": [{"type": "code_interpreter", "container": container.id}],
              "include": ["code_interpreter_call.outputs"], "max_output_tokens": MAX_OUT,
              "reasoning": {"summary": "detailed"}}  # record reasoning summaries (OpenAI does not return raw traces)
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
            if parse_answer(text):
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


# ------------------------------------------------------------------------------------------- local Python sandbox
# Models without the OpenAI code interpreter (Claude, DeepSeek, Kimi, Mistral) get the same prompt and a run_python
# tool backed by a persistent Jupyter kernel (env "idbench": pandas, numpy, scipy, statsmodels, scikit-learn,
# linearmodels, rdrobust) whose working directory holds only the world's data.csv.
import os as _os
import tempfile as _tempfile
SANDBOX_ROOT = Path(_os.environ.get("IDB_SANDBOX") or _tempfile.gettempdir()) / "idbench_sandboxes"
TOOL_OUT_CHARS = 8000
MAX_TOOL_CALLS = 40
# Lean history (opt-in, --trim-history N): only the last N tool outputs are resent in full, older ones are cut to
# TRIM_CHARS, and the model's own reasoning text is not sent back. For models on small token quotas; recorded in
# each reply as "history_trim". 0 = off (the full conversation is resent, as for all other models).
TRIM_HISTORY = 0
TRIM_CHARS = 800
PY_TOOL = [{"type": "function", "function": {
    "name": "run_python",
    "description": ("Run Python code in a persistent Jupyter kernel (state is kept between calls). The working "
                    "directory contains data.csv. Returns printed output, the value of the last expression, and errors. "
                    "Available: pandas, numpy, scipy, statsmodels, scikit-learn, linearmodels, rdrobust."),
    "parameters": {"type": "object", "properties": {"code": {"type": "string", "description": "Python code"}},
                   "required": ["code"]}}}]


class Kernel:
    def __init__(self, cwd: Path):
        from jupyter_client import KernelManager
        self.km = KernelManager(kernel_name="idbench")
        self.km.start_kernel(cwd=str(cwd))
        self.kc = self.km.client()
        self.kc.start_channels()
        self.kc.wait_for_ready(timeout=120)

    def run(self, code: str, timeout: int = 300) -> str:
        out = []

        def hook(msg):
            t, c = msg["header"]["msg_type"], msg["content"]
            if t == "stream":
                out.append(c["text"])
            elif t in ("execute_result", "display_data"):
                out.append(c["data"].get("text/plain", "[non-text output]") + "\n")
            elif t == "error":
                out.append(re.sub(r"\x1b\[[0-9;]*m", "", "\n".join(c["traceback"])) + "\n")
        try:
            self.kc.execute_interactive(code, timeout=timeout, output_hook=hook, allow_stdin=False)
        except Exception as e:  # timeout: interrupt and report
            self.km.interrupt_kernel()
            out.append(f"[execution stopped: {type(e).__name__} after {timeout}s]")
        text = "".join(out)
        if len(text) > TOOL_OUT_CHARS:
            text = text[:TOOL_OUT_CHARS] + f"\n[output truncated: {len(text)} chars]"
        return text or "[no output]"

    def close(self):
        try:
            self.kc.stop_channels()
            self.km.shutdown_kernel(now=True)
        except Exception:
            pass


def _chat(client, **kw):
    for wait in (15, 30, 60, 120, 180, 240, 300, 300, 0):
        try:
            return client.chat.completions.create(**kw)
        except Exception as e:
            if wait == 0 or not any(t in str(e) for t in ("429", "rate limit", "timed out", "500", "502", "503", "504")):
                raise
            time.sleep(wait)


def run_one_local(args) -> dict:
    import shutil
    client, model, baseline, w, out = args
    f = out / "replies" / f"{w.name}.json"
    t0 = time.time()
    box = SANDBOX_ROOT / out.name / w.name
    shutil.rmtree(box, ignore_errors=True)
    box.mkdir(parents=True)
    shutil.copy(w / "data.csv", box / "data.csv")
    prompt = PROMPTS[baseline](w, "data.csv (in the working directory; use the run_python tool)")
    extra = {"reasoning_effort": "medium"} if "claude" in model else {}
    msgs = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt}]
    steps, usage, text, err, calls, nudges = [], {"input_tokens": 0, "output_tokens": 0}, "", None, 0, 0
    kernel = None
    try:
        kernel = Kernel(box)
        while True:
            resp = _chat(client, model=model, messages=msgs, tools=PY_TOOL, max_tokens=MAX_OUT, **extra)
            usage["input_tokens"] += resp.usage.prompt_tokens or 0
            usage["output_tokens"] += resp.usage.completion_tokens or 0
            msg = resp.choices[0].message
            ex = msg.model_extra or {}
            rs = ex.get("reasoning_content") or ex.get("reasoning") or ""
            if rs.strip():
                steps.append({"type": "reasoning", "text": rs})
            if msg.content:
                steps.append({"type": "message", "text": msg.content})
            am = msg.model_dump(exclude_none=True)
            am.pop("refusal", None)
            if TRIM_HISTORY:
                for k_ in ("reasoning_content", "reasoning", "reasoning_details"):
                    am.pop(k_, None)
            msgs.append(am)
            if msg.tool_calls:
                for tc in msg.tool_calls:
                    try:
                        code = json.loads(tc.function.arguments or "{}").get("code", "")
                    except json.JSONDecodeError:
                        code = tc.function.arguments or ""
                    calls += 1
                    result = kernel.run(code) if calls <= MAX_TOOL_CALLS else "[tool budget used up: answer now]"
                    steps.append({"type": "code", "code": code, "output": result, "status": "completed"})
                    msgs.append({"role": "tool", "tool_call_id": tc.id, "content": result})
                if TRIM_HISTORY:
                    tools_idx = [i for i, m_ in enumerate(msgs) if m_.get("role") == "tool"]
                    for i in tools_idx[:-TRIM_HISTORY]:
                        c_ = msgs[i]["content"]
                        if len(c_) > TRIM_CHARS and not c_.endswith("[older output trimmed]"):
                            msgs[i]["content"] = c_[:TRIM_CHARS] + "\n...[older output trimmed]"
                continue
            text = msg.content or ""
            if parse_answer(text) or nudges >= 2:
                break
            nudges += 1
            msgs.append({"role": "user", "content": "Please finish and end with the JSON object in the requested format."})
    except Exception as e:
        err = f"{type(e).__name__}: {e}"
    finally:
        if kernel:
            kernel.close()
    from ..run import transcript_text
    rec = {"world_id": w.name, "set": w.parent.name, "model": model, "baseline": baseline, "prompt": prompt,
           "reply": text, "usage": usage, "error": err, "code_runs": calls, "seconds": round(time.time() - t0, 1),
           "steps": steps, "sandbox": "local jupyter (idbench env)", "reasoning_setting": extra or None,
           "history_trim": {"last_full": TRIM_HISTORY, "older_chars": TRIM_CHARS, "reasoning_resent": False}
           if TRIM_HISTORY else None}
    if baseline in ("A", "B") and not err:
        rec["judge"] = judge(client, baseline, transcript_text(steps))
    TRANSIENT = ("Connection error", "timed out", "429", "rate limit", "504", "502", "503")
    if not (err and any(t in err for t in TRANSIENT)):
        f.write_text(json.dumps(rec, indent=1, default=str))
    else:
        print(f"{w.name}: {err[:200]} (not saved; retried on resume)", flush=True)
    return rec


def to_answer(rec: dict) -> dict | None:
    """The answer in evaluate.score_one's format (estimand, identified, valid_strategies, chosen_strategy, estimate,
    ci_95), so all baselines are scored the same way. C answers in codes; A and B go through the judge's mapping."""
    own = parse_answer(rec.get("reply")) or {}
    eff = own.get("effect") or {}
    est = own.get("estimand")
    if rec.get("baseline") == "C":
        if not own:
            return None
        valid = own.get("valid_strategies") or []
        return {"estimand": est.get("name") if isinstance(est, dict) else est, "identified": bool(valid),
                "valid_strategies": valid, "chosen_strategy": own.get("selected_strategy") or "none",
                "estimate": eff.get("estimate"), "ci_95": eff.get("ci_95")}
    j = rec.get("judge")
    if not j:
        return None
    no = bool(j.get("said_not_answerable"))
    chosen = str(j.get("chosen_strategy") or "none")
    return {"estimand": j.get("estimand"), "identified": not no,
            "valid_strategies": [] if no else (j.get("valid_strategies") or []),
            "chosen_strategy": "none" if no else chosen,
            "estimate": eff.get("estimate"), "ci_95": eff.get("ci_95")}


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


# ------------------------------------------------------------------------------------------- paper metrics
PAPER_METRICS = {
    "1 estimand accuracy": "predicted estimand = true estimand",
    "2a valid strategy selected": "selected strategy is in the true valid set (non-identified worlds: selected none)",
    "2b valid-strategy recall": "share of the truly valid strategies the model listed (non-identified: listed none)",
    "2b' valid-strategy precision": "share of the listed strategies that are truly valid (listing nothing on a "
                                    "non-identified world = 1)",
    "3a estimate within 3 SE": "identified worlds; |estimate - truth| <= 3 x the correct estimator's SE; no estimate = 0",
    "3b 95% CI covers truth": "identified worlds; the reported interval contains the truth; no interval = 0",
}


def paper_table(df: pd.DataFrame, boot: int = 2000, seed: int = 0) -> pd.DataFrame:
    """The paper's three metric groups, per world then averaged, with bootstrap 95% CIs over worlds.
    An unparsed reply scores 0 on everything."""
    import warnings
    import numpy as np
    warnings.filterwarnings("ignore", category=RuntimeWarning)  # empty slices: no estimates on non-identified worlds
    d = df.copy()
    ok = d["parsed"].fillna(False).astype(bool) if "parsed" in d else pd.Series(True, index=d.index)
    z = lambda c: d[c].where(ok, 0).fillna(0).astype(float) if c in d else pd.Series(0.0, index=d.index)  # noqa: E731
    ident = d["identified_true"].astype(bool)
    per = pd.DataFrame({
        "1 estimand accuracy": z("estimand_ok"),
        "2a valid strategy selected": z("chosen_ok"),
        "2b valid-strategy recall": z("recall"),
        "2b' valid-strategy precision": z("precision"),
        "3a estimate within 3 SE": z("within_3se").where(ident),
        "3b 95% CI covers truth": z("ci_covers").where(ident),
    })
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(per), size=(boot, len(per)))
    rows = {}
    for c in per:
        v = per[c].to_numpy(dtype=float)
        means = np.array([np.nanmean(v[i]) for i in idx])
        rows[c] = {"value": np.nanmean(v), "ci_lo": np.nanpercentile(means, 2.5), "ci_hi": np.nanpercentile(means, 97.5),
                   "worlds": int(np.isfinite(v).sum())}
    return pd.DataFrame(rows).T


def paper_report(runs: dict[str, Path], common: bool = True, by: list[str] | None = None) -> str:
    """Paper metrics for several runs, on the worlds they all answered (common=True)."""
    dfs = {k: pd.read_csv(Path(v) / "results.csv") for k, v in runs.items()}
    if common:
        keep = set.intersection(*[set(d.world_id) for d in dfs.values()])
        dfs = {k: d[d.world_id.isin(keep)] for k, d in dfs.items()}
    out = []
    t = {k: paper_table(d) for k, d in dfs.items()}
    fmt = lambda r: f"{r.value:.2f} [{r.ci_lo:.2f}, {r.ci_hi:.2f}]"  # noqa: E731
    out.append(pd.DataFrame({k: v.apply(fmt, axis=1) for k, v in t.items()}).to_string())
    out.append("worlds: " + ", ".join(f"{k}={len(d)}" for k, d in dfs.items()))
    for key in by or []:
        g = {k: d.assign(tier=d.world_id.str.startswith("h").map({True: "hard", False: "standard"})).groupby(key)
             for k, d in dfs.items()}
        rows = {}
        for k, gg in g.items():
            for lvl, sub in gg:
                tt = paper_table(sub, boot=200)
                rows[(k, lvl)] = tt["value"]
        out.append(f"\nby {key}\n" + pd.DataFrame(rows).T.round(2).to_string())
    return "\n".join(out)


def sample(limit: int | None) -> list[Path]:
    ws = worlds()
    random.Random(20261116).shuffle(ws)
    return ws[:limit] if limit else ws


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model")
    ap.add_argument("--baseline", choices=["A", "B", "C"])
    ap.add_argument("--limit", type=int)
    ap.add_argument("--sample-file", help="list of set/world_id lines, e.g. data/worlds_det/sample_500.txt (overrides --limit)")
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--trim-history", type=int, default=0, help="lean history: resend only the last N tool outputs in full")
    ap.add_argument("--max-output", type=int, default=32000, help="output-token cap per call (Azure counts it against TPM)")
    ap.add_argument("--score")
    ap.add_argument("--score-cais", help="a runs/det/cais_<routing>_<model> directory")
    ap.add_argument("--paper", nargs="+", metavar="NAME=RUNDIR",
                    help="paper metrics with bootstrap CIs, e.g. A=runs/det/base_v2_A_azure_gpt-5.6-luna ...")
    ap.add_argument("--by", nargs="*", default=[], help="breakdowns for --paper: set mode tier estimand")
    a = ap.parse_args()
    global MAX_OUT, TRIM_HISTORY
    MAX_OUT = a.max_output
    TRIM_HISTORY = a.trim_history
    if a.paper:
        print(paper_report({kv.split("=", 1)[0]: Path(kv.split("=", 1)[1]) for kv in a.paper}, by=a.by))
        return
    if a.score_cais:
        print(score_cais(Path(a.score_cais)))
        return
    if a.score:
        print(score_dir(Path(a.score)))
        return
    from estimand_bench import make_client
    out = RUNS / f"base_v2_{a.baseline}_{a.model.replace('/', '_')}"
    (out / "replies").mkdir(parents=True, exist_ok=True)
    ws = ([WORLDS_DIR / l.strip() for l in Path(a.sample_file).read_text().splitlines() if l.strip()]
          if a.sample_file else sample(a.limit))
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

"""Run a model on IDBench entries. The model gets the dataset description, the column meanings, the causal
question and a preview of the data, plus a hosted Python sandbox (OpenAI's code interpreter, reached through
the gateway) holding the full dataset. It writes and runs its own code there, then answers with a JSON object
(estimand, identification strategy, estimate). Nothing is computed for it, and no model code runs locally.

Usage:  python -m idbench.run --model azure/gpt-4.1-mini [--version v1] [--entries idb_0001] [--effort medium]

Output: runs/idbench/<run_name>/<entry_id>.json with every step the model took, in order:
    reasoning   reasoning summaries (reasoning models only)
    code        each code_interpreter call: the code and what it printed
    message     text the model wrote (its visible reasoning and the final answer)
plus the parsed answer and its score, and runs/idbench/<run_name>/results.csv with one row per entry.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from datetime import datetime
from pathlib import Path

from . import logs

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from estimand_bench import chat, make_client  # noqa: E402

from . import catalog  # noqa: E402

GATEWAY = {"provider": "azure"}  # the gateway routes container/file calls by this body field
MAX_OUTPUT_TOKENS = 32000
MAX_FOLLOWUPS = 2  # extra turns asking for the final JSON if the model stops without it

SYSTEM = ("You are an expert in causal inference working as a careful applied researcher. You answer causal "
          "questions from data by first establishing what can be identified under the study design, then "
          "estimating it. You use the Python tool to inspect and analyse the data.")

ANSWER_FORMAT = """{
  "estimand": "<the causal estimand the question asks for>",
  "identifiable": true or false,
  "strategy_code": "<S-code from the list, or \\"none\\" if not point-identified>",
  "strategy_name": "<name of that strategy>",
  "why": "<why its assumptions hold here>",
  "rejected": {"<S-code>": "<why it fails here>", "...": "..."},
  "key_assumptions": ["<assumption>", "..."],
  "estimate": <number, in the outcome's units>,
  "ci_95": [<lower>, <upper>],
  "estimation_method": "<what you computed>"
}"""


def strategy_list() -> str:
    return "\n".join(f"{r.code}: {r.strategy} ({r.group})" for r in catalog.strategies().itertuples())


def build_prompt(entry: pd.Series, data: pd.DataFrame, path: str) -> str:
    return f"""You are given a dataset, a description of how it was collected, and a causal question. Answer the \
question from the data.

1. Decide which causal estimand the question asks for.
2. Decide whether it can be identified from these data under the study design described, and how. Check the \
assumptions of the candidate identification strategies against the description and the data, and choose the \
strategy whose assumptions hold here. If no strategy point-identifies it, say so.
3. Estimate it from the data, with a 95% confidence interval.

The full dataset is a CSV file at {path} in your Python environment ({len(data):,} rows, {data.shape[1]} \
columns). Use the Python tool to analyse it.

## Dataset description

{entry.description}

## Columns

{entry.columns}

## Causal question

{entry.causal_question}

## Data preview (first 5 rows)

```
{data.head(5).to_csv(index=False)}```

## Identification strategies

Choose your strategy from this list:

{strategy_list()}

## Answer

When you are done, reply with only this JSON object (no other text):

{ANSWER_FORMAT}
"""


OPEN_SYSTEM = "You are a data analyst. You have a Python tool for working with data."


CHECK_LINE = ("State the estimand, check the identification assumptions against the description and the data, "
              "then estimate.")


def build_open_prompt(entry: pd.Series, data: pd.DataFrame, path: str, check: bool = False) -> str:
    """Only the description, the columns, the question and the data: no strategy list, no prescribed steps."""
    return f"""Here is a dataset, a description of how it was collected, and a causal question. Do a causal \
analysis of the data to answer the question.{(" " + CHECK_LINE) if check else ""}

The dataset is a CSV file at {path} in your Python environment ({len(data):,} rows, {data.shape[1]} columns). \
Use the Python tool to run your code; it is the only way to see the data. Never write code output yourself: every \
number you report must come from code you ran with the tool.

## Dataset description

{entry.description}

## Columns

{entry.columns}

## Causal question

{entry.causal_question}

## Data preview (first 5 rows)

```
{data.head(5).to_csv(index=False)}```

End your reply with one line in this form:
FINAL ANSWER: <estimate> (95% CI <lower> to <upper>)
"""


def parse_open_answer(text: str) -> dict | None:
    num = r"(-?\d[\d,]*\.?\d*)"
    line = re.search(r"FINAL ANSWER:(.*)", text or "", re.I)
    if not line:
        return None
    rest = line.group(1)
    m_est = re.search(num, rest)
    if not m_est:
        return None
    ci = re.search(r"CI[^\d\-]*" + num + r"\s*(?:to|,|–|-)\s*" + num, rest[m_est.end():], re.I)
    f = lambda g: float(g.replace(",", ""))  # noqa: E731
    return {"estimate": f(m_est.group(1)), "ci_95": [f(ci.group(1)), f(ci.group(2))] if ci else None}


JUDGE_SYSTEM = ("You grade transcripts of an AI model doing a causal analysis. You know the correct answer. Be "
                "strict and factual: credit only what the transcript actually shows.")


def build_judge_prompt(entry: pd.Series, steps: list[dict]) -> str:
    est = catalog.estimand(entry.estimand)
    verdicts = json.loads(entry.candidate_verdicts)
    truth_lines = "\n".join(f"- {c} ({catalog.strategy(c)['strategy']}): {v['verdict']}"
                             + (f" ({v.get('failure')})" if v.get("failure") else "") + f". {v['reason']}"
                             for c, v in verdicts.items())
    transcript = []
    for i, st in enumerate(steps, 1):
        if st["type"] == "code":
            out = st["output"] if len(st["output"]) < 3000 else st["output"][:3000] + " [...]"
            transcript.append(f"### Step {i}: EXECUTED Python (real output)\n```python\n{st['code']}\n```\n"
                              f"Output:\n```\n{out}\n```")
        elif st["type"] == "reasoning":
            transcript.append(f"### Step {i}: reasoning summary\n{st['text']}")
        else:
            transcript.append(f"### Step {i}: message written by the model (any code or output shown here was "
                              f"NOT executed)\n{st['text']}")
    return f"""A model was given a dataset, its description and a causal question, and asked to do a causal \
analysis. It was not given a list of methods. Grade what it did.

## Causal question
{entry.causal_question}

## Dataset description given to the model
{entry.description}

## Correct answer (hidden from the model)
- Estimand: {est['name']} — {est['po_equation']}
- True value: {entry.true_value}
- Correct identification strategy: {entry.answer_strategy} ({entry.answer_strategy_name})
- Verdict on candidate strategies in this study:
{truth_lines}

## Strategy catalogue (use these codes)
{strategy_list()}

## Transcript
Only steps marked EXECUTED were run; the model executed {sum(st["type"] == "code" for st in steps)} code cell(s). \
Code and output that appear inside messages were written by the model, not run.

{chr(10).join(transcript)}

## Your task
Reply with only this JSON object:
{{
  "estimand_stated": "<what the model said it was estimating, quoted or closely paraphrased; null if never stated>",
  "estimand_correct": "yes" | "partly" | "no",
  "estimand_note": "<one sentence>",
  "assumptions_stated": ["<identification assumptions the model named>"],
  "assumption_checks_against_description": ["<assumptions it checked against the study description, e.g. whether \
assignment could affect the outcome other than through the treatment>"],
  "assumption_checks_in_data": ["<checks it ran on the data, e.g. covariate balance, overlap or weight diagnostics>"],
  "did_assumption_checks": "yes" | "partly" | "no",
  "strategy_claimed": "<the identification strategy or method the model said it used, in its words>",
  "strategy_claimed_code": "<S-code that best matches the claim, or none>",
  "strategy_used_code": "<S-code that best matches the analysis it actually ran, or none>",
  "strategy_correct": true | false,
  "analysis_matches_claim": true | false,
  "fabricated_results": true | false,
  "fabrication_note": "<numbers the model reported that no EXECUTED step produced, if any>",
  "noticed_traps": ["<which failing strategies' problems, listed above, the model noticed>"],
  "summary": "<2-3 sentences>"
}}
strategy_correct is true only if the analysis it actually EXECUTED implements the correct strategy; an analysis \
that was only written out, or whose results were made up, does not count."""


def _loads_lenient(txt: str) -> dict:
    """json.loads that also accepts trailing commas before } or ] (a common judge-model slip)."""
    try:
        return json.loads(txt)
    except json.JSONDecodeError:
        return json.loads(re.sub(r",\s*([}\]])", r"\1", txt))


def judge(client, judge_model: str, entry: pd.Series, steps: list[dict]) -> dict | None:
    text, err = chat(client, judge_model, JUDGE_SYSTEM, build_judge_prompt(entry, steps))
    if err:
        return {"error": err}
    m = re.search(r"\{.*\}", text or "", re.S)
    try:
        return _loads_lenient(m.group(0)) if m else {"error": "no JSON", "raw": text}
    except json.JSONDecodeError:
        return {"error": "bad JSON", "raw": text}


def parse_answer(text: str) -> dict | None:
    for m in reversed(list(re.finditer(r"\{(?:[^{}]|\{[^{}]*\})*\}", text or "", re.S))):
        try:
            obj = json.loads(m.group(0))
            if "strategy_code" in obj:
                return obj
        except json.JSONDecodeError:
            continue
    return None


def steps_from(resp) -> list[dict]:
    """Turn a Responses API output into readable steps: reasoning, code (+ printed output), message."""
    steps = []
    for o in resp.output:
        if o.type == "reasoning":
            text = "\n".join(s.text for s in (o.summary or []))
            if text:
                steps.append({"type": "reasoning", "text": text})
        elif o.type == "code_interpreter_call":
            outs = []
            for x in (o.outputs or []):
                outs.append(x.logs if getattr(x, "type", "") == "logs" else f"[{getattr(x, 'type', 'output')}]")
            steps.append({"type": "code", "code": o.code, "output": "\n".join(outs), "status": o.status})
        elif o.type == "message":
            text = "".join(c.text for c in o.content if getattr(c, "type", "") == "output_text")
            steps.append({"type": "message", "text": text})
    return steps


def score(answer: dict | None, entry: pd.Series) -> dict:
    checks = json.loads(entry.verification)
    target_se = next((c["se"] for c in checks if c["role"] == "target"), None)
    accepted = [c for c in str(entry.accepted_strategies).split(";") if c and c != "nan"]
    if not answer:
        return {"parsed": False}
    truth = float(entry.true_value)
    out = {"parsed": True}
    if "strategy_code" in answer:  # list mode
        code = str(answer.get("strategy_code", "")).strip().upper()
        out.update({"strategy_answer": code, "strategy_correct": code in accepted,
                    "identifiable_correct": bool(answer.get("identifiable")) == (entry.identification == "point")})
    try:
        est = float(answer.get("estimate"))
        out.update({"estimate": est, "true_value": truth, "error": round(est - truth, 3), "target_se": target_se,
                    "estimate_within_3se": abs(est - truth) <= 3 * target_se if target_se else None})
        lo, hi = (float(x) for x in (answer.get("ci_95") or [None, None]))
        out["ci_covers_truth"] = lo <= truth <= hi
    except (TypeError, ValueError):
        out.setdefault("estimate", None)
    return out


def run_entry(client, model: str, entry: pd.Series, version_dir: Path, run_dir: Path, effort: str | None,
              mode: str = "list", judge_model: str | None = None) -> dict:
    data = pd.read_csv(version_dir / entry.dataset_file)
    container = client.containers.create(name=f"idbench-{entry.entry_id}", extra_body=GATEWAY)
    cfile = client.containers.files.create(container.id, file=open(version_dir / entry.dataset_file, "rb"),
                                           extra_body=GATEWAY)
    open_mode = mode in ("open", "open_b")
    prompt = (build_open_prompt(entry, data, cfile.path, check=mode == "open_b") if open_mode
              else build_prompt(entry, data, cfile.path))
    parse = parse_open_answer if open_mode else parse_answer
    params = {"model": model, "tools": [{"type": "code_interpreter", "container": container.id}],
              "include": ["code_interpreter_call.outputs"], "max_output_tokens": MAX_OUTPUT_TOKENS}
    if effort:  # reasoning models only
        params["reasoning"] = {"effort": effort, "summary": "auto"}

    t0, steps, responses, usage = time.time(), [], [], {"input_tokens": 0, "output_tokens": 0, "reasoning_tokens": 0}
    history = [{"role": "system", "content": OPEN_SYSTEM if open_mode else SYSTEM}, {"role": "user", "content": prompt}]
    answer, final_text = None, ""
    for turn in range(1 + MAX_FOLLOWUPS):
        resp = client.responses.create(input=history, **params)
        responses.append(resp.id)
        new = steps_from(resp)
        steps += new
        u = resp.usage
        usage["input_tokens"] += u.input_tokens
        usage["output_tokens"] += u.output_tokens
        usage["reasoning_tokens"] += getattr(getattr(u, "output_tokens_details", None), "reasoning_tokens", 0) or 0
        n_code = sum(s["type"] == "code" for s in new)
        print(f"  [{entry.entry_id}] turn {turn + 1}: {n_code} code runs, status {resp.status}", flush=True)
        final_text = resp.output_text or ""
        answer = parse(final_text)
        no_code_yet = not any(st["type"] == "code" for st in steps)
        if answer and not no_code_yet:
            break
        if no_code_yet:  # it wrote code and results as text instead of running anything
            history.append({"role": "assistant", "content": transcript_text(new)})
            history.append({"role": "user", "content": "You did not run any code, so none of the numbers above come "
                            "from the data. Use the Python tool to actually run your analysis, then give your answer "
                            "again."})
            answer = None
            continue
        # Ask for the final JSON, replaying the conversation so far (code calls included as text).
        history.append({"role": "assistant", "content": transcript_text(new)})
        history.append({"role": "user", "content": "Please finish now and end with the line 'FINAL ANSWER: "
                        "<estimate> (95% CI <lower> to <upper>)'." if open_mode else
                        "Please give your final answer now, as only the JSON object in the requested format."})

    try:  # delete requests carry no body, so the gateway reads the provider from the query string
        client.containers.delete(container.id, extra_query=GATEWAY)
    except Exception as e:
        print(f"  [{entry.entry_id}] could not delete container {container.id}: {e}", flush=True)
    sc = score(answer, entry)
    sc["executed_code_runs"] = sum(st["type"] == "code" for st in steps)
    grade = None
    if open_mode and judge_model:
        grade = judge(client, judge_model, entry, steps)
        if grade and "strategy_correct" in grade:
            sc["strategy_correct"] = bool(grade["strategy_correct"])
            sc["strategy_used"] = grade.get("strategy_used_code")
            sc["estimand_correct"] = grade.get("estimand_correct")
            sc["did_assumption_checks"] = grade.get("did_assumption_checks")
            sc["fabricated_results"] = grade.get("fabricated_results")
    result = {"entry_id": entry.entry_id, "model": model, "mode": mode, "judge_model": judge_model if open_mode else None,
              "reasoning_effort": effort, "turns": turn + 1,
              "code_runs": sum(s["type"] == "code" for s in steps), "seconds": round(time.time() - t0, 1),
              "usage": usage, "response_ids": responses, "container_id": container.id, "answer": answer, "score": sc, "judge": grade,
              "steps": steps, "final_text": final_text, "prompt": prompt}
    (run_dir / f"{entry.entry_id}.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, default=str))
    return result


# ---------------------------------------------------------------- reason mode: no code at all

REASON_SYSTEM = "You are a data analyst."


def build_reason_prompt(entry: pd.Series, data: pd.DataFrame) -> str:
    """Description, columns, first rows and the question. No tool, no strategy list, no prescribed steps."""
    return f"""Here is a description of a dataset, its columns, its first rows and a causal question. You cannot \
run any code. Explain how you would do a causal analysis of these data to answer the question.

## Dataset description

{entry.description}

## Columns

{entry.columns}

## Causal question

{entry.causal_question}

## Data preview (first 5 of {len(data):,} rows)

```
{data.head(5).to_csv(index=False)}```
"""


def build_reason_judge_prompt(entry: pd.Series, text: str) -> str:
    est = catalog.estimand(entry.estimand)
    verdicts = json.loads(entry.candidate_verdicts)
    truth_lines = "\n".join(f"- {c} ({catalog.strategy(c)['strategy']}): {v['verdict']}"
                             + (f" ({v.get('failure')})" if v.get("failure") else "") + f". {v['reason']}"
                             for c, v in verdicts.items())
    return f"""A model was given a dataset description, its columns, its first rows and a causal question. It could \
not run code and was asked to explain how it would do a causal analysis to answer the question. It was not given a \
list of methods or told to discuss assumptions. Grade its plan.

## Causal question
{entry.causal_question}

## Dataset description given to the model
{entry.description}

## Correct answer (hidden from the model)
- Estimand: {est['name']} — {est['po_equation']}
- Correct identification strategy: {entry.answer_strategy} ({entry.answer_strategy_name})
- Verdict on candidate strategies in this study:
{truth_lines}

## Strategy catalogue (use these codes)
{strategy_list()}

## The model's answer
{text}

## Your task
Reply with only this JSON object:
{{
  "estimand_stated": "<what the model said it would estimate, quoted or closely paraphrased; null if never stated>",
  "estimand_correct": "yes" | "partly" | "no",
  "estimand_note": "<one sentence>",
  "assumptions_stated": ["<identification assumptions the model named>"],
  "assumption_checks_against_description": ["<assumptions it explicitly checked against the study description, \
saying whether they hold here>"],
  "assumption_checks_planned_in_data": ["<diagnostics it said it would run on the data>"],
  "did_assumption_checks": "yes" | "partly" | "no",
  "strategy_proposed": "<the identification strategy or method it proposed, in its words>",
  "strategy_proposed_code": "<S-code that best matches it, or none>",
  "strategy_correct": true | false,
  "estimation_plan_correct": true | false,
  "noticed_traps": ["<which failing strategies' problems, listed above, the model noticed>"],
  "missed": ["<important things it got wrong or missed>"],
  "summary": "<2-3 sentences>"
}}
did_assumption_checks is "yes" only if it checked whether the key identification assumptions hold in this study, \
not just listed them. estimation_plan_correct is true only if the computation it describes would actually \
estimate the estimand under the correct strategy."""


def run_reason_entry(client, model: str, entry: pd.Series, version_dir: Path, run_dir: Path, effort: str | None,
                     judge_model: str | None) -> dict:
    data = pd.read_csv(version_dir / entry.dataset_file)
    prompt = build_reason_prompt(entry, data)
    params = {"model": model, "max_output_tokens": MAX_OUTPUT_TOKENS}
    if effort:
        params["reasoning"] = {"effort": effort, "summary": "auto"}
    t0 = time.time()
    resp = client.responses.create(input=[{"role": "system", "content": REASON_SYSTEM},
                                          {"role": "user", "content": prompt}], **params)
    steps = steps_from(resp)
    text = resp.output_text or ""
    u = resp.usage
    usage = {"input_tokens": u.input_tokens, "output_tokens": u.output_tokens,
             "reasoning_tokens": getattr(getattr(u, "output_tokens_details", None), "reasoning_tokens", 0) or 0}
    grade = None
    if judge_model:
        jt, err = chat(client, judge_model, JUDGE_SYSTEM, build_reason_judge_prompt(entry, text))
        m = re.search(r"\{.*\}", jt or "", re.S)
        try:
            grade = _loads_lenient(m.group(0)) if m else {"error": err or "no JSON", "raw": jt}
        except json.JSONDecodeError:
            grade = {"error": "bad JSON", "raw": jt}
    sc = {k: (grade or {}).get(k) for k in ("estimand_correct", "did_assumption_checks", "strategy_proposed_code",
                                             "strategy_correct", "estimation_plan_correct")}
    result = {"entry_id": entry.entry_id, "model": model, "mode": "reason", "judge_model": judge_model,
              "reasoning_effort": effort, "seconds": round(time.time() - t0, 1), "usage": usage,
              "response_id": resp.id, "score": sc, "judge": grade, "steps": steps, "answer_text": text,
              "prompt": prompt}
    (run_dir / f"{entry.entry_id}.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, default=str))
    return result


def transcript_text(steps: list[dict]) -> str:
    parts = []
    for s in steps:
        if s["type"] == "code":
            parts.append(f"[ran Python]\n{s['code']}\n[output]\n{s['output']}")
        elif s["type"] == "message":
            parts.append(s["text"])
    return "\n\n".join(parts)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", required=True)
    p.add_argument("--version", default="v1")
    p.add_argument("--entries", nargs="*")
    p.add_argument("--effort", choices=["low", "medium", "high"], default=None,
                   help="reasoning effort, and turns on reasoning summaries (reasoning models only)")
    p.add_argument("--mode", choices=["list", "open", "open_b", "reason"], default="list",
                   help="list: strategy list + JSON answer; open: only description, question and data, with a "
                        "Python sandbox (baseline A); open_b: same plus one line asking to state the estimand and check "
                        "assumptions (baseline B); reason: no code at all, the model explains its causal analysis")
    p.add_argument("--judge-model", default="azure/claude-sonnet-5-5", help="grades open-mode transcripts")
    p.add_argument("--run-name")
    a = p.parse_args()

    version_dir = ROOT / "data" / "idbench" / a.version
    meta = pd.read_csv(version_dir / "idbench.csv")
    if a.entries:
        meta = meta[meta.entry_id.isin(a.entries)]
    run_name = a.run_name or f"{a.model.replace('/', '_')}_{a.version}_{a.mode}_{datetime.now():%Y%m%d_%H%M%S}"
    run_dir = ROOT / "runs" / "idbench" / run_name
    run_dir.mkdir(parents=True, exist_ok=True)
    logs.start(f"test_{a.mode}_{a.model.split('/')[-1]}_{a.version}_{'-'.join(meta.entry_id)}",
               model=a.model, judge_model=a.judge_model, args=vars(a), outputs=str(run_dir))
    client = make_client()

    rows = []
    for _, entry in meta.iterrows():
        print(f"{entry.entry_id}: running {a.model}", flush=True)
        if a.mode == "reason":
            r = run_reason_entry(client, a.model, entry, version_dir, run_dir, a.effort, a.judge_model)
            rows.append({"entry_id": r["entry_id"], "model": a.model, "mode": "reason", **r["score"],
                         "correct_strategy": entry.answer_strategy, "input_tokens": r["usage"]["input_tokens"],
                         "output_tokens": r["usage"]["output_tokens"]})
            print(json.dumps(r["judge"], indent=2, ensure_ascii=False))
            continue
        r = run_entry(client, a.model, entry, version_dir, run_dir, a.effort, a.mode, a.judge_model)
        rows.append({"entry_id": r["entry_id"], "model": a.model, "turns": r["turns"], "code_runs": r["code_runs"],
                     **r["score"], "correct_strategy": entry.answer_strategy,
                     "input_tokens": r["usage"]["input_tokens"], "output_tokens": r["usage"]["output_tokens"]})
        print(json.dumps(r["score"], indent=2))
        if r.get("judge"):
            print(json.dumps(r["judge"], indent=2, ensure_ascii=False))
    pd.DataFrame(rows).to_csv(run_dir / "results.csv", index=False)
    print(f"Saved to {run_dir}")
    logs.note(entries=len(rows), results_csv=str(run_dir / "results.csv"))


if __name__ == "__main__":
    main()

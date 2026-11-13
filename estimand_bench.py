"""IDBench estimand task: can an LLM name the causal estimand a question targets?

Each item is a causal question in plain language. The ground-truth label is one of the
40 estimands in estimand_items.ESTIMANDS. The model sees the question and the list of
estimand options and must answer with one option key.

Usage:
    python estimand_bench.py build
    python estimand_bench.py run --model azure/gpt-5-mini [--limit 20] [--mode names|defs|open]
    python estimand_bench.py score runs/estimand/<run_name>

Credentials: BIFROST_KEY in the environment, or API_KEY in .env. The key is sent as the
gateway's virtual-key header (x-bf-vk). Override the endpoint with IDBENCH_BASE_URL.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

import pandas as pd

from estimand_items import ESTIMANDS, QUESTIONS

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
RUNS_DIR = ROOT / "runs" / "estimand"
ESTIMANDS_CSV = DATA_DIR / "estimands.csv"
QUESTIONS_JSONL = DATA_DIR / "estimand_questions.jsonl"

DEFAULT_BASE_URL = "https://bifrost.is.localnet/openai"
DEFAULT_MODEL = "azure/claude-sonnet-5-5"
DEFAULT_JUDGE = "azure/claude-sonnet-5-5"

KEYS = [e[1] for e in ESTIMANDS]
KEY_TO_NAME = {e[1]: e[3] for e in ESTIMANDS}
KEY_TO_GROUP = {e[1]: e[2] for e in ESTIMANDS}


# ---------------------------------------------------------------- dataset

def build_dataset() -> pd.DataFrame:
    """Write data/estimands.csv and data/estimand_questions.jsonl from estimand_items."""
    unknown = sorted({q[0] for q in QUESTIONS} - set(KEYS))
    if unknown:
        raise ValueError(f"Questions use unknown estimand keys: {unknown}")
    missing = [k for k in KEYS if k not in {q[0] for q in QUESTIONS}]
    if missing:
        raise ValueError(f"Estimands with no questions: {missing}")

    DATA_DIR.mkdir(exist_ok=True)
    pd.DataFrame(ESTIMANDS, columns=["row", "key", "group", "name", "definition"]).to_csv(
        ESTIMANDS_CSV, index=False
    )
    rows = [
        {
            "id": f"q{i:03d}",
            "label": key,
            "label_name": KEY_TO_NAME[key],
            "group": KEY_TO_GROUP[key],
            "domain": domain,
            "question": question,
        }
        for i, (key, domain, question) in enumerate(QUESTIONS, start=1)
    ]
    with open(QUESTIONS_JSONL, "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return pd.DataFrame(rows)


def load_questions() -> pd.DataFrame:
    if not QUESTIONS_JSONL.exists():
        build_dataset()
    return pd.read_json(QUESTIONS_JSONL, lines=True)


# ---------------------------------------------------------------- prompt

SYSTEM = (
    "You are an expert in causal inference. Given a causal question, identify the causal "
    "estimand it asks about. Choose exactly one option from the list."
)


def options_block(with_definitions: bool) -> str:
    lines = []
    for _, key, _, name, definition in ESTIMANDS:
        line = f"- {key}: {name}"
        if with_definitions:
            line += f"  [{definition}]"
        lines.append(line)
    return "\n".join(lines)


MODES = ("names", "defs", "open")

OPEN_SYSTEM = (
    "You are an expert in causal inference. Given a causal question, identify the causal "
    "estimand it asks about."
)


def build_prompt(question: str, mode: str = "names") -> str:
    """names/defs: pick a key from the option list (defs adds formulas). open: no list."""
    if mode == "open":
        return (
            f"Question:\n{question}\n\n"
            "Name the causal estimand this question targets, using its standard name from the "
            "causal inference literature, as specific as possible. Also give its formal definition "
            "in potential-outcomes notation.\n\n"
            "Reply with ONLY a JSON object, no code fence:\n"
            '{"estimand": "<name>", "definition": "<formula>", "reason": "<one sentence>"}'
        )
    return (
        f"Question:\n{question}\n\n"
        f"Estimand options (key: name):\n{options_block(mode == 'defs')}\n\n"
        "Reply with ONLY a JSON object, no code fence:\n"
        '{"estimand": "<one option key>", "reason": "<one sentence>"}'
    )


JUDGE_SYSTEM = (
    "You map a free-text answer naming a causal estimand onto a fixed catalog of estimands. "
    "You do not see the original question; judge only what the answer says."
)


def build_judge_prompt(answer: str) -> str:
    return (
        f"Answer to map:\n{answer}\n\n"
        f"Catalog (key: name [definition]):\n{options_block(True)}\n"
        "- OTHER: none of the above matches\n\n"
        "Pick the catalog entry that names the same estimand as the answer. Use the answer's "
        "name and formal definition; synonyms count (e.g. 'complier average causal effect' = LATE, "
        "'effect of treatment on the treated' = ATT). If the answer is too generic or matches no "
        "entry, use OTHER.\n\n"
        "Reply with ONLY a JSON object, no code fence:\n"
        '{"key": "<catalog key or OTHER>", "reason": "<one sentence>"}'
    )


# ---------------------------------------------------------------- LLM client

def _read_key() -> str:
    key = os.environ.get("BIFROST_KEY")
    env_file = ROOT / ".env"
    if not key and env_file.exists():
        for line in env_file.read_text().splitlines():
            if line.startswith("API_KEY="):
                key = line.split("=", 1)[1].strip().strip("'\"")
                # The value may carry a label and budget around the key, e.g. "name sk-bf-... 5000$".
                m = re.search(r"sk-[A-Za-z0-9-]+", key)
                if m:
                    key = m.group(0)
    if not key:
        raise RuntimeError("No API key: set BIFROST_KEY or put API_KEY=... in .env")
    return key


def make_client(timeout: float = 120):
    import httpx
    from openai import OpenAI

    key = _read_key()
    return OpenAI(
        base_url=os.environ.get("IDBENCH_BASE_URL", DEFAULT_BASE_URL),
        api_key=key,
        default_headers={"x-bf-vk": key},
        http_client=httpx.Client(verify=False, timeout=timeout),
    )


def parse_answer(text: str, field: str = "estimand") -> str | None:
    """Return an estimand key from the model's reply, or None if it can't be matched."""
    if not text:
        return None
    m = re.search(r"\{.*\}", text, re.S)
    raw = None
    if m:
        try:
            raw = str(json.loads(m.group(0)).get(field, ""))
        except json.JSONDecodeError:
            pass
    if raw is not None and raw.strip().upper() == "OTHER":
        return "OTHER"
    if raw is None:
        raw = text
    cand = raw.strip().upper().replace(" ", "_").replace("-", "_")
    if cand in KEYS:
        return cand
    # Fall back to matching a full estimand name, then a bare key inside the text.
    low = raw.lower()
    for key, name in KEY_TO_NAME.items():
        if name.lower() in low:
            return key
    for key in sorted(KEYS, key=len, reverse=True):
        if re.search(rf"\b{re.escape(key)}\b", raw.upper()):
            return key
    return None


MAX_TOKENS = 8000


def _is_openai_reasoning(model: str) -> bool:
    return re.search(r"(^|/)(gpt-5|o\d)", model) is not None


def _call_responses(client, model, system, prompt, effort, temperature=None):
    """OpenAI reasoning models: the Responses API is the only way to get a reasoning summary
    (chat completions returns just a token count). The raw chain of thought is never exposed."""
    resp = client.responses.create(
        model=model,
        input=[{"role": "system", "content": system}, {"role": "user", "content": prompt}],
        reasoning={"effort": effort or "medium", "summary": "concise"},
        max_output_tokens=MAX_TOKENS,
    )
    summary = "\n\n".join(s.text for o in resp.output if o.type == "reasoning" for s in (o.summary or []))
    u = resp.usage
    details = getattr(u, "output_tokens_details", None)
    return {
        "text": resp.output_text or "",
        "reasoning": summary or None,
        "reasoning_kind": "summary" if summary else None,
        "finish_reason": "length" if resp.status == "incomplete" else "stop",
        "usage": {
            "input_tokens": u.input_tokens,
            "output_tokens": u.output_tokens,
            "reasoning_tokens": getattr(details, "reasoning_tokens", None),
        },
    }


def _call_chat(client, model, system, prompt, effort, temperature=None):
    """Other models via chat completions. Thinking models (Kimi, DeepSeek with reasoning_effort) return
    their trace in message.reasoning_content. Mistral returns content as a list of chunks whose
    thinking text the gateway strips, so only the final text is recoverable."""
    # Thinking mode rejects greedy sampling on some providers (Mistral: "top_p must be 1"), so
    # temperature is only pinned to 0 when thinking is not requested.
    params = {"max_tokens": MAX_TOKENS, "reasoning_effort": effort} if effort else \
             {"temperature": 0, "max_tokens": MAX_TOKENS}
    if temperature is not None and not effort:  # caller overrides the greedy default (e.g. for generation)
        params["temperature"] = temperature
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "system", "content": system}, {"role": "user", "content": prompt}],
        **params,
    )
    choice = resp.choices[0]
    msg = choice.message
    extra = msg.model_extra or {}
    reasoning = extra.get("reasoning_content") or extra.get("reasoning")
    content = msg.content
    if isinstance(content, list):  # Mistral thinking format: [{"type": "thinking", ...}, {"type": "text", ...}]
        texts, thoughts = [], []
        for chunk in content:
            if chunk.get("type") == "text":
                texts.append(chunk.get("text", ""))
            elif chunk.get("type") == "thinking":
                inner = chunk.get("thinking")
                if isinstance(inner, list):
                    inner = "".join(t.get("text", "") for t in inner if isinstance(t, dict))
                if inner:
                    thoughts.append(inner)
        content = "".join(texts)
        reasoning = reasoning or ("\n".join(thoughts) or None)
    u = resp.usage
    details = getattr(u, "completion_tokens_details", None) if u else None
    return {
        "text": content or "",
        "reasoning": reasoning or None,
        "reasoning_kind": "trace" if reasoning else None,
        "finish_reason": choice.finish_reason,
        "usage": {
            "input_tokens": u.prompt_tokens if u else None,
            "output_tokens": u.completion_tokens if u else None,
            "reasoning_tokens": getattr(details, "reasoning_tokens", None),
        },
    }


def chat_full(client, model: str, system: str, prompt: str, effort: str | None = None,
              retries: int = 3, temperature: float | None = None) -> dict:
    """One call with retries. Returns text, reasoning (trace or summary, if the model exposes one),
    finish_reason, token usage and error."""
    err = None
    call = _call_responses if _is_openai_reasoning(model) else _call_chat
    for attempt in range(retries):
        try:
            return {**call(client, model, system, prompt, effort, temperature), "error": None}
        except Exception as e:  # network or gateway errors: back off and retry
            err = f"{type(e).__name__}: {e}"
            time.sleep(2 ** attempt)
    return {"text": None, "reasoning": None, "reasoning_kind": None, "finish_reason": None,
            "usage": None, "error": err}


def chat(client, model: str, system: str, prompt: str, retries: int = 3) -> tuple[str | None, str | None]:
    """Text-only wrapper around chat_full. Returns (text, error)."""
    out = chat_full(client, model, system, prompt, retries=retries)
    return out["text"], out["error"]


def ask(client, model: str, question: str, mode: str = "names", judge_model: str | None = None,
        effort: str | None = None) -> dict:
    """Ask one question. In open mode, a judge model maps the free answer to a catalog key.
    The record keeps the model's reasoning trace/summary, finish_reason and token usage."""
    system = OPEN_SYSTEM if mode == "open" else SYSTEM
    out = chat_full(client, model, system, build_prompt(question, mode), effort)
    text = out["text"]
    rec = {
        "raw": text,
        "reasoning": out["reasoning"],
        "reasoning_kind": out["reasoning_kind"],
        "finish_reason": out["finish_reason"],
        "usage": out["usage"],
    }
    if mode != "open":
        return {**rec, "pred": parse_answer(text) if text else None, "error": out["error"]}

    if out["error"]:
        return {**rec, "free_answer": None, "pred": None, "judge_raw": None, "error": out["error"]}
    m = re.search(r"\{.*\}", text, re.S)
    try:
        free = json.loads(m.group(0)).get("estimand") if m else None
    except json.JSONDecodeError:
        free = None
    judge_text, jerr = chat(client, judge_model or DEFAULT_JUDGE, JUDGE_SYSTEM, build_judge_prompt(text))
    pred = parse_answer(judge_text, field="key") if judge_text else None
    return {**rec, "free_answer": free, "pred": pred, "judge_raw": judge_text, "error": jerr}


# ---------------------------------------------------------------- run + score

def run(
    model: str = DEFAULT_MODEL,
    limit: int | None = None,
    mode: str = "names",
    run_name: str | None = None,
    workers: int = 8,
    judge_model: str = None,
    effort: str | None = None,
) -> Path:
    """Query the model on every question and save predictions. Re-running the same run_name resumes.

    mode: "names" (option list), "defs" (option list with formulas) or "open" (no list; a judge
    model maps the free answer to a catalog key).
    """
    if mode not in MODES:
        raise ValueError(f"mode must be one of {MODES}")
    judge_model = judge_model or DEFAULT_JUDGE
    df = load_questions()
    if limit:
        df = df.head(limit)
    run_name = run_name or f"{model.replace('/', '_')}_{mode}_{datetime.now():%Y%m%d_%H%M%S}"
    run_dir = RUNS_DIR / run_name
    run_dir.mkdir(parents=True, exist_ok=True)
    pred_path = run_dir / "predictions.jsonl"

    done = set()
    if pred_path.exists():
        done = {json.loads(l)["id"] for l in pred_path.read_text().splitlines() if l.strip()}
    todo = df[~df["id"].isin(done)]
    config = {"model": model, "mode": mode, "n_items": len(df), "max_tokens": MAX_TOKENS,
              "reasoning_effort": effort}
    if mode == "open":
        config["judge_model"] = judge_model
    (run_dir / "config.json").write_text(json.dumps(config, indent=2))

    client = make_client()
    with open(pred_path, "a") as f, ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {
            pool.submit(ask, client, model, r.question, mode, judge_model, effort): r for r in todo.itertuples()
        }
        for i, fut in enumerate(as_completed(futures), start=1):
            r = futures[fut]
            out = fut.result()
            rec = {"id": r.id, "label": r.label, "model": model, **out}
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            mark = "✓" if out["pred"] == r.label else ("!" if out["error"] else "✗")
            free = f'  ("{out["free_answer"]}")' if out.get("free_answer") else ""
            print(f"[{i}/{len(todo)}] {mark} {r.id} {r.label} -> {out['pred']}{free}")
    print(f"Saved to {pred_path}")
    return run_dir


def load_run(run_dir: str | Path) -> pd.DataFrame:
    """Join a run's predictions with the questions."""
    preds = pd.read_json(Path(run_dir) / "predictions.jsonl", lines=True)
    preds = preds.drop_duplicates("id", keep="last").drop(columns=["label"])
    df = load_questions().merge(preds, on="id", how="inner")
    df["correct"] = df["pred"] == df["label"]
    return df


def score(df: pd.DataFrame) -> dict:
    """Summary tables for a joined run DataFrame (from load_run)."""
    by_estimand = (
        df.groupby(["group", "label"], sort=False)["correct"].agg(["mean", "sum", "count"])
        .rename(columns={"mean": "accuracy", "sum": "n_correct", "count": "n"})
    )
    by_group = df.groupby("group", sort=False)["correct"].agg(["mean", "count"]).rename(
        columns={"mean": "accuracy", "count": "n"}
    )
    by_domain = df.assign(sheet=df["domain"].eq("health (sheet)")).groupby("sheet")["correct"].agg(
        ["mean", "count"]
    ).rename(index={True: "sheet example", False: "new questions"}, columns={"mean": "accuracy", "count": "n"})
    err_cols = ["id", "label", "pred"] + (["free_answer"] if "free_answer" in df else []) + [
        "domain", "question", "raw"]
    errors = df[~df["correct"]][err_cols]
    confusions = (
        errors.groupby(["label", "pred"], dropna=False).size().sort_values(ascending=False)
        .rename("count").reset_index()
    )
    return {
        "accuracy": df["correct"].mean(),
        "n": len(df),
        "n_unparsed": int(df["pred"].isna().sum()),
        "by_group": by_group,
        "by_estimand": by_estimand,
        "sheet_vs_new": by_domain,
        "confusions": confusions,
        "errors": errors,
    }


def confusion_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Label × prediction counts, with rows and columns in catalog order."""
    cm = pd.crosstab(df["label"], df["pred"].fillna("UNPARSED"))
    cols = [k for k in KEYS if k in cm.columns] + [c for c in cm.columns if c not in KEYS]
    return cm.reindex(index=[k for k in KEYS if k in cm.index], columns=cols, fill_value=0)


def print_report(run_dir: str | Path) -> None:
    s = score(load_run(run_dir))
    pd.set_option("display.width", 160, "display.max_colwidth", 80)
    print(f"\nAccuracy: {s['accuracy']:.1%} on {s['n']} questions ({s['n_unparsed']} unparsed)\n")
    print("By group:\n", s["by_group"].round(3), "\n")
    print("Sheet example vs new questions:\n", s["sheet_vs_new"].round(3), "\n")
    print("Top confusions (label -> pred):\n", s["confusions"].head(15).to_string(index=False))


# ---------------------------------------------------------------- CLI

def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("build", help="write the dataset files under data/")
    r = sub.add_parser("run", help="query a model and score it")
    r.add_argument("--model", default=DEFAULT_MODEL)
    r.add_argument("--limit", type=int)
    r.add_argument("--mode", choices=MODES, default="names",
                   help="names: option list; defs: list with formulas; open: no list, judge maps the answer")
    r.add_argument("--judge-model", default=None, help=f"open mode only (default {DEFAULT_JUDGE})")
    r.add_argument("--effort", choices=["low", "medium", "high"], default=None,
                   help="reasoning_effort; turns thinking on for hybrid models (DeepSeek, Mistral)")
    r.add_argument("--run-name")
    r.add_argument("--workers", type=int, default=8)
    s = sub.add_parser("score", help="print the report for a saved run")
    s.add_argument("run_dir")
    a = p.parse_args()
    from idbench import logs
    logs.start(f"estimand_task_{a.cmd}" + (f"_{a.mode}_{a.model.split('/')[-1]}" if a.cmd == "run" else ""),
               args=vars(a))

    if a.cmd == "build":
        df = build_dataset()
        print(f"Wrote {len(df)} questions over {df['label'].nunique()} estimands to {QUESTIONS_JSONL}")
        print(f"Wrote {len(ESTIMANDS)} estimands to {ESTIMANDS_CSV}")
    elif a.cmd == "run":
        run_dir = run(a.model, a.limit, a.mode, a.run_name, a.workers, a.judge_model, a.effort)
        print_report(run_dir)
    else:
        print_report(a.run_dir)


if __name__ == "__main__":
    main()

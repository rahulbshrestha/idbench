"""Run the Causal AI Scientist (CAIS, github.com/causalNLP/causal-agent) on deterministic worlds, through the
Bifrost gateway. Runs in the `cais` conda env (CAIS needs Python 3.10 and its own pins); scoring happens in the
idbench env (idbench.det.evaluate --score-cais).

    /Users/rshrestha/miniconda3/envs/cais/bin/python idbench/det/cais_run.py --model azure/gpt-5.5 \
        --worlds single/s_S18_08_dataonly single/s_S39_09_full

CAIS gets what a model gets in open mode: the description (without the question), the question as its query, and
the CSV. Every CAIS stage builds its LLM via cais.config.get_llm_client; we swap that for a gateway client (custom
base URL, x-bf-vk key header, self-signed TLS). CAIS's own code is not modified.
Outputs: runs/det/cais_<model>/<world_id>.json with the CAIS result, explanation, method, timing and any error.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WORLDS = ROOT / "data" / "worlds_det"
GATEWAY = "https://bifrost.is.localnet/openai"


def read_key() -> str:
    for line in (ROOT / ".env").read_text().splitlines():
        if line.startswith("API_KEY="):
            m = re.search(r"sk-[A-Za-z0-9-]+", line)
            if m:
                return m.group(0)
    raise RuntimeError("no API_KEY in .env")


def patch_llm(model: str):
    import httpx
    from langchain_openai import ChatOpenAI
    key = read_key()

    def gateway_llm(provider=None, model_name=None, **kwargs):
        kwargs.pop("temperature", None)  # reasoning models reject temperature; the gateway model is fixed below
        return ChatOpenAI(model=model, base_url=GATEWAY, api_key=key, default_headers={"x-bf-vk": key},
                          http_client=httpx.Client(verify=False, timeout=300), **kwargs)
    import cais.config
    cais.config.get_llm_client = gateway_llm
    import cais.agent  # noqa: F401  (import every module that bound the name, then rebind it)
    for name, mod in list(sys.modules.items()):
        if name.startswith("cais") and getattr(mod, "get_llm_client", None) is not None:
            mod.get_llm_client = gateway_llm


def split_description(text: str) -> tuple[str, str]:
    body, q = text.split("## Question")
    body = re.sub(r"^# \S+\n", "", body).strip()
    return body, q.strip()


def run(world: str, model: str, out: Path, routing: str = "conditional_graph") -> dict:
    from cais.agent import CausalAgent
    import cais
    import subprocess
    src = Path(cais.__file__).resolve().parents[1]
    rev = subprocess.run(["git", "-C", str(src), "rev-parse", "--abbrev-ref", "HEAD"], capture_output=True, text=True).stdout.strip()
    dirty = bool(subprocess.run(["git", "-C", str(src), "status", "--porcelain", "cais"], capture_output=True, text=True).stdout.strip())
    w = WORLDS / world
    f = out / f"{w.name}.json"
    if f.exists():
        return json.loads(f.read_text())
    desc, query = split_description((w / "description.md").read_text())
    t0, rec = time.time(), {"world_id": w.name, "set": w.parent.name, "model": model, "system": "CAIS",
                            "routing": routing, "query": query,
                            "cais_source": f"{src} @ {rev}{' (+local edits)' if dirty else ''}"}
    try:
        agent = CausalAgent(dataset_path=str(w / "data.csv"), dataset_description=desc, model_name=model,
                            provider="openai")
        res = agent.run_analysis(query=query, llm_method_selection=False, method_selection=routing,
                                 interactive=False)
        rec.update(result=res, method=getattr(agent, "selected_method", None),
                   variables=str(getattr(agent, "variables", "")), error=None)
    except Exception as e:
        rec.update(result=None, error=f"{type(e).__name__}: {e}", trace=traceback.format_exc()[-3000:])
    rec["seconds"] = round(time.time() - t0, 1)
    blob = json.dumps(rec, default=str)
    if any(t in blob for t in ("Connection error", "APIConnectionError", "Error code: 429", "Error code: 504")):
        # CAIS falls back silently when an LLM call fails; such a run is not a CAIS answer. Retry on resume.
        rec["error"] = rec.get("error") or "gateway failure during the run (not saved)"
        return rec
    f.write_text(json.dumps(rec, indent=1, default=str))
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="azure/gpt-5.5")
    ap.add_argument("--worlds", nargs="+", required=True, help="paths under data/worlds_det, e.g. single/s_S7_00_full")
    ap.add_argument("--routing", default="conditional_graph", choices=["conditional_graph", "tree_v2", "legacy"],
                    help="conditional_graph routes through the CAIS registry (CAIS_Registry_Code_Aligned.xlsx in this repo)")
    ap.add_argument("--tag", default="", help="suffix for the output directory, e.g. patched")
    a = ap.parse_args()
    import os
    os.environ.setdefault("CAIS_REGISTRY_PATH", str(ROOT / "CAIS_Registry_Code_Aligned.xlsx"))
    import warnings
    warnings.filterwarnings("ignore")
    patch_llm(a.model)
    out = ROOT / "runs" / "det" / (f"cais_{a.routing}_{a.model.replace('/', '_')}" + (f"_{a.tag}" if a.tag else ""))
    out.mkdir(parents=True, exist_ok=True)
    for wd in a.worlds:
        r = run(wd, a.model, out, a.routing)
        print(f"{r['world_id']}: method={r.get('method')} error={r.get('error')} ({r['seconds']}s)", flush=True)


if __name__ == "__main__":
    main()

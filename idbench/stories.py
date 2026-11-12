"""Step 1 of model-generated worlds: a list of study "stories" that worlds are built from.

Each story is a realistic study setting (domain, units, treatment, outcome, data), tied to one estimand and to the
catalog strategy whose design feature exists in the story, plus tempting strategies a world can later break.

Coverage is fixed before the model is called:
  - 10 domains x 10 stories,
  - every one of the 40 estimands at least twice, with 20 extra slots for commonly studied estimands,
  - no estimand repeated within a domain.
The model then writes the 10 stories for a domain in one call, so stories in a domain don't repeat each other.

    python -m idbench.stories --model azure/gpt-5.1          # writes data/stories/stories.{jsonl,csv}
    python -m idbench.stories --domains 0 --model ...        # regenerate one domain only
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
import time
from pathlib import Path

import pandas as pd

import estimand_bench as eb
from . import catalog

OUT = catalog.ROOT / "data" / "stories"
SEED = 20261112
PER_DOMAIN = 10

DOMAINS = [
    ("clinical_medicine", "Clinical medicine: hospitals, trials, treatments, devices, surgery, nursing, pharmacy."),
    ("public_health", "Public health and epidemiology: prevention, screening, vaccination, environmental exposures, "
                      "health policy, nutrition, substance use."),
    ("labor_public_econ", "Labor and public economics: wages, job training, minimum wage, taxes, unemployment "
                          "insurance, pensions, welfare programs."),
    ("education", "Education: schools, teachers, class size, tutoring, curricula, scholarships, admissions, "
                  "online learning, early childhood."),
    ("political_science", "Political science and governance: elections, campaigns, turnout, legislatures, "
                          "public administration, local government, civic participation."),
    ("sociology_crime_law", "Sociology, criminology and law: policing, courts, sentencing, prisons, housing, "
                            "neighborhoods, family, migration, discrimination."),
    ("psychology_behavior", "Psychology and behavioral science: interventions, nudges, therapy, wellbeing, "
                            "habits, decision making, lab and field experiments."),
    ("business_platforms", "Business, marketing and online platforms: pricing, advertising, recommendations, "
                           "A/B tests, firm management, retail, gig work, social networks."),
    ("environment_agriculture_energy", "Environment, agriculture and energy: farming practices, irrigation, "
                                       "pollution regulation, conservation, electricity use, climate adaptation."),
    ("development_urban_transport", "Development economics, cities and transport: microfinance, cash transfers, "
                                    "infrastructure, roads, transit, water and sanitation, housing programs."),
]

# The 20 extra slots on top of two per estimand: estimands that applied studies target most often.
EXTRA = ["ATE"] * 3 + ["ATT"] * 3 + ["LATE"] * 2 + ["ITT"] * 2 + ["CATE"] * 2 + ["ATT_GT"] * 2 + \
        ["ATE_CUTOFF", "SURVIVAL", "DOSE_RESPONSE", "NIE", "SPILLOVER", "SINGLE_UNIT"]

FIELDS = ["title", "setting", "unit", "n_units_typical", "treatment", "treatment_type", "outcome", "outcome_type",
          "data_structure", "design_feature", "estimand", "causal_question", "target_strategy",
          "why_target_works", "tempting_strategies", "hidden_factor", "covariates", "post_treatment_variables"]

SYSTEM = ("You are an applied causal-inference researcher who designs realistic study scenarios for a benchmark. "
          "You know study designs across the social, health and natural sciences and write precisely.")


def slots(seed: int = SEED) -> list[list[str]]:
    """Estimands for each domain: 10 per domain, every estimand at least twice, no repeats within a domain."""
    keys = list(catalog.estimands()["key"])
    pool = keys * 2 + EXTRA
    assert len(pool) == len(DOMAINS) * PER_DOMAIN
    rng = random.Random(seed)
    order = rng.sample(keys, len(keys))  # random estimand order; copies of one estimand stay adjacent
    pool.sort(key=order.index)
    perm = rng.sample(range(len(DOMAINS)), len(DOMAINS))
    groups = [[] for _ in DOMAINS]
    for i, k in enumerate(pool):  # deal round-robin: copies of an estimand land in different domains
        groups[perm[i % len(DOMAINS)]].append(k)
    for g in groups:
        assert len(g) == PER_DOMAIN and len(set(g)) == len(g)
        rng.shuffle(g)
    return groups


def _estimand_block(key: str) -> str:
    e = catalog.estimand(key)
    cands = "; ".join(f"{c} {v['strategy']} ({v['link']}{', local' if v['local'] else ''})"
                      for c, v in catalog.candidates(key).items())
    return (f"- {key}: {e['name']}. Definition: {e['po_equation']}.\n"
            f"  Strategies that can identify it (pick target_strategy from these): {cands}")


def _strategy_list() -> str:
    s = catalog.strategies()
    return "\n".join(f"{r.code} {r.strategy} — needs: {r.data_requirements}" for r in s.itertuples())


def build_prompt(domain: str, domain_desc: str, keys: list[str]) -> str:
    blocks = "\n".join(_estimand_block(k) for k in keys)
    return f"""\
Write {len(keys)} study stories for the domain below, one per estimand listed. Each story is the seed for a
synthetic dataset: we will later write a structural causal model that matches the story, simulate 10-20 recorded
variables from it, and ask a model under test to answer the causal question. In that dataset the target strategy
will work and the tempting strategies will fail because some assumption is broken.

DOMAIN: {domain_desc}

ESTIMANDS (one story each, in this order):
{blocks}

ALL STRATEGIES (codes for tempting_strategies; "needs" is the data each one requires):
{_strategy_list()}

Rules for each story:
- Realistic and specific: a plausible place, period, population and data source a researcher could actually get.
  Invent names of places, programs and organizations; do not use real companies, people or brands.
- Stories in this domain must differ from each other in setting, unit of analysis and treatment.
- Units can be people, households, firms, schools, villages, counties, stores, websites, plots of land, etc.
- The design_feature must make target_strategy work naturally (e.g. a lottery, an eligibility cutoff, a policy
  change in some regions, a randomized encouragement, a recorded mediator, repeated measurements, a network).
- The causal_question must be phrased in plain domain language, with no technical terms, and must pin down the
  estimand exactly (who it is about, which contrast, which outcome and when).
- tempting_strategies: 2-3 codes from ALL STRATEGIES (not the target) that a researcher would plausibly try on this
  data, each with the assumption that would fail and how the story makes it fail.
- hidden_factor: one plausible unrecorded variable that affects treatment and outcome.
- covariates: 5-12 recorded pre-treatment variables. post_treatment_variables: 0-3 recorded variables affected by
  treatment (traps for adjustment).
- Avoid the smoking-and-cancer example.

Return only JSON: {{"stories": [ {{...}}, ... ]}} where each story has exactly these keys:
title (short), setting (3-5 sentences: who, where, when, what happened, how the data were collected),
unit, n_units_typical (integer), treatment, treatment_type (binary | multi-valued | continuous | time-varying |
sequence), outcome, outcome_type (continuous | binary | count | time-to-event | ordinal), data_structure
(e.g. cross-section, two-period panel, multi-year panel, trial with follow-up, clustered/network),
design_feature, estimand (the key exactly as given), causal_question, target_strategy (code),
why_target_works (1-2 sentences), tempting_strategies (list of {{"code", "fails_because"}}), hidden_factor,
covariates (list of strings), post_treatment_variables (list of strings).
"""


def _parse(text: str) -> list[dict]:
    m = re.search(r"\{.*\}", text or "", re.S)
    if not m:
        raise ValueError("no JSON object in the reply")
    raw = re.sub(r",\s*([}\]])", r"\1", m.group(0))  # tolerate trailing commas
    return json.loads(raw)["stories"]


def validate(story: dict, expected_key: str) -> list[str]:
    """Problems with one story (empty list = fine)."""
    probs = [f"missing {f}" for f in FIELDS if f not in story or story[f] in (None, "")]
    if story.get("estimand") != expected_key:
        probs.append(f"estimand {story.get('estimand')} != {expected_key}")
    cands = catalog.candidates(expected_key)
    if story.get("target_strategy") not in cands:
        probs.append(f"target_strategy {story.get('target_strategy')} not a candidate for {expected_key}")
    codes = set(catalog.strategies()["code"])
    for t in story.get("tempting_strategies") or []:
        c = t.get("code") if isinstance(t, dict) else t
        if c not in codes:
            probs.append(f"tempting strategy {c} not in catalog")
        elif c == story.get("target_strategy"):
            probs.append("tempting strategy equals target")
    return probs


def generate_domain(client, model: str, d: int, keys: list[str], effort: str | None, tries: int = 3) -> dict:
    name, desc = DOMAINS[d]
    prompt = build_prompt(name, desc, keys)
    last = None
    for attempt in range(tries):
        out = eb.chat_full(client, model, SYSTEM, prompt, effort)
        rec = {"domain": name, "keys": keys, "attempt": attempt + 1, "model": model, "effort": effort,
               "prompt": prompt, **out}
        try:
            stories = _parse(out["text"])
            if len(stories) != len(keys):
                raise ValueError(f"{len(stories)} stories, expected {len(keys)}")
            rec["stories"] = stories
            rec["problems"] = {i: p for i, (s, k) in enumerate(zip(stories, keys)) if (p := validate(s, k))}
            if not rec["problems"]:
                return rec
        except Exception as e:  # unparsable or wrong count: retry
            rec["parse_error"] = f"{type(e).__name__}: {e}"
        last = rec
        print(f"  {name}: attempt {attempt + 1} not clean "
              f"({rec.get('parse_error') or rec.get('problems')})", file=sys.stderr)
    return last


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", default="azure/gpt-5.1")
    ap.add_argument("--effort", default="low", help="reasoning effort (none to disable)")
    ap.add_argument("--domains", default="all", help="comma-separated domain indices, or all")
    ap.add_argument("--max-tokens", type=int, default=20000)
    args = ap.parse_args(argv)
    effort = None if args.effort == "none" else args.effort
    eb.MAX_TOKENS = args.max_tokens

    groups = slots()
    which = range(len(DOMAINS)) if args.domains == "all" else [int(x) for x in args.domains.split(",")]
    raw_dir = OUT / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    client = eb.make_client()

    for d in which:
        t0 = time.time()
        rec = generate_domain(client, args.model, d, groups[d], effort)
        (raw_dir / f"{d:02d}_{DOMAINS[d][0]}.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False))
        n_ok = len(rec.get("stories") or []) - len(rec.get("problems") or {})
        print(f"{DOMAINS[d][0]}: {n_ok}/{len(groups[d])} clean stories in {time.time() - t0:.0f}s"
              f"{' — ' + rec['parse_error'] if rec.get('parse_error') else ''}")

    collect()


def collect():
    """Merge the per-domain raw files into stories.jsonl and stories.csv with ids st_001..st_100."""
    rows = []
    for f in sorted((OUT / "raw").glob("*.json")):
        rec = json.loads(f.read_text())
        for i, s in enumerate(rec.get("stories") or []):
            rows.append({"domain": rec["domain"], **{k: s.get(k) for k in FIELDS},
                         "problems": "; ".join(rec.get("problems", {}).get(str(i), rec.get("problems", {}).get(i, []))),
                         "model": rec["model"]})
    for i, r in enumerate(rows, 1):
        r["story_id"] = f"st_{i:03d}"
    if not rows:
        print("no stories yet")
        return
    with open(OUT / "stories.jsonl", "w") as fh:
        for r in rows:
            fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    flat = pd.DataFrame(rows)
    for c in ("tempting_strategies", "covariates", "post_treatment_variables"):
        flat[c] = flat[c].apply(lambda v: json.dumps(v, ensure_ascii=False))
    cols = ["story_id", "domain"] + FIELDS + ["problems", "model"]
    flat[cols].to_csv(OUT / "stories.csv", index=False)
    print(f"wrote {len(rows)} stories to {OUT / 'stories.csv'}")


if __name__ == "__main__":
    main()

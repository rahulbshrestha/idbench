"""The world plan: one row per world to generate.

Scope (2026-11-13): the 12 final estimands (estimands_final.csv), MAIN strategies only, no bounds.
That is 25 (estimand, strategy) pairs x 5 worlds = 125 worlds.

Each pair's 5 worlds are spread on purpose:
  - domain: 5 different domains per pair, with domains balanced over the whole plan (12-13 worlds each),
  - visibility: where the decoys' violations show, rotated over data / description / data + description.

    python -m idbench.plan        # writes data/plan/plan.csv
"""

from __future__ import annotations

import random

import pandas as pd

from . import catalog, logs

PLAN_DIR = catalog.ROOT / "data" / "plan"
SEED = 20261113
WORLDS_PER_PAIR = 5
LINKS = ("main",)  # which strategy links to plan for; add "added" later to extend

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
DOMAIN_DESC = dict(DOMAINS)

VISIBILITY = {
    "data": "Each decoy's violation must be detectable with a standard check on the data (balance, pre-trends, "
            "first stage, overlap, ...). The description stays neutral and does not hint at it.",
    "description": "Each decoy's violation must follow from facts stated in the description (how treatment was "
                   "decided, what else changed, who was eligible, ...). The data need not show it.",
    "data + description": "Each decoy's violation is stated or implied in the description AND visible in a "
                          "standard data check.",
}


def pairs(links=LINKS) -> list[tuple[str, str]]:
    out = []
    for key in catalog.estimands(final=True)["key"]:
        for code, v in catalog.candidates(key, final=True).items():
            if v["link"] in links:
                out.append((key, code))
    return out


def build(seed: int = SEED) -> pd.DataFrame:
    rng = random.Random(seed)
    names = [d for d, _ in DOMAINS]
    used = {d: 0 for d in names}
    vis = list(VISIBILITY)
    strat = catalog.strategies().set_index("code")["strategy"]
    rows = []
    for p, (key, code) in enumerate(pairs()):
        # the 5 least-used domains so far, random tie-break
        doms = sorted(names, key=lambda d: (used[d], rng.random()))[:WORLDS_PER_PAIR]
        rng.shuffle(doms)
        for j, dom in enumerate(doms):
            used[dom] += 1
            rows.append({"estimand": key, "strategy": code, "strategy_name": strat[code], "link": "main",
                         "domain": dom, "visibility": vis[(p + j) % len(vis)], "replicate": j + 1})
    df = pd.DataFrame(rows)
    df.insert(0, "world_id", [f"w_{i:03d}" for i in range(1, len(df) + 1)])
    return df


def load() -> pd.DataFrame:
    return pd.read_csv(PLAN_DIR / "plan.csv", dtype=str)


def main():
    logs.start("plan", outputs=str(PLAN_DIR / "plan.csv"))
    df = build()
    PLAN_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(PLAN_DIR / "plan.csv", index=False)
    print(f"{len(df)} worlds from {df.groupby(['estimand', 'strategy']).ngroups} pairs -> {PLAN_DIR / 'plan.csv'}")
    print("per domain:", df.domain.value_counts().to_dict())
    print("per visibility:", df.visibility.value_counts().to_dict())
    logs.note(worlds=len(df))


if __name__ == "__main__":
    main()

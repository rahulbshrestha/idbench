# IDBench ground truth

Three CSVs define IDBench's ground truth. Code reads these files (via `idbench/catalog.py`), not the live sheets.
`manifest.json` records the source Google Sheets, their revision IDs and the retrieval date.

The source sheets describe themselves as a working draft ("verify specific conditions before citing them"), so
freeze and version this folder before running experiments for the paper.

## Files

| File | Rows | Key | One row per |
|---|---|---|---|
| `estimands.csv` | 40 | `key` (ATE, ATT, …) | estimand |
| `strategies.csv` | 64 | `code` (S1–S64) | identification strategy |
| `assumptions.csv` | 380 | `id` (S34.2, …) | (strategy, assumption) |

Joins: `estimands.*_strategies` and `assumptions.code` → `strategies.code`; `strategies.*_for` → `estimands.key`.
Lists inside a cell are `;`-separated.

### estimands.csv

| Column | Meaning |
|---|---|
| key | Short key, also used by the estimand task (`estimand_items.ESTIMANDS`) |
| row | Row number in the source sheet (1–40) |
| group, name | Group and full name |
| causal_question | Example question, using smoking and lung cancer |
| po_equation, scm_equation | Definition in potential-outcomes and SCM notation (symbols below) |
| rung | Ladder-of-causation rung; some are convention-dependent |
| scale | Scales the estimand is reported on |
| main_strategies | S-codes of the usual identification routes |
| added_strategies | S-codes of routes that need stronger or more specialized assumptions |
| bounds_strategies | S-codes that give bounds, not a point value |
| main_local, added_local, bounds_local | Subset of the codes above that identify only a local or subgroup version |
| identification_note | Set when there is no main strategy (e.g. "Generally not identified") |
| notes | Caveats from the sheet |

### strategies.csv

| Column | Meaning |
|---|---|
| code, number | S1–S64 and its number |
| group, strategy | Strategy family and name |
| main_for, added_for, bounds_for | Estimand keys this strategy identifies (same links as in estimands.csv) |
| main_for_local, added_for_local, bounds_for_local | Subset identified only locally |
| data_requirements | What the data must contain (`•`-separated lines). Missing data means the strategy can't be used, which is different from an assumption failing |
| holds_by_design | Assumptions true because of how the study was run |
| n_assumptions, n_by_design, n_testable, n_untestable | Counts from assumptions.csv |
| testable_assumptions, untestable_assumptions | Short lists from the sheet |
| notes, key_references | Caveats and references (✓ = venue checked in the November 2026 review) |

### assumptions.csv

| Column | Meaning |
|---|---|
| id | `<code>.<n>`, the nth assumption of that strategy |
| code, strategy | Strategy it belongs to |
| assumption | The assumption |
| status | `By design` (16), `Testable` (79) or `Untestable` (285) |
| can_be_falsified | `Yes` / `No` / `Not applicable` (a test can reveal a violation, though passing doesn't prove it) |
| test_or_check | How to check it |
| how_to_violate | How to break it when building a ground-truth SCM for an IDBench item |
| where_violation_shows | `Data` (89): a standard check on the generated data finds it. `Description` (15): a design fact stated in the description. `Data + description` (16): both. `SCM + description` (99): invisible in the data, so the description must give a clue or the item can't be solved. `SCM + description; data may show it` (161): a falsification test can sometimes reveal it |

The consistency recipe (63 strategies) and the no-interference recipe (58 strategies) are identical wherever they appear.

### estimands_final.csv and strategies_final.csv (the final design)

The benchmark uses 12 estimands, chosen so that no causal question maps to two of them:
ATE, ATT, CATE, LATE, QTE, DOSE_RESPONSE, DTR, CDE, NDE, NIE, SPILLOVER, PN.

- `estimands_final.csv` has the same columns as estimands.csv, plus:
  - `row_full`: the row in the full list.
  - `distinguishing_feature`: what a causal question must say to single out this estimand.
  - `absorbs`: dropped estimands that are special cases or relabelings of this one. Questions of that kind map here.
  - `reattached`: strategies moved here from a dropped estimand. Its strategy links include them:
    - S29 and S31 to CATE (local, at the cutoff);
    - S30 to LATE (local);
    - S48 to DTR;
    - S44 to ATT.
- `strategies_final.csv` has the same columns as strategies.csv. It holds the 42 strategies linked to the final
  estimands, with main_for / added_for / bounds_for recomputed for the 12, plus `n_final_estimands`.
- assumptions.csv applies unchanged, since it is keyed by strategy code.
- In code, read these with `catalog.estimands(final=True)`, `catalog.strategies(final=True)` and
  `catalog.candidates(key, final=True)`.
- To rebuild: `python -m idbench.final_design`. The design (which estimands to keep, the reattachments, and the
  features) lives in that script.

## Rebuilding

Export each sheet tab to CSV under a raw folder (`<raw>/smoking_cancer_estimands/estimands.csv`,
`<raw>/strategy_assumptions/by_code.csv`, `<raw>/strategy_assumptions/assumption_detail.csv`), then run
`python -m idbench.master_lists <raw>`. It checks every estimand–strategy link against both source tabs
(129 links, 10 local, on 2026-11-10) and stops if they disagree.

## Notation (from the estimands sheet's Notation tab)

| Symbol | Meaning | Used in rows |
|---|---|---|
| T | Smoking (1 = smokes, 0 = doesn't smoke) | All rows, unless a row redefines it |
| Y | Lung cancer diagnosed by age 70 (1 = yes, 0 = no). People who die of other causes before 70 count as not diagnosed, so effects are total effects (Young et al., Statistics in Medicine, 2020) | All rows, except 11 to 13 and rows that say otherwise |
| Y (rows 11 to 13) | Lung function | 11 to 13 |
| X | Covariates, such as age or family history | All rows |
| Y(t) | A person's outcome under smoking status t | All rows |
| τ(x) | E[Y(1) − Y(0) \| X=x] | 4, 5 |
| Q_q[·] | The qth quantile of a distribution | 11 to 13 |
| M | Tar buildup in the lungs (the mediator) | 19 to 23 |
| G_t | A random draw from the distribution of M(t), given the covariates | 22, 23 |
| Y(t, α) | A person's outcome given their own smoking t and the share α of smokers in their community | 28 to 30 |
| A | Asbestos exposure (1 = exposed) | 37 |
| Y(t, a) | Outcome if smoking were set to t and asbestos to a | 37 |
| π(X) | A rule that assigns the quit program based on X | 17, 38 |
| M₁, M₂ | Two mediators: tar (M₁) and inflammation (M₂), which don't affect each other | 39 |
| n, c | Hypothetical components of smoking: combustion (c) acts on cancer only through tar; nicotine (n) acts through other paths | 40 |
| do(T=t) | SCM intervention: set T to t by replacing its equation | SCM equations, rung 2 rows |
| Y_{T=t} | SCM counterfactual: Y if T had been set to t; the same as Y(t) | SCM equations, rung 3 rows |
| M_{T=t} | The mediator's value if T had been set to t; the same as M(t) | 20, 21, 39 |
| Rung 2 | Defined by interventions only, possibly conditioned on pre-treatment variables | Rung column |
| Rung 3 | Conditions on what actually happened, or compares outcomes across worlds | Rung column |
| T (rows 15 and 16) | Pack-years smoked | 15, 16 |
| T (row 18) | Cigarettes per day | 18 |
| Q | Quit program, set by a rule π(X) (1 = offered) | 17, 38 |
| D (row 14) | Age at lung cancer diagnosis; infinite for people who die of other causes first | 14 |
| (local) | After a strategy: it identifies only a local or subgroup version of the row's estimand. See the Notes column | Strategy columns |
| Rung rule | Classified by definition: rung 3 if the estimand conditions on the observed treatment or on cross-world quantities (Pearl, Causality, 2009; Shpitser and Pearl, UAI, 2009). Under Wu and Wang (arXiv, 2026), estimands that depend only on marginal potential outcome distributions, such as the ATT, are rung 2. Rows marked convention-dependent change rung under that alternative | Rung column |

## Glossary and changelog (from the strategy sheet's Notes tab)

| Item | Meaning |
|---|---|
| Codes | One list, S1 to S64. Related strategies share a group and have consecutive codes. |
| Main strategy for | A usual identification route for this estimand. |
| Needs added assumptions for | A route that needs stronger or more specialized assumptions for this estimand. |
| Bounds for | The strategy gives bounds on this estimand, not a single value. Bounds need fewer assumptions than point identification. |
| (local) | The strategy identifies only a local or subgroup version of that estimand. See the Notes column. |
| Data requirements | What the data must contain for the strategy to be usable. Every strategy also needs each unit's treatment and outcome. Missing data means the strategy can't be used, which is different from an assumption failing. |
| Holds by design | True because of how the study was run, such as documented random assignment. Confirm it from the protocol; balance checks can reveal implementation failures. |
| Testable | The data can check it directly. |
| Untestable | The data can't directly confirm it; it relies on design or domain knowledge. |
| † | Untestable overall, but a test can reveal a violation. Passing it doesn't prove the assumption. |
| Key references | ✓ = venue checked against a source during the November 2026 review. Others are from memory; check them before citing. |
| Caveat | Pairings and classifications are a working draft. Verify specific conditions before citing them. |
| Caveat | Consistency and no interference are listed for each strategy where they apply. S5, S6 and S11 model interference instead; S41 and S43 consider spillovers to donor units; S62 builds both into its equations. |
| Caveat | Example questions and equations use smoking and lung cancer. |
| Changes, 7 Nov 2026 | Added full compliance to S1 to S4; added the 'Holds by design' status; marked local identification; rewrote separable effects (S54); renamed S50 and S51; added cutoff assumptions to S29 to S33 and staggered DiD assumptions to S35; fixed fuzzy DiD (S37); added references; fixed wording in S25, S26, S28, S52, S59, S60, S64. |
| Verified, 7 Nov 2026 | S1 checked against Hernán and Robins (What If, Chapters 2 and 3) and Ding (Chapters 2, 5 and 21). |
| Changes, 7 Nov 2026 (review) | Moved bounds strategies (S53, S58, S61, S63, S64) to a separate Bounds column. Added S35 as a main strategy for the ATT, and S14 and S39 for the ATU. Marked fuzzy DiD as local for the LATE. Added the ATT and continuous-dose versions of overlap to S7. |
| How to violate it | How to break the assumption when building a ground-truth SCM for an IDBench item. |
| Where the violation must show | Data: the violation shows in the generated data and a standard check finds it. Description: a design fact, stated in the dataset description. SCM + description: built into the SCM but invisible in the data, so the description must give a clue or the item can't be solved. 'Data may show it': a falsification test can sometimes reveal it. Data + description: both. |

---
title: "RQFI Design Philosophy — Deep Dive"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/01_CORPUS_ARCHITECTURE/RQFI_DESIGN_PHILOSOPHY.md
document_type: document
last_reviewed: 2026-11-30
status: "Foundational document; elaborates `MASTER_BLUEPRINT.md` §\"Architectural Principles.\""
---
# RQFI Design Philosophy — Deep Dive

**RQFI — Corpus Architecture**
**Status:** Foundational document; elaborates `MASTER_BLUEPRINT.md` §"Architectural Principles."

---

## 1. The Problem the Corpus Solves

Quantitative finance knowledge is unusually hostile to naive text corpora for four structural reasons:

1. **Derivational depth.** A claim like "the Heston price of a European call is $C = S_0 P_1 - K e^{-rT} P_2$" is meaningless without the characteristic function, the Fourier inversion, and the measure-change that produces $P_1, P_2$. Flat encyclopedic coverage fails.
2. **Convention-dependence.** "Volatility" means realized, Parkinson, Garman–Klass, implied, or forecast volatility depending on context; "yield" means coupon, yield-to-maturity, spot, forward, or continuously compounded. A corpus that doesn't pin conventions teaches confident error.
3. **Temporal fragility.** Regulations (Basel III → Basel IV), market structure (Reg NMS, MiFID II), and instruments (LIBOR → SOFR) change; undated claims become wrong claims.
4. **Failure asymmetry.** In most domains a wrong claim is a wrong claim; in finance a wrong claim about hedging, capital, or model validation has a loss distribution attached.

The design philosophy below is a direct response to these four properties.

## 2. Principle 1 — Depth Over Document Count

The blueprint's first principle, made operational:

- **Coverage unit = topic cluster, not article.** A topic earns coverage only when it has (a) definitions and conventions, (b) the governing mathematics, (c) at least one derivation or computational path, (d) empirical/market context, and (e) failure modes or limitations. A file that stops at (a)–(b) is an *overview stub* and is flagged in the coverage matrix.
- **The five-layer test.** Before a division is marked Deep, every flagship topic must have files reaching layers 3–5 of the knowledge layering model (`KNOWLEDGE_LAYERING_MODEL.md`): not just facts, but derivations, model variants, and executable or worked instantiation.
- **No orphan topics.** Every file must be reachable from a `00_DIVISION_OVERVIEW` and, where applicable, from the cross-reference index. Orphan files are treated as unintegrated drafts.

## 3. Principle 2 — Evidence Over Confidence

Confidence is not a property of prose; it is a property of provenance. Every substantive claim carries one of four evidence grades (`EVIDENCE_GRADING.md`):

| Grade | Meaning | Corpus example |
|---|---|---|
| **Sourced** | Directly attributable to a canonical reference | "Merton (1974) models equity as a contingent claim on firm value" |
| **Derived** | Follows by algebra/stochastic calculus from stated premises | Black–Scholes PDE derivation |
| **Computed** | Numerical result reproducible from stated inputs/method | Heston price via Fourier inversion, $S_0=100, K=100, T=1, r=0.05, \kappa=2, \theta=0.04, \sigma=0.3, \rho=-0.7$ |
| **Hypothesis** | Interpretation, practitioner lore, or contested claim | "Pairs trading capacity declined post-2008 due to crowding" (grade: hypothesis pending citation) |

The discipline matters most at the boundary: a hypothesis written in declarative prose is indistinguishable from a sourced fact to a downstream consumer. The grading scheme forces the writer to mark the seam.

## 4. Principle 3 — Integration Over Isolation

Knowledge is a graph, not a list. Integration is enforced structurally:

- **Cross-division ownership rules** (`DIVISION_COVERAGE_MATRIX.md` §5) assign each concept exactly one primary home; secondary mentions are registered in `CROSS_REFERENCE_INDEX.md`.
- **Prerequisite graph** (`PREREQUISITE_GRAPH.md`) makes dependency order explicit so readers never consume a consumer before its substrate.
- **Shared registries** (32–43) prevent re-derivation: equations live in `32_EQUATIONS_MODELS_REGISTRY`, datasets in `33`, worked numbers in `35`, cases in `36`, citations in `37`, rules in `38`, code in `39`.
- **Case studies (36)** are the integration stress test: the 2008 crisis file must touch Divisions 5, 7, 8, 9, 10, 24, 25, 26, 27 simultaneously. If it can't, the divisions have a coverage gap the case exposes.

## 5. Principle 4 — Convention Discipline

Every file that uses a polysemous term must pin its convention on first use:

- Day-count: ACT/360 vs ACT/365 vs 30/360 stated, not assumed.
- Compounding: discrete vs continuous ($e^{rT}$ vs $(1+r/n)^{nT}$).
- Measure: physical $\mathbb{P}$ vs risk-neutral $\mathbb{Q}$ stated at every expectation.
- Units: basis points vs percent; returns log vs simple.
- Time: trading days vs calendar days for annualization ($\sqrt{252}$ vs $\sqrt{365}$).

This is not pedantry: the 2007 quant-quake literature (Khandani–Lo) is partly a story of convention mismatches between risk models and funding markets.

## 6. Principle 5 — Temporal Integrity

Every file carries an implicit as-of date; claims about regulation, market structure, and instrument availability must carry an explicit one. The corpus does not silently "update" — it versions (`VERSIONING_STRATEGY.md`). A Basel III file written in 2024 that ignores the Basel IV output-floor reforms is not wrong; it is *dated*. The reader must be able to tell which.

## 7. Principle 6 — Honest Frontier

Division 28 exists because frontier topics (rough volatility, quantum finance, LLM alpha) attract confident nonsense. The policy: frontier files must (a) state maturity honestly (established / active research / speculative), (b) separate what is proven from what is hypothesized, (c) cite the primary literature via Division 37, and (d) resist the temptation to present agent-based or ML results as if they were equilibrium theory.

## 8. Anti-Patterns Explicitly Rejected

| Anti-pattern | Why rejected | Corpus countermeasure |
|---|---|---|
| Encyclopedia-flat coverage | Derivations lost | Five-layer test, layering model |
| Confidence-by-verbosity | Long prose ≠ reliable | Evidence grading |
| Topic duplication across divisions | Retrieval pollution | Ownership rules + cross-ref index |
| Undated regulatory claims | Silent rot | As-of dating + versioning |
| "Everything is an ML problem" | Ignores structural finance | Boundary rules; Div 28 maturity labels |
| Code without derivation | Unverifiable numerics | 35_WORKED_EXAMPLES bridges math↔number |
| Math without market context | Correct but useless | Every flagship topic needs empirical layer |

## 9. The Design in One Paragraph

RQFI is a *derivation-first, evidence-graded, convention-pinned, temporally-dated, graph-integrated* corpus. It treats quantitative finance not as a body of facts to be recited but as a body of *arguments to be reconstructed* — each file should let a careful reader rebuild the result from premises, check it against a number, and know exactly which parts are sourced, derived, computed, or hypothesized. Everything else — file counts, word targets, division taxonomies — is scaffolding in service of that standard.

---
title: Knowledge Layering Model
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/01_CORPUS_ARCHITECTURE/KNOWLEDGE_LAYERING_MODEL.md
document_type: document
last_reviewed: 2026-11-30
status: "Normative model; every file is classified into one or more layers."
---
# Knowledge Layering Model

**RQFI — Corpus Architecture**
**Status:** Normative model; every file is classified into one or more layers.

---

## 1. The Five Layers

The corpus organizes knowledge into five layers, ordered by distance from raw fact to applied artifact:

```
L1 FACTS ──► L2 DERIVATIONS ──► L3 MODELS ──► L4 CODE ──► L5 CASES
(definitions,   (theorems,        (named        (implementation,  (instantiated
 conventions,    proofs,          model classes (pseudo/code,       narratives,
 data, citations)  computations)    & variants)    numerical I/O)    decisions)
```

A healthy topic has presence in all five layers. The current corpus is strongest at L1–L3, adequate at L4 (via `39_IMPLEMENTATION_CODE` and inline listings), and thinnest at L5 for non-crisis topics (only 10 case studies exist).

## 2. Layer Definitions

### L1 — Facts

Atomic, attributable statements: definitions, market conventions, institutional facts, historical data, regulatory texts. Characteristics: sourced grade; stable within an as-of window; low derivational content.

*Corpus homes:* Division overviews, `04_FINANCIAL_INSTRUMENTS` spec files, `33_FINANCIAL_DATASETS`, `38_REGULATORY_DOCUMENTS`, `37_ACADEMIC_LITERATURE`.

*Quality bar:* every L1 claim needs a citation, an as-of date, or a convention pin. "LIBOR was the dominant USD reference rate" is L1; "LIBOR was manipulated" is L2 (requires evidence chain).

### L2 — Derivations

The deductive machinery: proofs, PDE derivations, measure changes, calibration identities, no-arbitrage arguments. Characteristics: derived grade; the reader should be able to verify each step; notation must be pinned ($\mathbb{P}$ vs $\mathbb{Q}$, $d=ACT/360$, etc.).

*Corpus homes:* embedded within topical files (e.g., `05_DERIVATIVES_PRICING/01_BLACK_SCHOLES.md` derivation sections), `02_MATHEMATICAL_FOUNDATIONS`, `32_EQUATIONS_MODELS_REGISTRY` (which stores the *results* of derivations — the formulas — while divisions store the *derivations*).

*Boundary rule:* `32_REGISTRY` holds the equation and its conditions of validity; the owning division holds the derivation. Registry without derivation is a lookup table; derivation without registry entry is invisible to formula search.

### L3 — Models

Named, reusable model classes with variants, assumptions, calibration, and known failure modes: Heston, SABR, LMM, Merton jump-diffusion, GARCH-family, Black–Litterman, Avellaneda–Stoikov. Characteristics: the model is the unit — its *assumptions* and *where they break* are as important as its equations.

*Corpus homes:* topical files in Divisions 5–9, 11, 14–15, 23; `32_REGISTRY` organizes them by family (option pricing, rates, credit, vol, risk/portfolio, microstructure, asset-pricing, commodity/FX/digital).

*Quality bar:* a model file is incomplete without (a) SDE/PDE or statistical specification, (b) parameter set + calibration method, (c) at least two market contexts where it is standard, (d) at least one documented failure mode with citation.

### L4 — Code

Executable or pseudo-executable instantiation: Monte Carlo pricers, GARCH estimators, XVA exposure engines, backtesting harnesses. Characteristics: computed grade for any numerical output; code must be accompanied by the mathematical spec it implements (no orphan numerics).

*Corpus homes:* `39_IMPLEMENTATION_CODE` (canonical listings), `35_WORKED_EXAMPLES` (worked numerical instances), inline code blocks in topical files for small snippets.

*Quality bar:* every listing states language, dependencies, inputs, expected output, and the L2/L3 object it implements. A code file that can't be traced to a model file is a defect.

### L5 — Cases

Narrative instantiation where layers 1–4 collide with history: LTCM, 2008, Flash Crash, COVID, Archegos, SVB, GameStop, crypto cycles, yen carry unwind. Characteristics: the case is the *integration test* — it must cite the models that failed or worked, the regulations that mattered, and the numbers.

*Corpus homes:* `36_CASE_STUDIES` (10 files), plus embedded caselets in topical files.

*Quality bar:* a case study is not journalism; it must (a) identify the mechanism, (b) map it to specific corpus divisions/models, (c) extract the transferable lesson, (d) grade contested claims (e.g., "Archegos was a VaR failure" is partly hypothesis — the swaps' off-balance-sheet nature mattered more).

## 3. Layer Interactions and Feedback

Layers are not a pipeline; they loop:

- **L5 → L3:** Archegos (L5) motivates wrong-way-risk and counterparty-exposure model refinements (L3 in Div 9).
- **L4 → L2:** implementing a Fourier pricer exposes gaps in the characteristic-function derivation (L2), forcing its repair.
- **L1 → L5:** regulatory text changes (L1, Basel IV output floor) invalidate prior case interpretations (L5, 2008-era capital analysis).
- **L3 → L1:** a model's assumptions generate new empirical questions (e.g., rough vol → what does the volatility signature look like at HF? → new L1 data needs in Div 33).

## 4. Layer Coverage Audit (Current State)

| Layer | Coverage | Weakest divisions |
|---|---|---|
| L1 Facts | Strong | 23 (DeFi facts date fast), 25 (regulation churn) |
| L2 Derivations | Good in math/pricing; thin in microstructure empirics | 13, 14, 16 |
| L3 Models | Strong in 5–9; moderate elsewhere | 12 (strategy "models" are often lore), 22 |
| L4 Code | Thin overall | 39 has only 2 files; most code is inline snippets |
| L5 Cases | 10 files, all crisis-flavored | No "success case" set (e.g., a well-run market-making desk, a durable risk-parity program) |

**Priority implication:** the corpus's largest structural gap is L5 breadth and L4 depth — more worked examples and more implementation listings would raise practical value more than additional L1/L2 files in already-deep divisions.

## 5. Layering Rules for Writers

1. Every new file declares its primary layer in the header (`Layer: L2` etc.) and may list secondary layers.
2. A file may not *introduce* an L3 model without at least sketching its L2 derivation or explicitly deferring it (`Derivation: deferred to Division X`).
3. L4 files must name the L3 model they implement in the filename or header (`Implements: Heston Fourier pricer`).
4. L5 files must end with a "Corpus map" section linking back to the L1–L4 files they instantiate.
5. Cross-layer pairs (e.g., `05 §01` derivation ↔ `35 §01` worked example ↔ `39` code) should be registered in `08_CROSS_REFERENCE_INDEX.md` under a `TRIPLES` section when established.

## 6. Relation to Other Architecture Documents

- `EVIDENCE_GRADING.md` grades *claims*; this document grades *knowledge type*. A derived-grade claim lives naturally at L2; a sourced-grade claim at L1; computed outputs at L4; hypotheses cluster at L3–L5 interpretation.
- `POINT_IN_TIME_INTEGRITY.md` applies primarily to L1 (facts have as-of windows) and L5 (cases are dated by construction).
- `QUALITY_GATES.md` uses layer coverage as one of its division-level checks.

---
title: Retrieval Architecture Design
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/01_CORPUS_ARCHITECTURE/RETRIEVAL_ARCHITECTURE.md
document_type: document
last_reviewed: 2026-11-30
status: "Design document; describes how the Rama platform should retrieve from this corpus."
---
# Retrieval Architecture Design

**RQFI — Corpus Architecture**
**Status:** Design document; describes how the Rama platform should retrieve from this corpus.

---

## 1. Retrieval Requirements

The corpus is consumed by an AI platform answering quantitative-finance questions. Retrieval must satisfy four properties that generic RAG fails:

1. **Derivational coherence** — a query about "Heston pricing" needs the characteristic function, not just the formula; retrieval must pull *connected passages*, not isolated chunks.
2. **Convention sensitivity** — "volatility" queries must resolve to the right measure (implied vs realized vs GARCH-forecast); retrieval must disambiguate by context.
3. **Temporal awareness** — queries about "current capital rules" must surface as-of-dated claims; queries about "2008" must surface the case study, not Basel III final rules.
4. **Layer awareness** — "how is X computed?" wants L4 (code/examples); "why does X hold?" wants L2 (derivation); "what is X?" wants L1 (definition).

## 2. Corpus Structure as Retrieval Index

The directory taxonomy is itself the primary retrieval index — stronger than flat chunking:

```
quantitative_finance/
├── 00_MASTER_INDEX/          ← entry point, routing layer
├── 01_CORPUS_ARCHITECTURE/   ← meta layer (how to read)
├── 02..30_<DIVISION>/        ← knowledge leaves
│   └── NN_<topic>.md         ← retrieval units (files)
└── 32..43_<INFRA>/           ← reference stores
```

**Retrieval unit = file**, not chunk. Files average ~1,500 words (~2,000 tokens) — small enough for context windows, large enough to contain a self-contained derivation. Chunking is a *fallback* for files >4,000 words (notably Division 5 files).

## 3. Retrieval Layers

### Layer R0 — Routing (deterministic)

Before semantic search, route by structure:

- Query contains a division number or name → direct file lookup via `00_MASTER_INDEX`/`DIVISION_COVERAGE_MATRIX`.
- Query is a formula/equation → `32_EQUATIONS_MODELS_REGISTRY` (filename and registry tables are formula-indexed).
- Query is "compare X vs Y" → `40_COMPARATIVE_ANALYSIS`.
- Query is a historical event → `36_CASE_STUDIES` (10 known events; route by year/entity).
- Query is regulatory → `38_REGULATORY_DOCUMENTS` then `25_REGULATION_GOVERNANCE`.
- Query is "how to compute/implement" → `35_WORKED_EXAMPLES` then `39_IMPLEMENTATION_CODE`.

This layer handles ~30–40% of queries with zero embedding cost.

### Layer R1 — Division-scoped semantic search

For queries needing topical content:

1. Classify query → candidate divisions via `CROSS_REFERENCE_INDEX.md` (concept→division map) and `PREREQUISITE_GRAPH.md` (dependency-aware expansion: a "Heston calibration" query pulls Div 6 primary + Div 5 §18 secondary).
2. Embed query; retrieve top-k files *within candidate divisions* — division-scoped search prevents cross-domain noise (a "spread" query in FI shouldn't surface equity bid-ask spreads).
3. Return file-level results with header metadata (status, layer, evidence grade).

### Layer R2 — Passage-level expansion

Within the top 1–3 files, chunk by section (##/###) for passage retrieval — sections average 200–400 words, ideal for context injection. Preserve section numbering for citation.

### Layer R3 — Synthesis

For multi-division queries (e.g., "how did 2008 interact with XVA?"), retrieve from each relevant division and synthesize with explicit division attribution — never blend sources silently.

## 4. Metadata Schema

Each file carries (in header or sidecar) the fields retrieval needs:

| Field | Source | Used for |
|---|---|---|
| `division` | directory | scoping |
| `layer` | L1–L5 | intent matching |
| `evidence_grade` | S/D/C/H | confidence filtering |
| `as_of` / `vintage` | PIT framework | temporal filtering |
| `status` | Overview→Complete | depth preference |
| `prereqs` | prerequisite graph | context expansion |
| `fills` | gap ID | coverage queries |

Sidecar index (JSON/YAML) generated at build time; the markdown headers remain human-readable source of truth.

## 5. Handling the Known Defects

- **Duplicate filenames (Div 11/12):** retrieval must deduplicate by content similarity, not filename — near-duplicate files would otherwise return redundant passages. Until Batch-A consolidation, apply a similarity threshold (cosine > 0.85 → keep higher-word-count file).
- **Stale statistics:** index/dashboard files describe past states; retrieval for "current corpus size" should query the dashboard's regeneration commands, not quote stale numbers.
- **Empty scaffolds:** excluded from index entirely.

## 6. Query-Type → Retrieval Strategy

| Query type | Strategy |
|---|---|
| Definitional ("what is X?") | R0 if registry hit; else R1 in primary division, L1-weighted |
| Derivational ("derive/prove X") | R1 targeting L2 sections; prerequisite expansion |
| Computational ("price/calculate X") | R0 → 35/39; R1 for model spec (L3); R2 for worked numbers (L4) |
| Comparative ("X vs Y") | R0 → 40_COMPARATIVE; else R1 both divisions |
| Empirical ("does X predict Y?") | R1 in 14/15/16 with C-grade preference; surface dataset refs (33) |
| Regulatory ("what does Basel require?") | R0 → 38 then 25; as-of filter mandatory |
| Historical ("what happened in 2008?") | R0 → 36_CASE_STUDIES; cross-ref to affected divisions |
| Frontier ("quantum finance") | R1 in 28 with H-grade transparency |

## 7. Anti-Patterns

- **Flat corpus embedding** — ignores division boundaries; produces cross-domain noise.
- **Chunk-first retrieval** — loses derivational context; a formula chunk without its assumptions is dangerous.
- **Recency-blind retrieval** — surfaces undated regulatory claims alongside current ones.
- **Confidence-blind synthesis** — presents H-grade speculation with the same weight as D-grade derivations.

## 8. Implementation Notes

- Embedding model: any strong general-purpose embedder; finance-specific fine-tuning is a possible later enhancement (Division 28 §18 foundation models).
- Index rebuild: on every corpus batch (per MAINTENANCE_SOP); incremental update acceptable for single-file additions.
- Evaluation: `41_QUALITY_AUDITS` should include retrieval spot-checks — sample queries per division, verify top results land in the correct division and layer.

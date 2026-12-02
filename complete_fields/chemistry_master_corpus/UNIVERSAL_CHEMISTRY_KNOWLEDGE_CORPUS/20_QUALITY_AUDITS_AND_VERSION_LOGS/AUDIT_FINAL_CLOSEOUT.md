---
title: "FINAL CLOSEOUT AUDIT — Universal Chemistry Knowledge Corpus"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/20_QUALITY_AUDITS_AND_VERSION_LOGS/AUDIT_FINAL_CLOSEOUT.md
document_type: meta
last_reviewed: 2026-11-25
---
# FINAL CLOSEOUT AUDIT — Universal Chemistry Knowledge Corpus
Date: 2026-11-25

## Scope
Final integration audit after all expansion waves (rounds 1–4) completed or halted.

## Knowledge graph
- `18_CHEMICAL_KNOWLEDGE_GRAPH/build_graph.py` (no args): **3,165 nodes, 13,069 edges — OK, 0 errors, 0 warnings.**
- Merge (`merge_fragments.py`): 94 seed/fragment ID collisions resolved in favor of archive IDs; 154 `(planned)` draft placeholder nodes removed; 219 edges with dead endpoints pruned; identical rows deduplicated.
- Coverage: every canonical archive record ID is a graph node. Excluded by design: treatise-local `EQN-*`/`RXN-n` shorthand labels (file-local, non-canonical) and `PAPER-000001` (bibliography template row, not a record).
- Validator fixes applied: `NODE_ID_RE` accepts `CMP-O###`; `CHARACTERIZES` added to REL_TYPES; 110 `approximate` evidence values normalized to `unverified`.

## Indexes
- `19_GLOSSARIES_AND_INDEXES/RECORD_INDEX.tsv`: regenerated — 20,500 rows, 3,064 unique IDs, 18 namespaces, 192 files.
- `RECORD_INDEX_SUMMARY.md`: regenerated with per-namespace counts, ranges, and updated anomaly notes.
- `MASTER_INDEX.md`: regenerated — 193 files, ~1,394,561 words, 3,268 record definitions.

## Treatises
- 70/100 at Version 0.4 (~8.4–9.7k words each).
- 30/100 at Version 0.2/v0.1 — Departments I, V, VIII, XIII, XIX, XX. Deepener agents for these did not complete before closeout; files remain coherent v0.2 drafts (~2–5k words). This is the principal remaining gap vs the v0.4 target; expansion can resume later without structural changes.

## Prior audits (all clean at their scope)
- AUDIT_TREATISES.md — headers/word counts/cross-refs pass; D064 ee↔ΔΔG‡ fixed.
- AUDIT_ARCHIVES.md — archive ID/schema integrity.
- AUDIT_INTEGRATION.md — file_refs resolved; ENV→DATA normalization.
- AUDIT_RXN_R2.md — 143 equations machine-verified, 0 unbalanced.
- AUDIT_CMP_R2.md — 683 CMP records schema-verified; MW defects fixed.
- AUDIT_XREF.md — 1,024 round-2 records, zero collisions/dangling refs.

## Known limitations (documented, not defects)
- 30 treatises below v0.4 depth target.
- `(unverified)`/`(approximate)` flags remain on literature-variable values by convention.
- `CMP-O271b`/`CMP-O277b` cross-reference typos in compounds_drugs_natural_b.md (unresolved, low severity).
- 8 ambiguous MW-vs-formula discrepancies in compounds_drugs_natural_a.md flagged for author review (AUDIT_CMP_R2.md).
- Graph edges are structural (CONTAINS/DESCRIBED_IN/RELATED_TO/etc.), not a full semantic property graph.

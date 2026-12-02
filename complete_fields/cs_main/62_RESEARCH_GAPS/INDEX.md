---
id: gaps-index
title: "62_RESEARCH_GAPS — Index"
domain: research_gaps
subdomain: reference_data
abstract: "Catalog of known gaps in the reference-layer corpus build (sections 54-63): missing implementations, unverified claims, thin coverage areas, and KG semantics issues."
keywords: [gaps, coverage, unverified, audit-trail]
agent: agent_references
created: "2026-11-24"
version: "0.1"
sources: ["gaps.json"]
evidence_class: preliminary
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/62_RESEARCH_GAPS/INDEX.md
document_type: index
last_reviewed: 2026-11-24
---

# Research Gaps

`gaps.json` lists **26 gaps**. Summary:

| Severity | Count | Examples |
|---|---|---|
| high | 3 | No B-tree/LSM implementation (gap-01); no labs for concurrency/OS/profiling (gap-13); only 4 reference implementations (gap-14); thinnest treatise 15_HARDWARE_DESIGN (gap-15) |
| medium | 12 | Raw-socket HTTP, scientist coverage, KG thin domains, treatise-depth clusters 39/40/42/43/45, QUIC/BGP-sec/P4 check, interpretability/RLHF check, crypto labs, standards version re-verification |
| low | 8 | Benchmark results schema, Miller-Rabin bound, KG semantics, lab edge tests, storage walkthroughs, foundations cross-links |
| info | 1 | No treatises produced by this agent (by design) |

Categories now tracked: `missing_topic`, `thin_content`, `unverified`, `no_implementation`, `missing_lab`, `missing_implementation`, `missing_coverage`, `kg_coverage`, `kg_semantics`, `lab_coverage`, `testing_gap`, `versioning`.


## Audit notes (2026-11-24 second pass)
- Full-corpus `wc -w` survey run across sections 02-48; thinnest: 15_HARDWARE_DESIGN (6.0k), 39_SCIENTIFIC_COMPUTING (6.8k), 40_INTERDISCIPLINARY_COMPUTING (6.9k), 45_RELIABILITY_AND_SAFETY (9.1k), 43_SOFTWARE_ECOSYSTEMS (9.4k).
- 60_PRACTICAL_LABORATORIES: 7 labs only; 61_REFERENCE_IMPLEMENTATIONS: 4 projects only.
- All 45 taxonomy departments (02-48) exist as directories — no missing departments; gaps are depth/implementation-level.

## Top priorities
1. **gap-01 / gap-14**: B-tree/LSM storage engine + more reference implementations.
2. **gap-13**: concurrency/OS/profiling/security labs.
3. **gap-15 / gap-16 / gap-17**: expand thinnest treatise sections.
4. **gap-03 / gap-25**: DOI and standards-version verification.

This file is a living register — update as gaps close.

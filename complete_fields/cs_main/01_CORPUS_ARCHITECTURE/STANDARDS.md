---
title: Corpus Standards
corpus_id: computer_science
corpus_path: complete_fields/cs_main/01_CORPUS_ARCHITECTURE/STANDARDS.md
document_type: document
last_reviewed: 2026-11-30
---
# Corpus Standards

## Metadata (YAML front matter on every treatise/DB entry)
id, title, domain, subdomain, abstract, keywords[], agent, verification_status,
created, updated, version, sources[], evidence_class, related[], status.

## Evidence classes
mathematically_proven, formally_verified, experimentally_demonstrated,
empirically_measured, independently_replicated, officially_specified,
widely_accepted_practice, strongly_supported, preliminary, contested,
speculative, unknown.

## Rules
- Never fabricate theorems, proofs, complexities, APIs, versions, benchmarks.
- Distinguish spec vs implementation vs de-facto behavior.
- Do not reproduce copyrighted standards text; summarize and cite.
- Databases: JSON (primary), CSV for tables, SQL schemas where apt.
- Continuation: update 64_PROGRESS_REGISTRY after every completed artifact.

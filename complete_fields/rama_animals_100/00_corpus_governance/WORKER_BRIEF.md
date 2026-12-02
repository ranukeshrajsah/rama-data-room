---
title: Animalia Corpus Worker Brief
corpus_id: animals
corpus_path: complete_fields/rama_animals_100/00_corpus_governance/WORKER_BRIEF.md
document_type: document
last_reviewed: 2026-11-30
---
# Animalia Corpus Worker Brief

This brief is the shared contract for corpus-generation workers. Read `CORPUS_CHARTER.md` and `STYLE_GUIDE.md` before writing.

## Objective

Create a large, scientifically credible Markdown knowledge base under `/Users/northiamran/Desktop/rama_animals_100`. Each worker owns a disjoint set of top-level domain folders and must not edit files outside that scope.

## Production target

Each worker should aim for approximately **90,000–110,000 words** of finished corpus content. Prefer many substantive documents over a few oversized files.

A practical target is **28–40 Markdown files**, each generally **2,000–5,000 words**, with a few major syntheses up to **8,000 words**. Do not pad text; hit the word target through breadth and mechanism-level detail.

## Required workflow

1. Create the assigned subdomain folders inside your owned top-level domains.
2. Write an `INDEX.md` or `README.md` in each major subdomain if useful for navigation.
3. Write documents following `STYLE_GUIDE.md` exactly.
4. Use real references only: standard textbooks, reviews, taxonomic authorities, databases, institutional sources. Do not invent citations.
5. Cross-link related concepts by filename where useful.
6. Track progress and finish with a compact completion report.

## Scientific constraints

- Cover mechanisms, not encyclopedia fragments.
- Include exceptions and lineage-specific variation.
- Do not overgeneralize from vertebrates or mammals to all animals.
- Distinguish venomous (actively delivered toxin) from poisonous (harmful on contact/ingestion).
- Distinguish invertebrate as a descriptive grouping, not a natural clade.
- Preserve taxonomic uncertainty where classifications are disputed.
- For extinct animals, distinguish fossil observation, reconstruction, and inference.
- For conservation and population data, include assessment dates and uncertainty.
- For health topics, keep content educational and avoid clinical treatment advice.

## Completion envelope

Every worker's final response must end with:

```text
SUPERSET_WORKER_DONE
task: <task-id>
summary: <one-line outcome>
files: <comma-separated paths or none>
checks: <commands and outcomes>
handoff: <next-step context or none>
```

If blocked, end with:

```text
SUPERSET_WORKER_BLOCKED
task: <task-id>
reason: <specific blocker>
needs: <decision, access, or dependency required>
```

## Quality bar

A document is acceptable only if it has:

- correct metadata header;
- informative headings;
- substantive explanatory content;
- explicit uncertainty where needed;
- real references;
- correct file placement;
- no fabricated names, citations, statistics, or unsupported claims.

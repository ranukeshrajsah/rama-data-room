---
title: "Plants Corpus — Authoring Style Guide"
corpus_id: plants
corpus_path: complete_fields/rama_plants_100/00_corpus_governance/STYLE_GUIDE.md
document_type: methodology
last_reviewed: 2026-11-30
---
# Plants Corpus — Authoring Style Guide

Every contributor (human or agent) MUST follow this guide so the corpus stays consistent, retrievable, and scientifically honest.

## 1. File format

- All documents are Markdown (`.md`), UTF-8, one topic per file.
- File names: `snake_case.md`, descriptive of the topic (e.g. `c4_photosynthesis.md`, `cam_photosynthesis.md`).
- Place each file in the folder that matches its domain (see `README.md` for the map). If no folder fits, use the closest domain folder — do NOT invent new top-level folders.

## 2. Required header block

Every document begins with a YAML-style metadata header (plain text, not strict YAML is fine, but keep the `key: value` form):

```
---
title: <Human-readable title>
corpus_id: plants
domain: <NN_domain_name>
subdomain: <folder name>
topic: <short topic slug>
document_type: <foundations|taxonomy|profile|mechanism|comparative|review|dataset|methodology|glossary>
biological_scale: <molecular|cellular|organismal|population|community|ecosystem|planetary|multi>
geographic_scope: <global|regional|local> — <detail>
evidence_type: <consensus|review|primary-research|taxonomy|model>
confidence: <high|medium|low>
last_reviewed: 2026-11-30
sources: <author-year citations or "see References section">
---
```

## 3. Document structure

- Open with a 1–3 sentence definition/scope statement.
- Use `##` headings for major sections, `###` for subsections. Headings must be informative (a reader scanning headings should know the content).
- Define technical terms on first use; link related concepts by name (e.g. see `rubisco.md`, `stomatal_development.md`).
- Use tables for comparisons, lists for enumerations, and **bold** for key terms.
- Include a `## References` section at the end listing real, verifiable sources (textbooks, reviews, floras, databases). Never fabricate DOIs or page numbers. Book citations: Author, *Title*, Edition, Publisher, Year.

## 4. Scientific standards

- Write at the level of an advanced undergraduate / graduate textbook. Explain mechanisms, not just names.
- Prefer consensus science. Where genuine scientific disagreement exists, present both positions with evidence.
- Distinguish evidence levels explicitly for applied topics: "traditional use", "preclinical evidence", "clinical evidence" are NOT interchangeable.
- Mark uncertainty honestly: use phrases like "remains debated", "evidence is limited", "estimates vary".
- No fabricated species names, gene names, or statistics. If unsure of a precise figure, give the well-established approximation and say so.
- Taxonomic names: italicize genus and species (`*Arabidopsis thaliana*`). Include authorities for species profiles where standard (e.g. *Quercus robur* L.).

## 5. Length targets

- Standard topic document: **1,500–4,000 words**.
- Major syntheses (e.g. photosynthesis overview, plant evolution overview): **4,000–8,000 words**.
- Species profiles: **1,500–3,000 words**; family/genus profiles: **2,000–5,000 words**.
- Glossary entries: **150–600 words** each.

## 6. Content rules

- Do NOT pad. Every paragraph must carry information. No filler, no repetition, no "In this document we will…" scaffolding.
- Explain *how and why*, not just *what*. For mechanisms, give the causal chain.
- Every claim that could be disputed or is recently revised should carry a hedge or citation.
- Preserve distinctions the corpus spec demands: green plants (Viridiplantae) vs other photosynthetic organisms; true fungi vs oomycetes; taxonomy vs systematics; traditional use vs clinical evidence.
- Cross-reference other corpus documents inline by filename where useful.

## 7. What NOT to do

- No medical advice or dosing recommendations for medicinal plants — describe evidence levels only.
- No instructions for synthesizing toxins or dangerous compounds.
- No fabricated citations. If a specific source cannot be recalled reliably, cite the standard textbook or review instead.
- Do not duplicate content across files; if two topics overlap, cross-link instead.

## 8. Checklist before finishing a file

- [ ] Metadata header complete
- [ ] Headings informative and hierarchical
- [ ] Terms defined on first use
- [ ] References section present
- [ ] Word count within target range
- [ ] No fabricated names, citations, or statistics

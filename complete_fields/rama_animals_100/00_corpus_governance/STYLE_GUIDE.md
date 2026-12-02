---
title: "Animals Corpus — Authoring Style Guide"
corpus_id: animals
corpus_path: complete_fields/rama_animals_100/00_corpus_governance/STYLE_GUIDE.md
document_type: methodology
last_reviewed: 2026-11-30
---
# Animals Corpus — Authoring Style Guide

Every contributor (human or agent) MUST follow this guide so the corpus stays consistent, retrievable, and scientifically honest.

## 1. File format

- All documents are Markdown (`.md`), UTF-8, one topic per file.
- File names: `snake_case.md`, descriptive of the topic (e.g. `echolocation_in_bats.md`, `countercurrent_heat_exchange.md`).
- Place each file in the folder that matches its domain (see `README.md` for the map). Create useful subdomain folders inside owned domains when needed; do NOT invent new top-level folders.
- For structured records, still use Markdown tables or YAML-like blocks inside `.md` files unless a corpus-specific database format is explicitly assigned.

## 2. Required header block

Every document begins with a metadata header in `key: value` form:

```text
---
title: <Human-readable title>
corpus_id: animals
domain: <NN_domain_name>
subdomain: <folder name>
topic: <short-topic-slug>
document_type: <foundations|taxonomy|profile|mechanism|comparative|review|dataset|methodology|glossary|record>
biological_scale: <molecular|cellular|organismal|population|community|ecosystem|planetary|multi>
geographic_scope: <global|regional|local> — <detail>
evidence_type: <consensus|review|primary-research|taxonomy|model|mixed>
confidence: <high|medium|low>
last_reviewed: 2026-11-30
sources: <author-year citations or "see References section">
---
```

Additional fields may be added when relevant:

```text
taxon_ids: <accepted scientific names or stable identifiers>
accepted_names: <names>
synonyms: <names>
taxonomic_rank: <species|genus|family|order|class|phylum|clade>
anatomical_system: <system>
behaviour_category: <category>
habitat: <habitat>
time_period: <geological or observation period>
```

## 3. Document structure

- Open with a 1–3 sentence definition/scope statement.
- Use `##` headings for major sections and `###` for subsections. Headings must be informative.
- Define technical terms on first use; cross-link related concepts by filename where useful.
- Use tables for comparisons and lists for enumerations.
- Include `## References` at the end listing real, verifiable sources.
- For species profiles, use the universal profile structure summarized in `28_species_profiles/UNIVERSAL_PROFILE_TEMPLATE.md` if present; otherwise follow the structure assigned by the worker brief.

## 4. Scientific standards

- Write at the level of an advanced undergraduate / graduate textbook. Explain mechanisms, not just names.
- Prefer consensus science. Where genuine disagreement exists, present competing hypotheses with evidence.
- Distinguish direct observation, field inference, experimental evidence, fossil evidence, genetic evidence, model output, and expert synthesis.
- Do not assume all animals have muscles, nerves, organs, bilateral symmetry, vertebrae, or vertebrate-style adaptive immunity.
- Do not project human mental states onto animals without evidence. Describe cognition, emotion, sentience, and consciousness using calibrated scientific language.
- Mark uncertainty honestly: use “remains debated”, “evidence is limited”, “estimates vary”, “unknown”, “unverified”.
- No fabricated species names, gene names, population figures, dates, citations, or DOIs.
- If a precise figure is uncertain, give the well-established approximation and state uncertainty.

## 5. Length targets

- Standard topic document: **1,500–4,000 words**.
- Major syntheses: **4,000–8,000 words**.
- Phylum/class/order profiles: **2,500–6,000 words**.
- Family profiles: **2,000–5,000 words**.
- Genus profiles: **1,500–4,000 words**.
- Species profiles: **1,500–3,500 words**.
- Glossary entries: **150–600 words**.
- Structured records: as complete as the schema requires; do not pad.

## 6. Content rules

- Do NOT pad. Every paragraph must carry information.
- Explain *how and why*, not just *what*.
- Every disputed or recently revised claim should carry a hedge or citation.
- Preserve important distinctions: venomous vs poisonous; invertebrate as non-monophyletic descriptive grouping; taxonomy vs systematics; observation vs interpretation; local records vs global ranges; endangered status assessment dates.
- Cross-reference other corpus documents inline by filename where useful.
- Population estimates and conservation statuses must retain date, method, geographic scope, and uncertainty.

## 7. What NOT to do

- No veterinary diagnosis or treatment protocols presented as general advice.
- No instructions for illegal wildlife trade, poaching, cruelty, or evading conservation law.
- No fabricated citations or invented sources.
- No unsupported claims that a species is intelligent, emotional, conscious, or sentient beyond evidence.
- Do not duplicate large blocks across files; cross-link instead.

## 8. Checklist before finishing a file

- [ ] Metadata header complete
- [ ] Headings informative and hierarchical
- [ ] Terms defined on first use
- [ ] Evidence level and uncertainty clear
- [ ] References section present
- [ ] Word count within target range
- [ ] No fabricated names, citations, statistics, or taxonomic claims
- [ ] File placed in the correct domain folder

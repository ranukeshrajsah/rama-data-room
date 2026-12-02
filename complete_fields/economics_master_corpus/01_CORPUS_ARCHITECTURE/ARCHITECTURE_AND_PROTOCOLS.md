---
title: "Economics Master Corpus — Architecture & Research Protocols"
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/01_CORPUS_ARCHITECTURE/ARCHITECTURE_AND_PROTOCOLS.md
document_type: document
last_reviewed: 2026-11-24
---
# Economics Master Corpus — Architecture & Research Protocols

## Purpose
A persistent, structured knowledge corpus covering the whole of economics: theory, mathematics, econometrics, economic history, institutions, empirical data, policy, and frontier research. Usable as a reading library and as machine-readable knowledge infrastructure.

## Directory map
- `00_MASTER_INDEX/` — master index, domain registry, reading paths.
- `01_CORPUS_ARCHITECTURE/` — this file, schemas, conventions.
- `02`–`25` — the 25 departments (one dir per department group; domains mapped below).
- `26_EQUATIONS_AND_MODELS/` — searchable archive of equations, models, theorems (one file per model family + `INDEX.md`).
- `27_ECONOMIC_INDICATORS/` — indicator database (`indicators.csv` + per-domain `.md` notes).
- `28_COUNTRY_DATABASE/` — country dossiers (`<iso3>_<name>.md`); `nepal.md` is the dedicated dossier.
- `29_HISTORICAL_CASE_STUDIES/` — case-study library.
- `30_ECONOMIC_DICTIONARY/` — `dictionary.csv` + thematic `.md` files.
- `31_ECONOMISTS_AND_THINKERS/` — people database (`economists.csv` + profiles).
- `32_INSTITUTIONS/` — institutions database.
- `33_ACADEMIC_LITERATURE/` — bibliographies by domain.
- `34_POLICY_ARCHIVE/` — policy instrument dossiers.
- `35_MARKET_AND_INDUSTRY_ARCHIVE/`, `36_FINANCIAL_SYSTEM_ARCHIVE/` — sectoral archives.
- `37_KNOWLEDGE_GRAPH/` — `entities.jsonl`, `relations.jsonl`, schema docs.
- `38_INTERDISCIPLINARY_STUDIES/` — cross-discipline integration notes.
- `39_RESEARCH_GAPS/` — unresolved questions, missing data, controversies.
- `40_QUALITY_AUDITS/` — audit reports.
- `41_PROGRESS_REGISTRY/` — `PROGRESS_REGISTRY.md` (authoritative status).
- `42_VERSION_HISTORY/` — changelog.

![Supply–demand equilibrium (linear)](assets/supply_demand.png) <!-- asset:economics_master_corpus-supply_demand.png -->





## File conventions
- Treatises: `NNN_slug.md` (NNN = domain number 1–245). One file per domain minimum; larger domains may split into `NNN_slug_part2.md` etc.
- Every file begins with a header block:
  ```
  ---
  domain_id: NNN
  title: ...
  department: ...
  status: DRAFT COMPLETE | RESEARCH VERIFIED | AUDITED
  agent: <agent-name>
  date: 2026-11-24
  ---
  ```
- CSV files: header row, UTF-8, one record per line.
- JSONL: one JSON object per line.

## Treatise structure (condensed 20-section mandate)
Each treatise must cover, in order or clearly labeled sections:
1. Definition, scope, boundaries · 2. Historical origins · 3. Core concepts & terminology · 4. Philosophical/methodological foundations · 5. Mathematical & statistical foundations · 6. Core principles · 7. Foundational theories · 8. Advanced/contemporary developments · 9. Models, assumptions, frameworks · 10. Formal derivations (where applicable) · 11. Empirical evidence · 12. Research methods & measurement · 13. Historical case studies · 14. Contemporary applications · 15. Institutions, policies, real-world systems · 16. Competing schools & disagreements · 17. Limitations, criticisms, open problems · 18. Interdisciplinary connections · 19. Future research · 20. Synthesis.
Target depth: 3,000–8,000 words per domain file (substantial but feasible). Quality over padding.

![Demographic transition: birth vs death rate vs development](assets/demographic.png) <!-- asset:economics_master_corpus-demographic.png -->

## Scientific integrity rules (mandatory)
- NEVER fabricate citations, statistics, papers, DOIs, URLs, or data. If unsure of a figure, say "approximately", give a year/range, or omit.
- Every model states its assumptions. Every empirical claim names its source type (e.g., "World Bank WDI", "FRED", "BLS") and period.
- Distinguish established results / mainstream interpretation / heterodox views / speculation.
- Correlation ≠ causation; label causal claims only with identification strategy.
- Treat all schools (neoclassical, Keynesian, Austrian, Marxian, institutional, behavioral, ecological, MMT, feminist, etc.) fairly and seriously.
- Pluralism: no single school monopolizes the corpus.

## Status labels
NOT STARTED → IN PROGRESS → DRAFT COMPLETE → RESEARCH VERIFIED → INTEGRATED → AUDITED → COMPLETE.
Nothing is COMPLETE without audit. Registry in `41_PROGRESS_REGISTRY/PROGRESS_REGISTRY.md`.

## Verification protocol
- Researchers never solely verify their own key claims.
- Wave-7 agents audit: math correctness, citation validity, internal consistency, coverage gaps.

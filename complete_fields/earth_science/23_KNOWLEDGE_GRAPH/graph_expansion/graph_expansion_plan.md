---
title: "Earth Sciences Knowledge Graph — Expansion Plan"
document_type: knowledge_graph_expansion_plan
version: "1.0"
date: 2026-11-24
authoring_agent: AG-W3J
status: proposal
language: en
corpus_id: earth_science
corpus_path: complete_fields/earth_science/23_KNOWLEDGE_GRAPH/graph_expansion/graph_expansion_plan.md
last_reviewed: 2026-11-24
---

# Earth Sciences Knowledge Graph — Expansion Plan





## 1. Executive summary

This document describes a practical, staged plan to expand the Earth
Sciences Knowledge Graph (ESKG) from its current baseline of **1,183
entities and 1,670 relationships** (as recorded in
`23_KNOWLEDGE_GRAPH/graph_metadata.json`, version 1.0.0, authored by
AG-22 on 2026-11-24) to a target of **10,000+ entities and ~15,000+
relationships**, while preserving the graph's existing schema, predicate
vocabulary, provenance model, and confidence conventions.

The expansion is driven by three complementary supply sources:

1. **Structured reference databases** already present in
   `20_REFERENCE_DATABASES/` — 25 JSONL files covering minerals, rocks,
   elements/isotopes, faults, earthquakes, aquifers, glaciers, rivers,
   volcanoes, ocean currents, instruments, equations, models, datasets,
   soils, and tectonic plates. Roughly 2,500–3,500 entities can be
   imported from these with near-zero extraction risk.
2. **Treatise mining** — the corpus itself (directories `00_*` through
   `26_*`) contains tens of thousands of curated paragraphs, tables, and
   glossary entries. Rule-based and LLM-assisted extraction over these
   files yields new concepts, processes, hazards, formations, and methods.
3. **Programmatic generation** — systematically enumerating mineral
   species (from the expanded `minerals_extended` supplement), chemical
   elements/isotopes, stratigraphic units, and named features referenced
   in the regional-science sections.

The plan is organized into ten workstreams: baseline audit, ontology
gaps, sourcing, extraction pipeline, relationship inference, confidence
and provenance, deduplication, versioning, tooling, and quality
assurance, followed by an effort estimate.

## 2. Current state baseline

### 2.1 Inventory

| Metric | Value |
|---|---|
| Entities | 1,183 |
| Relationships | 1,670 |
| Entity types (13) | discipline 41, concept 531, mineral 83, rock 67, element 76, isotope 37, process 130, location 107, hazard 21, instrument 47, equation 16, model 14, theory 13 |
| Predicates (17) | COMPOSED_OF 420, FORMED_BY 120, OCCURS_IN 236, INFLUENCES 169, APPLIED_IN 180, PART_OF 147, MEASURED_BY 77, ASSICATED_WITH→ASSOCIATED_WITH 67, AFFECTS 46, EXPLAINS 43, PRECEDES 40, CAUSED_BY 31, REQUIRES 27, MODELED_BY 19, TRANSFORMS_INTO 18, EVIDENCED_BY 16, INTERACTS_WITH 1, DERIVED_FROM 12, FOLLOWS 1 |
| Entity confidence | high 1,178, medium 5 |
| Relationship confidence | high 1,326, medium 318, low 26 |

### 2.2 Structural observations

- **Imbalance between entity types.** `concept` (531, 45%) and
  `process` (130) dominate, while `hazard` (21), `equation` (16),
  `model` (14), and `theory` (13) are severely under-populated relative
  to the depth of corpus coverage in `13_NATURAL_HAZARDS`,
  `16_MATHEMATICS_AND_COMPUTATION`, `22_RESEARCH_FRONTIERS`, and
  `01_FOUNDATIONS`. A healthy KG at 10k+ scale should hold roughly
  10–15% of entities in each of these under-served types.
- **Mineral coverage is thin.** 83 minerals in the KG versus 96 rows in
  `minerals.jsonl` and ~300–500 additional species in the new
  `minerals_expanded.md` supplement. Mineral–rock–element connectivity
  is the single highest-leverage gap.
- **Long-tail locations.** 107 `location` entities cover flagship
  features but omit the thousands of named formations, basins, provinces,
  and study sites catalogued in `18_REGIONAL_EARTH_SCIENCE`.
- **Predicate skew.** `COMPOSED_OF`/`FORMED_BY`/`OCCURS_IN` cover
  material relationships well, but temporal (`PRECEDES`/`FOLLOWS` —
  only 41 combined), causal (`CAUSED_BY` — 31), and quantitative
  (`MEASURED_BY` — 77) edges are thin. Stratigraphic and geochronologic
  expansion will naturally rebalance this.
- **Near-zero INTERACTS_WITH/FOLLOWS usage** suggests two predicates may
  be redundant or under-applied; the ontology review (§4) should decide
  whether to deprecate or enrich them.
- **One unverified entity** and 26 low-confidence relationships exist;
  these are flagged for first-pass review rather than carried forward
  blindly (§8).

### 2.3 File formats

- `entities.jsonl`: one JSON object per line with `id`, `type`, `name`,
  `attributes{}`, `provenance`, `confidence`, `verification_status`.
- `relationships.jsonl`: `subject`, `predicate`, `object`, `provenance`,
  `confidence`.
- `ontology.json`: human-readable type/predicate dictionary (schema of
  record, version 1.0.0).
- `graph_metadata.json`: aggregate counts, type/predicate histograms,
  confidence distributions, file list. Must be regenerated after every
  import batch.

## 3. Expansion goals and targets

| Dimension | Current (v1.0.0) | Target (v2.0.0) |
|---|---|---|
| Total entities | 1,183 | 10,500–12,000 |
| Total relationships | 1,670 | 16,000–20,000 |
| Minerals | 83 | ~450–550 |
| Rocks | 67 | ~180–220 |
| Elements / isotopes | 113 | ~120 / ~80 |
| Processes | 130 | ~400 |
| Hazards | 21 | ~80 |
| Locations / formations | 107 | ~800–1,200 |
| Instruments / models | 47 / 14 | ~120 / ~60 |
| Equations | 16 | ~60–80 |
| Concepts | 531 | ~3,000–4,000 |
| Theories | 13 | ~60–80 |

The 10k milestone is reachable entirely from in-corpus material plus the
reference DBs; no external data licensing is required.

## 4. Ontology review and versioning

Before bulk ingestion, bump the ontology to **v1.1.0** with these
decisions:

1. **New entity types (proposed):**
   - `formation` — named stratigraphic units (distinct from generic
     `location`; formations have age, lithology, and region attributes).
   - `mineral_species` is *not* needed — keep `mineral` but adopt IMA
     naming where feasible (e.g., "Titanite (Sphene)" → canonical name +
     alias field).
   - `dataset` — rows in `datasets.jsonl` that are not instruments.
   - `soil_order`/`soil_type` — if the soils workstream (AG for
     `20_REFERENCE_DATABASES/soils.jsonl`) is activated.
   - `fault`, `earthquake_event_class`, `aquifer`, `glacier`,
     `river_system`, `ocean_current`, `volcano`, `tectonic_plate` —
     one type per reference DB keeps queries trivial. Alternatively a
     single `geospatial_feature` type with a `subtype` attribute;
     **decision needed** (§10, open questions).
2. **New predicates (proposed):**
   - `HOSTS` (mineral deposit / ore body hosts mineral).
   - `CONTAINS_DEPOSIT` — probably redundant with `OCCURS_IN`; prefer
     `OCCURS_IN` with typed attributes.
   - `DATED_BY` (rock/fossil/event dated by method/element).
   - `CONSTRAINS` (instrument/model constrains a concept).
   - `SUPERSEDES` (theory/model versioning).
   - `VARIETY_OF` (gem variety → mineral species; e.g., emerald →
     beryl) — critical for the gem-mineral supplement.
   - `ECONOMICALLY_USED_FOR` or reuse `APPLIED_IN` with
     `attributes.use_domain` — prefer extending attributes over new
     predicates.
3. **Alias handling.** Many minerals have synonyms (sphene/titanite,
   plagioclase series members, gem varieties). Add `aliases: []` to the
   entity schema and a `canonical_id` for merged duplicates.
4. **Backwards compatibility.** All new types/predicates are additive;
   existing v1.0.0 rows remain valid. Record changes in
   `ontology.json` `changelog`.

## 5. Workstream A — Structured reference import (low risk, ~2,800 entities)

Every `20_REFERENCE_DATABASES/*.jsonl` file maps cleanly onto entity
types. Proposed mapping:

| Source file | Target type | Est. entities | Notes |
|---|---|---|---|
| minerals.jsonl (96) | mineral | 96 | Merge with existing 83 by name; ~60 overlap |
| minerals_extended/minerals_expanded.md | mineral | 300–450 | Parse tables → JSONL via script (§6.3) |
| rocks.jsonl | rock | ~80–120 | Merge with 67 existing |
| elements_and_isotopes.jsonl | element / isotope | ~76 / ~37 | Already partially in KG; dedupe |
| faults.jsonl | fault (new type) or location | ~100–300 | Recommend new `fault` type |
| earthquakes.jsonl | hazard or earthquake_event_class | ~50–200 | Depends on whether rows are events or classes |
| aquifers.jsonl | aquifer or location | ~40–80 | |
| glaciers.jsonl | location / glacier | ~60–100 | |
| rivers.jsonl | location / river_system | ~100–200 | |
| volcanoes.jsonl | hazard / volcano | ~40–80 | |
| ocean_currents.jsonl | ocean_current or concept | ~30–60 | |
| tectonic_plates.jsonl | location / plate | ~20–50 | |
| instruments.jsonl | instrument | ~80–120 | Merge with 47 |
| equations.jsonl | equation | ~60–100 | Merge with 16 |
| models.jsonl | model | ~40–80 | Merge with 14 |
| datasets.jsonl | dataset (new) | ~50–150 | |
| soils.jsonl | soil_type (new) | ~20–40 | If present |

**Merge rule:** import by `id` where the JSONL `id` is stable; otherwise
generate `min_<slug>` / `rock_<slug>` / etc. When an imported entity
matches an existing KG entity by normalized name, do **not** create a
duplicate — instead (a) attach the source record's attributes under
`attributes.sources[<file>]`, and (b) emit `EVIDENCED_BY`-style
provenance edges where the predicate set supports it.

## 6. Workstream B — Corpus extraction pipeline

### 6.1 Corpus inventory

The treatise tree (`00_`–`26_`) contains the primary textual source.
Each section directory holds Markdown treatises; the count of .md files
should be enumerated at kickoff (`find . -name '*.md' | wc -l` —
estimated several hundred files, several million words). Extraction
proceeds per-file with a manifest recording file path, section, and
processing status.

### 6.2 Extraction targets by section

| Section | Primary new entity types | Secondary |
|---|---|---|
| 00_MASTER_CONTROL | discipline, concept (methodology) | — |
| 01_FOUNDATIONS | theory, concept, equation | discipline |
| 02_GEOLOGY | formation, process, rock, mineral | location |
| 03_GEOPHYSICS | instrument, model, equation, process | hazard |
| 04_GEOCHEMISTRY | element, isotope, process, mineral | equation |
| 05_GEOMORPHOLOGY | process, concept, location | hazard |
| 06_HYDROLOGY | process, aquifer, river_system | hazard |
| 07_OCEANOGRAPHY | ocean_current, process, instrument | location |
| 08_ATMOSPHERE_AND_CLIMATE | climate_index, process, model | hazard |
| 09_CRYOSPHERE | glacier, process, hazard | location |
| 10_SOIL_AND_BIOGEOCHEMISTRY | soil_type, process, element | location |
| 11_PALEONTOLOGY | concept (fossil taxa → new type?), process | location |
| 12_ENVIRONMENTAL_EARTH_SCIENCE | hazard, process, concept | location |
| 13_NATURAL_HAZARDS | hazard, process, location | instrument |
| 14_GEODESY_AND_GEOSPATIAL | instrument, model, dataset | concept |
| 15_RESOURCES_AND_APPLIED_GEOSCIENCE | mineral, rock, process, location (deposits) | hazard |
| 16_MATHEMATICS_AND_COMPUTATION | equation, model, instrument | concept |
| 17_PLANETARY_AND_EARLY_EARTH | process, location (planetary bodies), concept | — |
| 18_REGIONAL_EARTH_SCIENCE | location, formation, process | — |
| 19_METHODS_AND_INSTRUMENTS | instrument, method (→ concept or new type) | — |
| 20_REFERENCE_DATABASES | all DB types (§5) | — |
| 21_CASE_STUDIES | location, hazard, process (event instances) | — |
| 22_RESEARCH_FRONTIERS | theory, concept, model | — |
| 23_KNOWLEDGE_GRAPH | meta only | — |
| 24_BIBLIOGRAPHY | citation records (→ new `reference` type, optional) | — |
| 25_QUALITY_ASSURANCE | QA metadata | — |
| 26_FINAL_SYNTHESIS | cross-links, INFLUENCES edges | — |

### 6.3 Extraction tooling (concrete)

Two complementary extractors:

**(a) Deterministic glossary/term extractor (`kg_extract_terms.py`).**
Scans Markdown for recurring structural patterns: `**Term**`,
`### Term`, glossary-table rows, infoboxes, "Key concepts" lists. Emits
candidate entities with `candidate_confidence` and the exact source
span. Handles ~60–70% of volume at near-zero cost.

**(b) LLM-assisted extractor (`kg_extract_llm.py`).** For each treatise,
prompt a local model (the repo already runs a runtime daemon with
GGUF models; e.g., the verified
`default_model/LFM2.5-1.2B-Instruct-QAD-Q4_0.gguf`, or a stronger
instruction model if available) with a fixed JSON-schema prompt:
extract entities `{name, type_guess, attributes, source_sentence}` and
relationship triples `{subject, predicate, object, evidence_sentence}`.
Batch per-file, JSON-mode output, retry once on parse failure, log
failures to `extraction_failures.jsonl`.

**Schema-constrained output.** Both extractors emit the same candidate
JSONL schema:

```json
{
  "candidate_id": "cand_<sha1>",
  "kind": "entity" | "relationship",
  "entity_type": "mineral|rock|process|...",
  "name": "...",
  "attributes": {},
  "evidence": {"file": "02_GEOLOGY/x.md", "line_start": 0, "line_end": 0, "span": "..."},
  "extractor": "rules|llm:<model>@<ver>",
  "candidate_confidence": 0.0
}
```

### 6.4 Relationship inference rules

After entity resolution (§7), generate relationships from three
channels:

1. **Explicit textual triples** — "X is composed of Y", "X forms in Y",
   "X causes Y" patterns captured by the LLM extractor, validated
   against `ontology.json` predicate definitions.
2. **Structural derivation** (deterministic, high precision):
   - Mineral → rock: if a rock's attribute lists minerals
     (`COMPOSED_OF` rock→mineral) or a mineral's occurrence lists rocks
     (inverse `OCCURS_IN`).
   - Element → mineral/rock: from chemical formulas parsed in
     `minerals.jsonl`/`minerals_expanded` (`COMPOSED_OF` mineral→element
     for each element in formula; oxides expanded to element+oxygen).
   - Gem variety → species: `VARIETY_OF` edges (emerald→beryl,
     amethyst→quartz, etc.) from a curated variety table.
   - Stratigraphic `PRECEDES`/`FOLLOWS` chains from formation age
     attributes once formations are ingested.
   - Instrument → measurement target: `MEASURED_BY` from instrument
     records' `measures` attributes.
   - Equation → domain: `PART_OF`/`APPLIED_IN` from the equations DB.
   - Hazard → process/location: `CAUSED_BY` hazard→process,
     `OCCURS_IN` hazard→region from hazard records.
3. **Co-occurrence inference** (medium confidence, flagged for review):
   entities co-mentioned in the same treatise section or table get
   `ASSOCIATED_WITH` at `confidence: medium` only — never auto-promote.

### 6.5 Confidence scoring model

Adopt a 0–1 numeric score internally, mapped to the existing
`high|medium|low` labels:

| Source | Score | Label |
|---|---|---|
| Curated DB import (minerals/rocks/elements JSONL) | 0.9–1.0 | high |
| Deterministic structural derivation (formula parsing) | 0.85–0.95 | high |
| Explicit LLM triple with verbatim evidence quote | 0.6–0.8 | medium |
| LLM triple without locatable evidence | 0.4–0.6 | medium/low |
| Co-occurrence inference | 0.3–0.5 | low/medium |
| Human-reviewed | set manually | high |

An entity inherits the **minimum** confidence of its supporting
evidence; relationships likewise. Store the numeric score in
`attributes.confidence_score` while keeping the label field for
backward compatibility.

## 7. Deduplication and entity resolution

1. **Normalization.** Lowercase, strip parentheticals, unify
   whitespace/hyphens, map known synonyms via an `aliases` table
   (sphene→titanite, plagioclase-series handling, K-feldspar group).
2. **Blocking.** Group candidates by (normalized name), then by
   (first token + type) for fuzzy matches; compute Jaro-Winkler or
   token-set similarity for near-misses.
3. **Merge policy.** Exact normalized-name match → merge attributes,
   union provenance. Fuzzy match (>0.9 similarity) → merge with
   `canonical_id` pointer and record alias. 0.75–0.9 → flag for human
   review queue. <0.75 → keep separate.
4. **ID scheme.** Keep `<type>_<slug>` IDs; on merge, the earliest/
   canonical ID survives and losers become aliases — relationships are
   rewritten to the canonical ID.
5. **Review queue.** Emit `kg_review_queue.jsonl` for all fuzzy merges
   and low-confidence triples; a reviewer signs off per row.

## 8. Quality assurance workflow

Per-batch QA gate before merging into `entities.jsonl`:

1. **Schema validation** — every record conforms to the entity/
   relationship JSONL schema; every predicate exists in `ontology.json`.
2. **Referential integrity** — no dangling subject/object IDs (or
   auto-create stub entities flagged `verification_status: unverified`).
3. **Duplicate scan** — run the dedup blocking pass on the batch.
4. **Spot audit** — sample 5% of medium/low-confidence records; verify
   evidence spans resolve to real file lines.
5. **Statistical sanity** — type/predicate histograms must stay within
   planned proportions; alert if any type exceeds 2× its target share.
6. **Regression check** — v1.0.0 entities are immutable: the importer
   may add attributes but never deletes or renames existing rows
   (except canonical-ID merges documented in the changelog).

A `25_QUALITY_ASSURANCE` report is generated per release with counts,
rejection rates, and reviewer sign-off.

## 9. Provenance and versioning

- **Provenance strings** continue the `AG-XX` convention; new imports
  use `AG-W3J` (this authoring agent) or the executing agent's ID.
- **Per-record provenance** additionally stores `source_file` +
  `line_span` inside `attributes.provenance_detail` for extracted
  records, so every claim is auditable back to corpus text.
- **Graph versioning:** `graph_metadata.json` version bumps minor per
  batch (v1.1, v1.2…) and major at milestone releases (v2.0.0 at
  10k+). Each release writes `23_KNOWLEDGE_GRAPH/releases/vX.Y.Z/`
  snapshots of the four core files plus a `CHANGELOG.md` diff summary
  (entities added/merged/removed, predicate deltas).
- **Reproducibility:** importer scripts are deterministic given the same
  inputs; LLM extraction logs model name/version/temperature/seed so a
  batch can be regenerated.

## 10. Tooling recommendations

| Layer | Recommendation | Rationale |
|---|---|---|
| Language | Python 3.14 (`/opt/anaconda3/bin/python3`) | Already canonical; stdlib `json` suffices |
| Core scripts | `tools/kg_import_dbs.py`, `tools/kg_extract_terms.py`, `tools/kg_extract_llm.py`, `tools/kg_resolve_entities.py`, `tools/kg_infer_relationships.py`, `tools/kg_validate.py`, `tools/kg_stats.py` | One responsibility each; all read/write JSONL |
| In-memory graph | **NetworkX** (pure Python, in anaconda env) | Fast prototyping, centrality/community detection, path queries; serialize to JSON |
| Persistent graph (optional) | **Neo4j Community** via `neo4j` driver, or **RDF/OWL export** via `rdflib` | RDF export enables SPARQL and interop; OWL/TTL can express the ontology formally. Recommend deferring Neo4j until >50k edges or concurrent writes are needed |
| LLM extraction | Local GGUF via existing `runtime/rama-runtime.sock` daemon; schema-constrained JSON prompting | No external API dependency; corpus stays on-prem |
| Fuzzy matching | `rapidfuzz` (pip-installable) or stdlib `difflib` | Blocking + similarity for dedup |
| Tables → JSONL | `pandas.read_csv`/`tabulate` or hand-rolled Markdown-table parser for `minerals_expanded.md` | The minerals supplement is pipe-table format |
| Validation | `jsonschema` + custom referential-integrity checker | |
| Visualization (optional) | `pyvis`/`vis-network` for HTML exports of subgraphs | Useful for QA spot-checks |

## 11. Estimated effort

Assuming one agent-session of focused work per workstream (human
equivalent ~2–4 days each for tooling + review):

| Workstream | Effort | Yield |
|---|---|---|
| Ontology v1.1 review + alias tables | 0.5 session | enables everything |
| A. Reference DB import + minerals_expanded parse | 1 session | ~2,800 entities, ~4,000 rels |
| B1. Deterministic term extractor + run over corpus | 1 session | ~2,000–3,500 candidates |
| B2. LLM extraction over top-priority sections (02,03,04,13,15,18) | 2–3 sessions | ~2,000–4,000 entities + triples |
| Relationship inference rules + structural derivation | 1 session | ~3,000–5,000 rels |
| Dedup/resolution + review queue triage | 1–2 sessions | merges ~10–15% of candidates |
| QA pipeline + stats + release v2.0.0 | 0.5–1 session | gate pass |
| **Total to 10k+** | **~8–11 sessions** | 10.5k–12k entities, 16k–20k rels |

Phased delivery: **v1.5.0** after Workstream A (~4k entities), **v1.8.0**
after deterministic extraction (~7k), **v2.0.0** after LLM pass +
QA (~10.5k+).

## 12. Risks and mitigations

- **LLM hallucination in triples** → require verbatim evidence spans;
  auto-reject triples whose evidence quote cannot be located in the
  cited file; cap auto-accept at medium confidence.
- **Name collisions** (e.g., "Spring" as location vs. concept) → type-
  aware blocking; ambiguous names get disambiguation suffixes or
  `attributes.disambiguation`.
- **Schema drift** → all additions go through `ontology.json` v1.1
  review before import; CI-style validator rejects unknown predicates.
- **JSONL corruption at scale** → atomic writes (write temp + rename),
  per-batch checksums, git-versioned snapshots.
- **Runaway entity inflation** → per-type targets in §3 act as quotas;
  extraction stops flagging a type once 110% of target is reached and
  routes remainder to review queue.

## 13. Open questions for reviewers

1. Should stratigraphic formations be a new `formation` type or stay
   `location` with a `kind` attribute?
2. Are earthquake/volcano/fault rows in the DBs events or classes —
   does the KG want both (event instances at low confidence vs.
   classes at high)?
3. Should `24_BIBLIOGRAPHY` citations become `reference` entities, or
   remain outside the graph?
4. Is `INTERACTS_WITH`/`FOLLOWS` worth keeping given near-zero usage?
5. RDF/OWL export: required for v2.0.0 or deferred to v3.0?

## 14. Detailed pipeline specification

This section gives implementers enough detail to build the tooling
without further design decisions.

### 14.1 Script inventory and responsibilities

```
tools/
  kg_common.py            # JSONL IO, slugify, normalization, ID alloc
  kg_import_dbs.py        # §5 reference-DB importer
  kg_parse_minerals_md.py # Markdown-table parser for minerals_expanded.md
  kg_extract_terms.py     # deterministic glossary/term extractor
  kg_extract_llm.py       # LLM-assisted triple extractor (daemon-backed)
  kg_resolve_entities.py  # blocking + fuzzy match + merge engine
  kg_infer_relationships.py # §6.4 rules engine
  kg_validate.py          # schema + referential-integrity checker
  kg_stats.py             # histogram regeneration → graph_metadata.json
  kg_release.py           # snapshot + changelog writer
```

All scripts share `kg_common.py` helpers: `normalize_name()`,
`slugify()`, `make_id(type, name)`, `read_jsonl()`, `write_jsonl_atomic()`
(temp file + `os.replace`), `sha1_span(file, start, end)` for evidence
hashing.

### 14.2 Importer pseudocode (`kg_import_dbs.py`)

```
for each source file in 20_REFERENCE_DATABASES/*.jsonl (+ minerals_expanded parse):
    record = parse_row(row)
    target_type = TYPE_MAP[source_file]          # §5 table
    canon = entity_index.lookup(normalize(record.name))
    if canon exists:
        merge_attributes(canon, record)           # sources[file] += record
        emit_provenance_edge(canon, record)       # EVIDENCED_BY-style
    else:
        ent = build_entity(target_type, record, provenance="AG-W3J")
        stage_for_validation(ent)
flush staged entities → validation gate (§8) → append to entities.jsonl
regenerate relationships for derived edges (formula → COMPOSED_OF, etc.)
```

### 14.3 LLM extraction prompt contract

The extractor sends each treatise (chunked at ~6k tokens with 500-token
overlap) to the daemon with a system prompt fixing the output schema:

```
You extract Earth-science knowledge triples from the provided text.
Return ONLY a JSON array. Each item:
{"kind":"entity"|"relationship",
 "name"?: string, "entity_type"?: one of <ontology types>,
 "subject"?: string, "predicate"?: one of <ontology predicates>,
 "object"?: string,
 "attributes"?: object,
 "evidence"?: {"span": verbatim substring of input}}
Rules: only extract what the text states; never invent names, dates, or
numbers; prefer specific named entities over generic concepts; if unsure
of type, use "concept" and set attributes.type_guess.
```

Decoding: JSON-mode, temperature 0.1, one retry with "return valid JSON
only" on parse failure, `max_tokens` sized to expected output. Every
returned `evidence.span` is verified by substring search in the source
chunk; unmatched spans downgrade confidence by 0.2 and flag
`evidence_verified: false`.

### 14.4 Relationship inference engine (`kg_infer_relationships.py`)

Rules are declarative `(trigger, condition, emit)` triples evaluated
over the entity table:

| Rule | Trigger | Emits | Confidence |
|---|---|---|---|
| R1 | entity type=mineral with parsed formula | mineral → element `COMPOSED_OF` for each element in formula (oxides normalized to element+O) | high (0.9) |
| R2 | rock record lists `minerals` attribute | rock → mineral `COMPOSED_OF` | high (0.9) |
| R3 | mineral record lists `occurrence` rocks | mineral → rock `OCCURS_IN` (inverse) | medium (0.7) |
| R4 | gem variety table (§20 of supplement) | variety → species `VARIETY_OF` | high (0.9) |
| R5 | formation entities with `age` attributes | formation_i `PRECEDES` formation_j if age_i < age_j and same basin | medium (0.6) |
| R6 | instrument `measures` attribute | instrument → concept/quantity `MEASURED_BY` inverse | high (0.85) |
| R7 | equation record `domain` attribute | equation → discipline `PART_OF` | medium (0.7) |
| R8 | hazard record `caused_by_process`/`region` | hazard → process `CAUSED_BY`; hazard → location `OCCURS_IN` | high (0.85) |
| R9 | co-occurrence within one treatise section | pair → `ASSOCIATED_WITH` | low (0.4) |
| R10 | theory `superseded_by` attribute | theory_old → theory_new `SUPERSEDES` | high (0.9) |

Dedup of generated edges: key = `(subject, predicate, object)`;
conflicting confidences keep the max and union provenance.

### 14.5 Provenance detail schema

For extracted records, `attributes.provenance_detail` stores:

```json
{"source_file": "02_GEOLOGY/plate_tectonics.md",
 "line_start": 412, "line_end": 418,
 "evidence_sha1": "…",
 "extractor": "llm:LFM2.5-1.2B@q4_0",
 "extraction_date": "2026-11-24"}
```

For DB imports: `{"source_file": "20_REFERENCE_DATABASES/minerals.jsonl",
"row_index": 17, "source_url_or_doi": null}` — the JSONL files carry a
`source` field (e.g., "standard mineralogical references") which is
copied verbatim; **no citations are fabricated** — where a source field
is absent, `source_url_or_doi` stays null.

## 15. Worked examples

### 15.1 Example: importing a new mineral

Source row (from `minerals_expanded.md` parse):
`Pentlandite | (Fe,Ni)₉S₈ | c | 3.5–4 | 4.8–5.0 | bronze–yellow, met | …`

```json
{"id":"min_pentlandite","type":"mineral","name":"Pentlandite",
 "attributes":{"formula":"(Fe,Ni)9S8","crystal_system":"cubic",
   "hardness_mohs":"3.5-4","density_g_cm3":"4.8-5.0",
   "luster":"metallic","color":"bronze-yellow",
   "occurrence":"magmatic sulfide deposits (Norilsk)",
   "uses":"principal Ni ore",
   "sources":{"minerals_expanded.md":"§14a"}},
 "provenance":"AG-W3J","confidence":"high",
 "verification_status":"established"}
```

Generated edges (R1): `min_pentlandite COMPOSED_OF fe`,
`COMPOSED_OF ni`, `COMPOSED_OF s`; (R3 if rocks listed):
`occurs_in` edges to host rock entities.

### 15.2 Example: LLM-extracted relationship

Treatise text: *"Caldera collapse at Yellowstone was driven by
evacuation of the shallow magma chamber, producing the Lava Creek
tuff."*

Candidate triple: `caldera_collapse_event CAUSED_BY magma_chamber_evacuation`
with `evidence.span` = the verbatim sentence → confidence medium (0.7),
`verification_status: accepted`, staged for the review queue because
both endpoints are new `concept`/`process` entities.

### 15.3 Example: dedup decision

Candidates `min_sphene` (from `minerals.jsonl` row "Titanite (Sphene)")
and KG entity `titanite` — normalized names differ (`titanite (sphene)`
→ `titanite sphene`). Alias table maps `sphene → titanite`; merge keeps
id `titanite`, adds alias `sphene`, unions attributes, emits one
`EVIDENCED_BY` edge. Logged to `kg_merge_log.jsonl`.

## 16. Acceptance criteria and KPIs

A release passes QA only if all hold:

- [ ] `entities.jsonl` + `relationships.jsonl` validate against schema;
      zero dangling references (or explicitly stubbed `unverified`).
- [ ] Every predicate used exists in `ontology.json`; every entity type
      is declared.
- [ ] ≥95% of new entities have `confidence: high` OR are queued in the
      review backlog with `medium`/`low`.
- [ ] ≥90% of LLM-extracted relationships carry a verified
      `evidence_sha1` matching source text.
- [ ] No v1.0.0 entity ID was deleted or renamed without a documented
      canonical-merge entry in `CHANGELOG.md`.
- [ ] `graph_metadata.json` regenerated; counts match actual line counts
      (`wc -l` cross-check in CI).
- [ ] Mineral coverage ≥400 species; ≥15 of 17 predicates have ≥50
      uses each (fixes the INTERACTS_WITH/FOLLOWS skew or formally
      deprecates them).
- [ ] Review queue backlog <10% of pending candidates; reviewer
      sign-off recorded in `25_QUALITY_ASSURANCE/`.

KPIs tracked per release: entities/release, edges/release, merge rate,
rejection rate by extractor, mean evidence-verification rate,
type-distribution entropy (guard against concept-only inflation).

## 17. Milestone timeline (agent-session units)

| Milestone | Contents | Cumulative entities | Cumulative rels |
|---|---|---|---|
| M0 — ontology v1.1 + tooling skeleton | kg_common, validators, alias tables | 1,183 | 1,670 |
| M1 — DB import | §5 all JSONL + minerals_expanded parse | ~4,000 | ~5,700 |
| M2 — deterministic extraction | term extractor over all treatises + structural rules R1–R8 | ~7,000 | ~11,000 |
| M3 — LLM extraction (priority sections) | 02,03,04,05,06,07,12,13,15,18,21,22 | ~9,500 | ~14,500 |
| M4 — LLM extraction (remaining) + dedup triage | all sections; review queue | ~10,800 | ~17,000 |
| M5 — QA + release v2.0.0 | gates, stats, snapshots | ~11,000 | ~17,500 |

Buffer: +1 session for ontology disputes (§13 open questions) and +1
for re-extraction if evidence-verification rates fall below 85%.

## 18. Appendix — corpus file inventory (to be generated at kickoff)

The extraction manifest (`kg_manifest.jsonl`) should enumerate, per
file: path, section, word count, SHA-1, extraction status
(`pending|rules_done|llm_done|failed`), and candidate counts. Generate
with:

```
find 00_* 01_* … 26_* -name '*.md' -exec wc -w {} + > corpus_inventory.txt
```

Priority ordering for LLM passes (highest entity density first):
`02_GEOLOGY`, `15_RESOURCES_AND_APPLIED_GEOSCIENCE`,
`18_REGIONAL_EARTH_SCIENCE`, `13_NATURAL_HAZARDS`,
`04_GEOCHEMISTRY`, `03_GEOPHYSICS`, `21_CASE_STUDIES`,
`22_RESEARCH_FRONTIERS`, then remaining sections alphabetically.
Sections `23_KNOWLEDGE_GRAPH`, `25_QUALITY_ASSURANCE`, and `00_MASTER_CONTROL`
are meta — excluded from entity extraction except for methodology
concepts.

## 19. Appendix — glossary of pipeline terms

- **Candidate** — a proposed entity/relationship not yet merged.
- **Canonical ID** — surviving ID after a dedup merge.
- **Blocking** — cheap pre-filter grouping candidates likely to match.
- **Evidence span** — verbatim text substring supporting a claim.
- **Merge** — combining two entities into one canonical record.
- **Predicate** — relationship type (ontology vocabulary).
- **Provenance** — origin trail (agent ID + file + span).
- **Stub entity** — auto-created placeholder for a dangling reference,
  flagged `verification_status: unverified` until reviewed.
- **Verification status** — `established | accepted | debated |
  unverified` per v1.0.0 convention.

## 20. RDF/OWL export mapping (v2.x roadmap)

Although RDF export is deferred per §13 Q5, the entity/relationship
model is already close to RDF-friendly. The mapping should be designed
now so v2.0.0 records serialize cleanly later:

| JSONL field | RDF/OWL target |
|---|---|
| `id` | `owl:NamedIndividual` IRI `exkg:<type>/<slug>` |
| `type` | `rdf:type` → `exkg:<Type>` class |
| `name` | `rdfs:label` (+ `skos:altLabel` for aliases) |
| `attributes.*` | `exkg:<attr>` datatype/object properties |
| `predicate` | object property `exkg:<PREDICATE>` |
| `confidence` | `exkg:confidence` xsd:decimal |
| `verification_status` | `exkg:verificationStatus` enum |
| `provenance` | `exkg:provenance` → `prov:Activity`/`prov:Agent` |
| evidence span | `prov:hadPrimarySource`/`prov:value` |

Recommended namespace: `http://rama.local/ontology/earthsci#` (or an
institutional IRI if one is assigned). `ontology.json` should be
auto-convertible to OWL via `rdflib`/`owlrl`; a one-way export script
`kg_export_rdf.py` can then emit Turtle without touching JSONL. SKOS
alignment for `name`/`aliases` keeps the graph interoperable with
linked-open-data mineral catalogs (e.g., rruff, mindat exports) if
ingestion is ever desired.

## 21. Rollback, disaster recovery, and concurrency

- **Immutability of releases.** `releases/vX.Y.Z/` snapshots are
  read-only; a bad batch is rolled back by checking out the previous
  release directory, never by editing history.
- **Append-only staging.** Importers write to `staging/` JSONL files;
  promotion to canonical files happens only after the QA gate passes.
  A failed gate leaves canonical files untouched.
- **Atomic writes.** All writers use temp-file + `os.replace`; JSONL
  files end with a newline and carry no BOM.
- **Checksums.** `kg_release.py` writes `SHA256SUMS` per release;
  `kg_validate.py` verifies on load.
- **Concurrency.** Single-writer assumption holds while extraction is
  agent-driven; if parallel extractors ever run, shard by section
  directory and merge staging files deterministically by `candidate_id`.
- **Backup.** The whole `23_KNOWLEDGE_GRAPH/` directory is small
  (<50 MB projected); git-versioning suffices — no separate backup
  system needed at this scale.

## 22. Cost and runtime estimates

| Step | Compute | Notes |
|---|---|---|
| DB imports + parsing | minutes | pure Python, I/O bound |
| Deterministic extraction | ~minutes per hundred files | regex/glossary scan |
| LLM extraction | dominant cost | ~1–3 s/chunk on the verified GGUF model at ~25 tok/s CPU; estimate 500–1,500 chunks for full corpus → ~1–4 hours of daemon time, parallelizable across sections |
| Dedup/resolution | seconds–minutes | blocking keeps fuzzy compare O(n) small |
| Validation + stats | seconds | streaming JSONL |

Storage: ~10k entities ≈ 15–25 MB JSONL; relationships ≈ 25–40 MB;
RDF export ≈ 3–5× JSONL size if generated.

## 23. Success metrics restated

The expansion succeeds when: (a) the graph answers cross-domain
queries it cannot answer today — e.g., "which hazards are caused by
processes that occur in formations hosting mineral X" traverses
hazard→process→location→mineral paths; (b) every new mineral entity
connects to ≥1 rock, ≥1 element, and ≥1 process via inferred edges;
(c) the review backlog trends to zero; (d) a fresh agent can regenerate
the graph from corpus + scripts deterministically. These qualitative
gates complement the quantitative KPIs in §16.

## 24. Handoff checklist for the executing agent

1. Read `graph_metadata.json`, `ontology.json`, and this plan.
2. Resolve §13 open questions with the corpus owner; bump ontology to
   v1.1.0 with a changelog entry.
3. Build `tools/kg_common.py` + `kg_validate.py` first (everything
   depends on them).
4. Run §5 importer; regenerate `graph_metadata.json`; tag release
   v1.5.0.
5. Run deterministic extractor; QA; release v1.8.0.
6. Run LLM extractor on priority sections; dedup; QA; release v2.0.0.
7. File QA report in `25_QUALITY_ASSURANCE/`; update `README.md` index
   and `sw.js` precache list if the corpus frontend serves these files.

## 25. Decision log (to be maintained during execution)

| Date | Decision | Rationale | Decided by |
|---|---|---|---|
| 2026-11-24 | Plan drafted; baseline v1.0.0 confirmed (1,183/1,670) | — | AG-W3J |
| TBD | New entity types for reference DBs (formation, fault, dataset, soil_type) | Keeps queries simple; avoids overloading `location`/`concept` | corpus owner |
| TBD | Gem varieties modeled as entities with `VARIETY_OF` edges vs. attributes on host species | Entities give better graph connectivity for gem-trade queries | corpus owner |
| TBD | LLM model selection for extraction (GGUF daemon model vs. stronger local model) | Quality vs. throughput trade-off; evidence-span verification mitigates weaker models | executing agent |
| TBD | RDF/OWL export timing (v2.0 vs v3.0) | Interop value vs. maintenance cost | corpus owner |

## 26. References for this plan

Internal: `23_KNOWLEDGE_GRAPH/graph_metadata.json` (v1.0.0),
`23_KNOWLEDGE_GRAPH/ontology.json`, `20_REFERENCE_DATABASES/*.jsonl`,
`20_REFERENCE_DATABASES/minerals_extended/minerals_expanded.md`,
`README.md`, `25_QUALITY_ASSURANCE/`. External tooling references
(NetworkX, rdflib, neo4j driver, rapidfuzz) are standard open-source
libraries; no external citations are fabricated — verify versions at
implementation time.

---

*Prepared by AG-W3J, 2026-11-24. Baseline figures verified against
`23_KNOWLEDGE_GRAPH/graph_metadata.json` (v1.0.0, AG-22).*

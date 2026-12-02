---
domain_id: 37
title: Knowledge Graph — Schema & ID Conventions
status: DRAFT COMPLETE
agent: economics-specialist
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/37_KNOWLEDGE_GRAPH/schema.md
document_type: document
last_reviewed: 2026-11-30
---

# Knowledge Graph Seed — Schema & Conventions

This directory contains a machine-readable seed of the Economics Master Corpus as a property graph stored in JSON Lines format. It is designed to be imported into Neo4j, NetworkX, RDF triplestores, or graph databases after a light transformation layer.







## Files

- `entities.jsonl` — one JSON object per line; each line is a node.
- `relations.jsonl` — one JSON object per line; each line is a directed edge (source → target).

## Entity schema

Every entity has:

| field | type | required | notes |
|---|---|---|---|
| `id` | string | yes | Stable URI-style identifier, see conventions below |
| `type` | string | yes | One of: `concept`, `person`, `school`, `model`, `institution`, `country`, `indicator`, `crisis`, `dataset`, `agreement` |
| `name` | string | yes | Canonical display name |
| `alt_names` | string[] | no | Aliases, abbreviations, common variants |
| `description` | string | yes | One-sentence gloss |
| `domain` | string | yes | Corpus domain tag (e.g., `microeconomics`, `macroeconomics`, `finance`, `development economics`) |

Type-specific optional fields:

- `concept`: `category` (from `30_ECONOMIC_DICTIONARY/dictionary.csv`)
- `person`: `school` (primary intellectual tradition)
- `institution`: `institution_type` (`central bank`, `IFI`, `MDB`, `statistical office`, `rating agency`, `standard-setting`, `UN agency`, `research institute`)
- `country`: `iso3` (ISO 3166-1 alpha-3)
- `indicator`: `indicator_kind` (`macro`, `finance`, `econometrics`, `statistics`)
- `crisis`: `period`
- `dataset`: none beyond the base fields; the producing institution is expressed via `produced_by` edges
- `agreement`: none beyond the base fields (`member_of` edges carry parties)

## Relation schema

Every relation has:

| field | type | required | notes |
|---|---|---|---|
| `id` | string | yes | `rel:NNNN` sequential identifier |
| `type` | string | yes | Relation predicate, see list below |
| `source` | string | yes | Entity `id` of the origin node |
| `target` | string | yes | Entity `id` of the destination node |
| `description` | string | no | Human-readable gloss of the edge |

### Relation types (predicate vocabulary)

| predicate | direction | meaning | example |
|---|---|---|---|
| `explains` | model → concept | model formalizes or explains the concept | `econ:model:is_lm` → `econ:concept:aggregate_demand` |
| `developed` | person → concept | person originated or substantially developed the concept | `econ:person:john_maynard_keynes` → `econ:concept:aggregate_demand` |
| `member_of` | person → school | person's primary intellectual tradition | `econ:person:milton_friedman` → `econ:school:monetarism` |
| `member_of` | country → institution | country is a member of the institution | `econ:country:usa` → `econ:institution:imf` |
| `contradicts` | school → school | schools hold opposing views on a shared question | `econ:school:keynesian_economics` → `econ:school:new_classical_economics` |
| `includes` | school → concept | concept is part of the school's core vocabulary | `econ:school:new_keynesian_economics` → `econ:concept:nominal_rigidity` |
| `regulates` | institution → concept | institution has authority over or strongly influences the concept | `econ:institution:federal_reserve` → `econ:concept:inflation` |
| `measures` | indicator → concept | indicator quantifies the concept | `econ:indicator:cpi` → `econ:concept:inflation` |
| `caused_by` | crisis → concept | concept is a contributing cause of the crisis | `econ:crisis:2008_global_financial_crisis` → `econ:concept:subprime_mortgage` |
| `related_to` | concept → concept | undirected semantic association (from dictionary `related_terms`) | `econ:concept:inflation` → `econ:concept:deflation` |
| `covers` | dataset → concept/indicator/country/dataset | dataset contains series on the target topic | `econ:dataset:penn_world_table` → `econ:indicator:gdp_per_capita` |
| `produced_by` | dataset → institution | institution produces or maintains the dataset | `econ:dataset:fred` → `econ:institution:st_louis_federal_reserve` |
| `occurred_in` | crisis → country | country where the crisis event took place | `econ:crisis:svb_collapse_2023` → `econ:country:usa` |
| `enacted_in` | agreement → country | domestic legislation enacted in the country | `econ:agreement:dodd_frank_act` → `econ:country:usa` |
| `supersedes` | agreement → agreement | successor instrument replacing the target | `econ:agreement:usmca` → `econ:agreement:nafta` |

## ID conventions

Entity IDs are stable URIs of the form `econ:<type>:<slug>`:

- `econ:concept:<slug>` — derived from `dictionary.csv` terms; slug = lowercase, non-alphanumeric → `_`
- `econ:person:<slug>` — economist name slug
- `econ:school:<slug>` — school name slug
- `econ:model:<slug>` — model name slug
- `econ:institution:<slug>` — institution name slug
- `econ:country:<iso3-lowercase>` — e.g., `econ:country:usa`, `econ:country:chn`
- `econ:indicator:<slug>` — indicator name slug
- `econ:crisis:<slug>` — crisis name slug

Relation IDs are sequential: `rel:0001`, `rel:0002`, …

## Seed statistics (v3 — datasets, agreements & country-policy expansion)

- Entities: 1,125 (933 v2 + 192 added: round-2 coverage of datasets, treaties/accords, crises/events, institutions, and country policies)
  - concepts: 534 (453 v2 + 81: country policies, FX/monetary regimes, financial-stability, climate/energy, digital/modern finance, wellbeing)
  - institutions: 77 (64 v2 + 13: central banks, statistical agencies, GSEs, UN climate bodies)
  - indicators: 83 (79 v2 + 4: military expenditure, CO2, energy, oil price)
  - datasets: 41 (NEW type — PWT, WDI, SCF, SHIW, LIS, EUROMOD, GTAP, ICIO/WIOD/EORA/EXIOBASE, AIDDATA, V-Dem, Polity, UCDP, SIPRI, IEA WEO, IMF IFS/WEO, BIS, FRED, ALFRED, GDELT, ACLED, EDGAR, Compustat, CRSP, WRDS, METI I-O, EU KLEMS, Penn Effectiveness, WID, Comtrade, EIA, OECD, ECB SDW, Findex, WGI, Doing Business, ILOSTAT)
  - agreements: 32 (NEW type — GATT, NAFTA/USMCA, EU treaties, ERM, Basel I-III, Glass-Steagall, Dodd-Frank, Bretton Woods, Smithsonian, Plaza, Louvre, Paris, Kyoto, Montreal, SDGs, Uruguay/Doha rounds, APEC/ASEAN/Mercosur/CPTPP/RCEP, EU ETS, BRI, IMF Articles)
  - crises: 44 (24 v2 + 20: tulipmania, South Sea, Mississippi, railway manias, panics of 1873/1893/1907, S&L, Volcker shock, Japan bubble, SVB, flash crash, SNB depeg, gilt crisis, Lebanon/Sri Lanka/Turkey defaults, Evergrande, Archegos, 2020 oil collapse)
  - countries: 59 (58 v2 + 1: Lebanon)
- Relations: 3,252 (2,634 v2 + 618 round-2)
  - new predicates: covers 165, produced_by 22, occurred_in 21, enacted_in 2, supersedes 1
  - member_of +192 (country→agreement signatories/members, country→new institutions)
  - applies_to +58 (country→policy concept)
  - caused_by +44, regulates +21, related_to +86, extends +6

## Seed statistics (v2 — treatise expansion)

- Entities: 933 (718 seed + 215 added from treatise corpus 02–25)
  - concepts: 453 (365 seed + 88 treatise-derived: trade policy, behavioral, development, macro-financial, environmental, digital)
  - persons: 132 (79 seed + 53 treatise-derived economists)
  - indicators: 79 (70 seed + 9)
  - models: 91 (67 seed + 24)
  - institutions: 64 (48 seed + 16)
  - countries: 58 (45 seed + 13)
  - schools: 32 (25 seed + 7: classical, econometrics, environmental, digital, evolutionary, Sraffian, experimental)
  - crises: 24 (19 seed + 5)
- Relations: 2,634 (1,435 seed + 1,199 treatise-derived)
  - related_to: ~1,062 (dictionary cross-references + curated semantic links)
  - member_of: ~450 (person→school, country→institution)
  - includes: ~307 (school→concept)
  - developed: ~182 (person→concept/model)
  - explains: ~178 (model→concept)
  - originated_in: ~103 (concept→school/person)
  - historically_associated_with: ~81
  - applies_to: ~74 (country→policy concept)
  - depends_on: ~40 (concept/model→concept/model)
  - extends: 34, measures: ~61, regulates: ~66, caused_by: ~49
  - contradicts: ~20, empirically_supports: ~12, is_component_of: 4, empirically_challenges: 2

### v1 statistics (seed, retained for reference)

- Entities: 718
  - concepts: 365 (all entries from `30_ECONOMIC_DICTIONARY/dictionary.csv`)
  - persons: 79
  - indicators: 70
  - models: 67
  - institutions: 48
  - countries: 45
  - schools: 25
  - crises: 19
- Relations: 1,435
  - related_to: 831 (auto-generated from dictionary cross-references)
  - member_of: 251 (person→school, country→institution)
  - explains: 109 (model→concept)
  - developed: 73 (person→concept)
  - regulates: 47 (institution→concept)
  - includes: 47 (school→concept)
  - measures: 35 (indicator→concept)
  - caused_by: 30 (crisis→concept)
  - contradicts: 12 (school→school)

## Integrity rules

- Every `source` and `target` in `relations.jsonl` MUST resolve to an `id` in `entities.jsonl` (verified: 0 dangling references in v1).
- Entity IDs are append-only; never rename or reuse an ID.
- New entities should use the same `econ:<type>:<slug>` convention.
- `related_to` edges are symmetric in meaning but stored as directed; consumers may treat them as undirected.

## Known limitations

- `related_to` edges are generated from the dictionary's `related_terms` field and are deliberately broad; they represent lexical association, not necessarily deep theoretical linkage.
- `developed`, `explains`, `includes`, `regulates`, `measures`, `caused_by` edges are curated but not exhaustive.
- Schools and persons are tagged to a single primary tradition; many economists span multiple schools.
- Countries are limited to ~59 major economies; expansion is planned.
- This is a seed, not a complete graph; coverage of micro theory, econometrics methods, and country-level detail will be expanded in later waves.

## Suggested next expansions

1. Add `works` entity type for papers/books (link to `33_ACADEMIC_LITERATURE`).
2. ~~Add `data_source` entity type~~ — done as `dataset` in v3; consider adding `works`/`paper` entity types for the literature layer.
3. Add temporal properties (`valid_from`, `valid_to`) for historical relations.
4. Add `cites`, `extends`, `supersedes` predicates for literature edges (note: `extends`/`supersedes` already used for agreement lineage in v3).
5. Add country→indicator `reports` edges for statistical coverage.

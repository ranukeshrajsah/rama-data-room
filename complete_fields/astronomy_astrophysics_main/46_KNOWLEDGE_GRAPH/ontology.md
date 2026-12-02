---
domain_id: AA-KG-001
title: Astronomy & Astrophysics Knowledge Graph — Entity and Relationship Ontology
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: knowledge-graph-specialist
evidence_labels: [DIRECTLY OBSERVED, OBSERVATIONALLY INFERRED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, PRELIMINARY, CONTESTED, SPECULATIVE, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/46_KNOWLEDGE_GRAPH/ontology.md
document_type: document
last_reviewed: 2026-11-24
---

# Astronomy & Astrophysics Knowledge Graph — Ontology









## Abstract

This document specifies the schema for the astronomy and astrophysics
master-corpus knowledge graph: the entity classes (stars, planets,
institutions, scientists, discoveries, laws, instruments, events, etc.),
the typed relationship (predicate) vocabulary connecting them, persistent
identifier conventions (`PREFIX-NAME`), and the JSON-LD/CSV edge-list
serialization used to load the graph into Neo4j, NetworkX, or an RDF triple
store. The ontology enforces the corpus evidence standard — every edge and
non-trivial property carries an `evidence_status` label from the STANDARDS.md
§4 vocabulary — and requires all entity data to cite a real named source.
It is a technical specification, not a treatise; it defines structure and
vocabulary, not scientific content.

## Purpose and scope

This document defines the entity classes, relationship (predicate) classes,
and identifier conventions for the corpus knowledge graph in
`46_KNOWLEDGE_GRAPH/`. Companion artifacts:

- `entities.json` — seed entity records (JSON-LD flavored JSON).
- `relations.csv` — edge list (subject_id, predicate, object_id, confidence,
  evidence_status, source).
- `README.md` — loading instructions for Neo4j, NetworkX, and RDF tooling.

## 1. Design principles

1. **Real entities only.** Every node corresponds to a real object, person,
   instrument, law, model, event, or published result. No placeholder or
   invented entities.
2. **Evidence discipline.** Every edge and every non-trivial entity property
   carries an `evidence_status` from the STANDARDS.md vocabulary. Model-dependent
   claims are labeled OBSERVATIONALLY INFERRED or STRONGLY SUPPORTED
   INCOMPLETE, never DIRECTLY OBSERVED.
3. **Persistent IDs.** IDs are stable strings (`PREFIX-NAME`) used as primary
   keys in Neo4j (`id` property + unique constraint), NetworkX node keys, and
   RDF subjects. Prefixes denote entity class (Section 3).
4. **Edges are first-class.** Edges carry `confidence` (0.0–1.0) and
   `evidence_status` in addition to a `source` citation so the graph can be
   filtered by evidentiary strength.
5. **No fabricated properties.** Numeric values in `entities.json` are either
   standard measured values or marked `"unknown"` / with explicit uncertainty.
   Sources are named (catalogue, mission, or canonical paper/review).

## 2. Data model summary

```
(Entity) --[predicate]--> (Entity)
```

- Entities have: `id`, `type` (one entity class below), `label`, optional
  `aliases`, `properties` (arbitrary key/value), `evidence_status`, `source`.
- Relationships have: `subject_id`, `predicate`, `object_id`, `confidence`,
  `evidence_status`, `source`, optional `notes`.

## 3. Entity classes and ID prefixes

| Class | ID prefix | Definition / examples |
|-------|-----------|------------------------|
| celestial_objects | `CO-` | Generic fallback for objects not fitting a narrower class |
| stars | `STAR-` | Stars, neutron stars, pulsars, white dwarfs, brown dwarfs. Ex: `STAR-SUN`, `STAR-CRAB-PULSAR` |
| planets | `PLT-` | Solar-system planets and confirmed exoplanets. Ex: `PLT-EARTH`, `PLT-51-PEG-B` |
| moons | `MOON-` | Natural satellites. Ex: `MOON-EUROPA`, `MOON-TITAN` |
| asteroids | `AST-` | Minor planets / asteroids / Kuiper-belt objects when treated as such. Ex: `AST-CERES` |
| comets | `COM-` | Comets. Ex: `COM-HALLEY` |
| galaxies | `GAL-` | Galaxies of all types. Ex: `GAL-MILKY-WAY`, `GAL-ANDROMEDA`, `GAL-M87` |
| nebulae | `NEB-` | Nebulae (emission, reflection, planetary, supernova remnants). Ex: `NEB-ORION`, `NEB-CRAB` |
| black_holes | `BH-` | Black holes (stellar, supermassive, primordial candidates). Ex: `BH-SGR-A-STAR`, `BH-M87-STAR` |
| cosmic_structures | `CS-` | Clusters, superclusters, filaments, voids, large-scale structure. Ex: `CS-VIRGO-CLUSTER` |
| physical_phenomena | `PHEN-` | Observable or inferred phenomena: dark matter, dark energy, CMB radiation, supernovae classes, transients. Ex: `PHEN-DARK-MATTER`, `PHEN-CMB` |
| particles | `PART-` | Fundamental/elementary particles and cosmic-ray species. Ex: `PART-NEUTRINO`, `PART-PHOTON` |
| elements | `ELEM-` | Chemical elements. Ex: `ELEM-HYDROGEN`, `ELEM-IRON` |
| isotopes | `ISO-` | Specific isotopes. Ex: `ISO-HYDROGEN-1` (protium), `ISO-IRON-56` |
| physical_constants | `CONST-` | Measured universal constants relevant to astrophysics (speed of light, G, H0 when treated as a parameter). Ex: `CONST-C`, `CONST-G` |
| equations | `EQ-` | Named equations. Ex: `EQ-FRIEDMANN`, `EQ-EINSTEIN-MASS-ENERGY` |
| physical_laws | `LAW-` | Physical laws/principles. Ex: `LAW-NEWTON-GRAVITATION`, `LAW-HUBBLE-LAW` |
| theoretical_models | `MODEL-` | Theoretical frameworks/models. Ex: `MODEL-LAMBDA-CDM`, `MODEL-INFLATION`, `MODEL-CORE-COLLAPSE-SUPERNOVA` |
| cosmological_parameters | `CP-` | Parameters of cosmological models (Ω_m, Ω_Λ, H0, σ8, n_s). Ex: `CP-H0`, `CP-OMEGA-M` |
| instruments | `INST-` | Telescopes, detectors, particle detectors, space observatories' instruments. Ex: `INST-LIGO`, `INST-HST` |
| observatories | `OBS-` | Ground/space observatories and facilities. Ex: `OBS-VLT`, `OBS-LIGO-HANFORD` |
| missions | `MIS-` | Space missions/probes/rovers. Ex: `MIS-JWST`, `MIS-GAIA`, `MIS-PARKER-SOLAR-PROBE` |
| discoveries | `DISC-` | Named discoveries/events in the history of astronomy. Ex: `DISC-PULSARS-1967`, `DISC-EXPANDING-UNIVERSE` |
| scientists | `PPL-` | Astronomers, physicists, and theorists. Ex: `PPL-EINSTEIN`, `PPL-HUBBLE`, `PPL-CHANDRASEKHAR` |
| publications | `PUB-` | Landmark papers/books/reviews. Ex: `PUB-HUBBLE-1929-PNAS` |
| datasets | `DATA-` | Catalogues, surveys, data releases. Ex: `DATA-GAIA-DR3`, `DATA-2MASS` |
| observations | `OBSV-` | Specific observations or observing campaigns. Ex: `OBSV-EHT-M87-2017` |
| measurements | `MEAS-` | Quantitative measurement results (when treated as entities). Ex: `MEAS-CMB-TEMPERATURE` |
| research_hypotheses | `HYP-` | Active or historical hypotheses under test. Ex: `HYP-MOND`, `HYP-PRIMORDIAL-BLACK-HOLES` |
| unsolved_problems | `PROB-` | Open problems. Ex: `PROB-HUBBLE-TENSION`, `PROB-DARK-MATTER-NATURE` |

**Note on ID style:** `AAG-MILKY-WAY` in earlier drafts is normalized to
`GAL-MILKY-WAY` under this scheme; `AAO-SUN` normalizes to `STAR-SUN`.
Class prefixes are the canonical identifiers going forward.

## 4. Relationship (predicate) classes

Predicates are grouped for readability; all are valid edge types.

### 4.1 Dynamical / structural

| Predicate | Meaning | Domain → Range (typical) |
|-----------|---------|--------------------------|
| `orbits` | A is gravitationally bound in orbit around B | planet/moon/star/comet → star/planet/galactic-center |
| `contains` | A physically contains B | galaxy → star/nebula; cluster → galaxy; planet → moon |
| `composed_of` | A is made of B (material/constituents) | star → element/plasma; galaxy → dark_matter+baryons |
| `formed_from` | A originated from B | star → molecular_cloud; black_hole → massive_star; element → stellar_process |
| `evolves_into` | A will/does evolve into B | star → white_dwarf/neutron_star/black_hole |
| `located_within` | A is spatially located inside/within B | planet → solar_system; star → galaxy |
| `belongs_to` | Membership in a class/system/catalogue | exoplanet → planetary_system; object → catalogue |
| `collides_with` | A collides/impacts B | comet → planet; galaxy → galaxy |
| `merges_with` | A merges with B | black_hole → black_hole; galaxy → galaxy |

### 4.2 Physical interactions

| Predicate | Meaning |
|-----------|---------|
| `emits` | A emits radiation/particles described by B |
| `absorbs` | A absorbs radiation/particles described by B |
| `interacts_with` | A interacts with B via a named force/process (see `notes`) |
| `gravitationally_influences` | A gravitationally affects B (weaker/less specific than orbital binding) |
| `produces` | A generates/produces B (e.g., supernova produces heavy elements) |
| `contributes_to` | A is a contributing cause/component of B |
| `is_component_of` | A is a component/constituent of B (inverse-ish of `composed_of`; use when A is the part) |

### 4.3 Epistemic / evidential (provenance)

| Predicate | Meaning |
|-----------|---------|
| `observed_by` | A was observed/detected by instrument/observatory B |
| `discovered_by` | A was discovered by scientist/team B |
| `measured_by` | Quantity/parameter A was measured by B (instrument/mission/collaboration) |
| `predicted_by` | A was theoretically predicted by scientist/model/publication B |
| `explained_by` | A is explained/accounted for by theory/model/law B |
| `supports` | Evidence A supports hypothesis/model B |
| `challenges` | Evidence A challenges/tensions-with hypothesis/model B (e.g., Hubble tension) |
| `derived_from` | A (dataset/measurement/theory) was derived from B |
| `associated_with` | Weak/loose association (positional, temporal, or statistical) without claiming mechanism |

## 5. Edge properties

Every edge record in `relations.csv` must populate:

- `subject_id`, `object_id` — entity IDs from Section 3.
- `predicate` — one of Section 4.
- `confidence` — float 0.0–1.0 reflecting certainty that the relationship
  holds (1.0 = established; <0.7 should carry PRELIMINARY/CONTESTED status).
- `evidence_status` — STANDARDS.md §4 label.
- `source` — named real source: mission archive, catalogue, review article,
  or original paper. Never invent citations; use `[UNVERIFIED]` if unsure.
- `notes` (optional) — qualifiers, e.g., interaction channel, epoch.

## 6. JSON-LD mapping

`entities.json` uses a JSON-LD `@context` so records can be loaded directly
into an RDF triple store or converted with `pyld`/`rdflib`:

- `@type` values are the entity-class names above (mapped to
  `https://astro.example/kg/ontology#` namespace in production).
- Entity `id` becomes the node URI suffix (`urn:astro:entity:<id>`).
- `properties` remain literal-valued JSON.
- Relations are represented either inline (`"relations": [...]`) or via
  `relations.csv`; the CSV is canonical for bulk edge ingest.

Recommended production namespace: `https://astro-corpus.org/kg/` — to be
formalized when the corpus is published; until then, use `urn:astro:` URIs.

## 7. Ingest targets

| Target | Recommended path |
|--------|------------------|
| Neo4j | `entities.json` → `MERGE (:Entity {id})`; `relations.csv` → `MATCH` + `MERGE` typed relationships |
| NetworkX | `nx.DiGraph()`; `add_node(id, **props)`; `add_edge(s, p, o, **attrs)` |
| RDF | Convert CSV to N-Triples via a small Python script; JSON-LD context in `entities.json` |

See `README.md` for copy-paste loader code.

## 8. Extensibility rules

- New entity classes: append a row to Section 3 and define an ID prefix;
  update `@context` in `entities.json`.
- New predicates: append to Section 4 with domain/range notes.
- When corpus treatises land (e.g., `20_COSMOLOGY/`), link their key claims
  into the graph via `supports`/`explained_by`/`challenges` edges rather than
  duplicating content.
- Do not reuse IDs across classes; a pulsar is `STAR-*` (compact object
  subtype noted in `properties.object_type`), not a separate class.

---

## References

Standards and specifications this ontology is built on or interoperates with:

- `01_CORPUS_ARCHITECTURE/STANDARDS.md` — corpus-wide conventions this
  ontology implements, especially §4 (evidence classification), §5 (data
  integrity), and §6 (citation rules).
- W3C, *JSON-LD 1.1 — A JSON-based Serialization for Linked Data*
  (2020), <https://www.w3.org/TR/json-ld11/> — the serialization format
  used by `entities.json`.
- W3C, *RDF 1.1 Concepts and Abstract Syntax* (2014),
  <https://www.w3.org/TR/rdf11-concepts/> — triple model underlying the
  Neo4j/RDF ingest paths.
- Neo4j property-graph model and `MERGE` semantics —
  <https://neo4j.com/docs/>.
- NetworkX graph API — <https://networkx.org/documentation/stable/>.
- Princeton University "Knowledge Graphs" primer (Friend, 2019),
  <https://www.cs.princeton.edu/~dk/KNOWLEDGE-GRAPHS.pdf> — general
  background on entity/relationship graph design.
- Noy, N. F. & McGuinness, D. L., *Ontology Development 101* (Stanford,
  2001), <https://protege.stanford.edu/publications/ontology_development/ontology101.pdf>
  — method reference for the class/predicate vocabulary design.
- Astrophysics Data System (ADS) and SIMBAD/VizieR identifier systems —
  used as the canonical external identifiers cited in `entities.json`
  `source` fields (see STANDARDS §5 on established identifiers).

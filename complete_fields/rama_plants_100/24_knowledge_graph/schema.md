---
title: Knowledge Graph Schema — Entity Types, Relationship Types, and Evidence Spec
corpus_id: plants
domain: 24_knowledge_graph
subdomain: schema
topic: kg_schema
biological_scale: multi
geographic_scope: global
document_type: methodology
evidence_type: consensus
confidence: high
last_reviewed: 2026-11-30
sources: see References section
corpus_path: complete_fields/rama_plants_100/24_knowledge_graph/schema.md
---

# Knowledge Graph Schema

This document defines the formal schema of the Rama plants knowledge graph: which entity types exist, which relationship types may connect them, how each relationship assertion is recorded and evidenced, and how the graph is queried. All relationship assertions in `relationship_records/` follow the triple format specified here, so that a downstream consumer can parse any record file into (subject, predicate, object, qualifiers, evidence) tuples without bespoke handling.

## 1. Purpose and scope

The knowledge graph encodes the botanical knowledge of this corpus as nodes and edges. It is designed to answer three classes of questions that a flat text corpus handles poorly:

1. **Taxonomic placement** — "which family/order contains genus *X*?", "which families are in order Ericales?"
2. **Trait–trait and trait–process linkage** — "which plants have both cauliflorous flowers and bat pollination?", "which adaptations imply a nutrient-poor habitat?"
3. **Multi-scale tracing** — "trace photosynthesis from gene to ecosystem", "which genes, hormones, and environmental cues converge on flowering time?"

The graph is deliberately lightweight: it records *assertions*, not *truth values*. Every assertion carries an evidence tag and confidence level per the corpus evidence policy (see `00_corpus_governance/CORPUS_CHARTER.md`), so contradictory or outdated assertions can coexist and be resolved at query time.

## 2. Entity types

Eight principal entity classes are recognized. Each class has a fixed naming convention (Section 3) and a defined set of permitted attributes.

### 2.1 Taxonomic entities

| Code | Type | Example | Notes |
|---|---|---|---|
| `TAXON` | Any rank of the taxonomic hierarchy | *Arabidopsis thaliana* (species), Asteraceae (family) | Rank recorded in a `rank` attribute: kingdom … species, plus infraspecific ranks where needed |
| `CLADE` | Non-Linnaean phylogenetic group | core eudicots, commelinids, ferns | Used when a named group is not a formal rank; linked to TAXON members via `BELONGS_TO` |
| `SPECIMEN` | A preserved/observed individual | Kew sheet 123456 for *Ginkgo biloba* | Optional; used for provenance-sensitive records |

### 2.2 Biological entities

| Code | Type | Example | Notes |
|---|---|---|---|
| `GENE` | Named or unnamed genetic locus | *FT* (FLOWERING LOCUS T), *rbcL* | Includes non-nuclear genomes; allele vs. locus distinguished in qualifiers |
| `PROTEIN` | Gene product or complex | RuBisCO, phytochrome B | May be asserted to PERFORMS_PROCESS directly |
| `HORMONE` / `SIGNAL` | Phytohormone, signaling molecule, secondary metabolite | auxin, gibberellin A1, strigolactone, jasmonate | Plant hormones and key signaling compounds |
| `ORGAN` / `STRUCTURE` | Anatomical unit or developmental structure | stomata, trichomes, haustorium, mycorrhizal arbuscule | Includes induced structures |
| `MICROBE` | Fungal/bacterial/etc. symbiont or pathogen | *Rhizobium leguminosarum*, *Glomus* spp., *Phytophthora infestans* | Explicitly flagged when the organism is NOT a plant (e.g. oomycetes are stramenopiles, not fungi) |
| `FAUNA` | Animal interacting with plants | *Xylocopa* spp. (carpenter bees), *Toxorhynchites* spp. | Pollinators, dispersers, herbivores |
| `VIRUS` | Viral pathogen or endosymbiont | tobacco mosaic virus, geminiviruses | |

### 2.3 Ecological entities

| Code | Type | Example | Notes |
|---|---|---|---|
| `HABITAT` | Environmental setting | tropical rainforest understory, serpentine soil, alpine tundra | Distinct from BIOME (a named vegetation unit); HABITAT may be finer-grained |
| `BIOME` / `VEGETATION` | Named vegetation/climate unit | Mediterranean scrubland (maquis), cerrado, taiga | Cross-referenced to `25_datasets_and_catalogues/biome_vegetation_catalogue.md` |
| `PROCESS` | Biological or ecosystem process | photosynthesis, nitrogen fixation, vernalization, pollination | The object of `PERFORMS_PROCESS` and `PART_OF_PROCESS` assertions |
| `TRAIT` | Measurable or categorical character | ploidy level, C3/C4 photosynthetic type, leaf habit | Quantitative traits reference `trait_glossary_dataset.md` for units |

### 2.4 Scientific entities

| Code | Type | Example | Notes |
|---|---|---|---|
| `STUDY` | Publication, experiment, or database record | a named paper or POWO entry | Anchors evidence provenance |
| `METHOD` | Analytical or experimental technique | RNA-seq, phylogenomics, herbarium digitization | Used in METHOD triples when relevant |

### 2.5 Applied entities

| Code | Type | Example | Notes |
|---|---|---|---|
| `CROP` | Domesticated plant taxon with economic use | *Zea mays*, *Triticum aestivum* | Linked to its wild TAXON and to USE assertions |
| `PRODUCT` | Harvested or derived material | grain, timber, essential oil, latex | Distinct from USE (the purpose) |
| `USE` | End use category | food, fiber, medicine, biofuel, ornamental | Evidence level (traditional vs. clinical) recorded in qualifiers |
| `PLACE` | Geographic location relevant to distribution or origin | Borneo, Fertile Crescent, Cape Floristic Region | Supports distribution assertions |

### 2.6 Meta entities

| Code | Type | Example | Notes |
|---|---|---|---|
| `CORPUS_DOC` | A document in this corpus | `07_plant_physiology/photosynthesis_overview.md` | Enables doc-to-doc traversal |
| `CONCEPT` | A defined term without a dedicated node class | "polyploidy", "germination" | Thin wrapper; prefer typed entities where possible |

## 3. Naming and identity conventions

- **Scientific names** are binomial/trinomial as accepted by POWO/WFO, italicized in prose, unitalicized in identifiers (e.g. `taxon:Arabidopsis_thaliana`).
- **Identifiers** are stable slugs: `taxon:<genus>_<species>`, `family:<name>`, `order:<name>`, `gene:<symbol>`, `process:<slug>`, `trait:<slug>`, `microbe:<binomial>`, `fauna:<binomial>`, `habitat:<slug>`, `biome:<slug>`, `place:<slug>`, `use:<slug>`.
- **Synonyms** are handled by `HAS_SYNONYM`/`SYNONYM_OF` relationships, not by duplicate nodes. The accepted name follows the corpus backbone (APG IV for angiosperm families, PPG I for ferns, Chase & Reveal for gymnosperms).
- **Infraspecific taxa** (cultivars, varieties) are separate TAXON nodes linked by `VARIETY_OF`/`CULTIVAR_OF` to the species node.

## 4. Relationship types

Relationships are grouped by domain. Each predicate lists its permitted subject/object entity classes and its directionality. Predicates are verb-like and read naturally as "subject — predicate — object".

### 4.1 Taxonomic relationships

| Predicate | Subject → Object | Meaning |
|---|---|---|
| `BELONGS_TO` | TAXON → TAXON/CLADE | Membership at any rank (species→genus→family→order→…) or in a clade |
| `IS_A` | TAXON → TAXON | Rank or equivalence assertion (e.g., *A. thaliana* IS_A species; C4 grass IS_A grass) |
| `PARENT_OF` | TAXON → TAXON | Direct hierarchical parent (genus→family); inverse of a `BELONGS_TO` edge |
| `SYNONYM_OF` | TAXON → TAXON | Nomenclatural synonym under the backbone authority |
| `BASIONYM_OF` | TAXON → TAXON | Original combination underlying a new combination |
| `VARIETY_OF` / `CULTIVAR_OF` | TAXON → TAXON | Infraspecific rank link |
| `HAS_SYNONYM` | TAXON → string/CONCEPT | Alternative names, common names |
| `DESCENDED_FROM` | TAXON → TAXON | Ancestral lineage (evolutionary, not nomenclatural) |
| `SISTER_TO` | TAXON → TAXON | Phylogenetic sister relationship |

### 4.2 Biological relationships

| Predicate | Subject → Object | Meaning |
|---|---|---|
| `HAS_TRAIT` | TAXON/STRUCTURE → TRAIT | Possession of a character; qualifiers hold state (e.g., photosynthesis_type=C4) |
| `PERFORMS_PROCESS` | TAXON/PROTEIN/STRUCTURE → PROCESS | Carries out a biological process |
| `PART_OF_PROCESS` | GENE/PROTEIN/STRUCTURE/ORGAN → PROCESS | Component participation |
| `REGULATES` | GENE/HORMONE → GENE/PROCESS/TRAIT | Causal or correlative regulation; qualifiers hold direction (up/down) |
| `ENCODES` | GENE → PROTEIN/STRUCTURE | Molecular function link |
| `EXPRESSED_IN` | GENE → ORGAN/STRUCTURE/TAXON | Spatiotemporal expression |
| `INTERACTS_WITH` | TAXON/MICROBE → TAXON/MICROBE/FAUNA | Any direct biotic interaction; refined by interaction-type qualifier |
| `SYMPTOM_OF` | STRUCTURE/TRAIT → PROCESS/DISEASE | Phenotypic manifestation |

### 4.3 Ecological relationships

| Predicate | Subject → Object | Meaning |
|---|---|---|
| `GROWS_IN` | TAXON → HABITAT/BIOME | Habitat association; qualifiers hold abundance/endemism |
| `DISTRIBUTED_IN` | TAXON → PLACE | Geographic range; qualifiers hold native vs. introduced status |
| `POLLINATED_BY` | TAXON (usually at flower level) → FAUNA | Pollination vector; qualifiers hold syndrome (e.g., chiropterophily) |
| `DISPERSED_BY` | TAXON (fruit/seed) → FAUNA/PHYSICAL agent | Seed/fruit dispersal vector |
| `HERBIVORIZED_BY` | TAXON → FAUNA | Consumer link; qualifiers hold specialist/generalist |
| `SYMPTOM_OF`/`INFECTS` | TAXON/MICROBE → TAXON/MICROBE | Pathogen–host; `INFECTS` runs pathogen→host |
| `SYMPTOM_OF`/`PARASITIZES` | TAXON → TAXON/FAUNA | Parasite→host |
| `FOOD_FOR` | TAXON → FAUNA | trophic link (redundant with HERBIVORIZED_BY but useful for non-herbivore consumers) |
| `COMPETES_WITH` | TAXON → TAXON | Resource competition |
| `ALLELOPATHIC_TO` | TAXON → TAXON | Chemical inhibition of neighbors |
| `DOMINATES` | TAXON/VEGETATION → BIOME/HABITAT | Ecological dominance |

### 4.4 Applied relationships

| Predicate | Subject → Object | Meaning |
|---|---|---|
| `USED_FOR` | TAXON/PRODUCT → USE | Utilization; qualifiers hold evidence_level (traditional_use / preclinical / clinical / established_agronomic) |
| `PRODUCES` | TAXON → PRODUCT | Material yield (biomass, grain, oil, latex, timber) |
| `CULTIVATED_AS` | TAXON → CROP | Domestication/production status |
| `DOMESTICATED_FROM` | CROP → TAXON | Wild progenitor |
| `INVASIVE_IN` | TAXON → PLACE/HABITAT | Invasive status with impact qualifier |
| `CONSERVATION_STATUS` | TAXON → category | IUCN-style category; qualifiers hold assessment year and authority |
| `THREATENED_BY` | TAXON → process/USE/PLACE | Threat driver (habitat loss, overharvest, climate change) |

### 4.5 Document/meta relationships

| Predicate | Subject → Object | Meaning |
|---|---|---|
| `DOCUMENTS` | CORPUS_DOC → any entity | Doc covers entity |
| `DEFINES` | CORPUS_DOC → CONCEPT/TRAIT | Doc is the canonical definition |
| `EVIDENCES` | STudy → triple-id | Study supports an assertion |

## 5. Assertion record format (the relationship-evidence spec)

Every relationship file in `relationship_records/` contains a header block (per STYLE_GUIDE §2) followed by one or more assertions in this fixed form:

```markdown
### R-<file-slug>-<nn>
- **Subject:** <entity slug> — <display label>
- **Relationship:** <PREDICATE>
- **Object:** <entity slug> — <display label>
- **Qualifiers:** <optional key=value pairs; may be omitted>
- **Evidence:** <evidence_type per charter: direct-experimental | observational | comparative | historical | taxonomic-interpretation | model-based-inference | expert-synthesis | traditional-knowledge | unverified-report | hypothesis | disputed-interpretation>
- **Source:** <citation, database, or corpus doc>
- **Confidence:** <high | medium | low>
- **Notes:** <optional caveat, e.g. "assessment may be outdated", "debated in literature">
```

Rules:

- Assertions are atomic: one predicate per record. A complex statement is decomposed into multiple records sharing a thematic grouping under `##` headings.
- **Confidence** reflects confidence in the *assertion as stated*, not in the entity's existence. `high` = consensus textbook/database grade; `medium` = solid but with caveats (e.g., counts that vary by authority); `low` = preliminary, disputed, or hedged.
- **Evidence** uses the charter's evidence vocabulary. Taxonomic placements are `taxonomic-interpretation` backed by POWO/APG; experimental findings are `direct-experimental` backed by named studies; field-observed patterns are `observational`.
- Quantitative qualifiers (counts, measurements) MUST carry units and a hedge where estimates vary, e.g. `approx_species=120 (varies by authority)`.
- Assertions that are known to be contested MUST carry a `disputed-interpretation` or equivalent note rather than being silently asserted.

## 6. Graph construction rules

1. **Directionality is fixed.** Edges are directed per Section 4. Inverse queries use declared inverses (e.g., inverse of `POLLINATED_BY` is "pollinates").
2. **Rank flexibility.** `BELONGS_TO` edges may skip ranks (species→order directly when intermediate ranks are unstable) but must record the skipped path in notes if used.
3. **No fabricated identifiers.** Gene names must be real symbols (e.g., *FT*, *CO*, *FTIP1*); no invented locus tags. Database identifiers (POWO IDs, GenBank accessions) are only included if they are stable public identifiers — prefer canonical names otherwise.
4. **Versioning.** Taxonomic assertions record the backbone and date: `source: POWO (accessed 2026-11)` or `source: APG IV (2016)`.
5. **Deduplication.** A triple asserted identically in two files should be marked `same_as` in notes, or live in the most specific file. Topic files cover the cluster of triples most naturally grouped by subject (e.g., all *Arabidopsis thaliana* flowering-time triples in `arabidopsis_flowering_time.md`).

## 7. Query semantics

Supported traversal patterns:

- **Property retrieval:** all edges where subject = X (e.g., all `HAS_TRAIT` of *Sequoiadendron giganteum*).
- **Reverse property:** all edges where object = X (e.g., all plants `POLLINATED_BY` bats).
- **Join:** intersect reverse and forward traversals (e.g., plants `POLLINATED_BY` bats ∩ plants with trait `cauliforous` = cauliflorous bat-pollinated plants).
- **Path:** multi-hop chains (gene → `REGULATES` → process → `PART_OF_PROCESS` ← organism → `PERFORMS_PROCESS` → ecosystem process).
- **Filtered:** qualifier constraints (evidence level, confidence ≥ medium, geographic scope).

Query language is intentionally plain-English documented patterns (see `query_examples.md`); the records are structured so that any standard graph tool (RDF, property graph, even a flat triple store) can ingest them.

## 8. Scope boundaries

- The graph does NOT attempt exhaustive coverage of the ~400,000 plant species. It encodes representative, high-value subgraphs: model organisms, major crops, classic ecological exemplars, and evolutionarily pivotal taxa.
- Non-plant organisms appear only as objects of ecological relationships (pollinators, symbionts, pathogens, herbivores).
- The graph complements — never replaces — narrative documents. A `DOCUMENTS`/`EVIDENCES` edge links each cluster back to corpus files.

## References

- Angiosperm Phylogeny Group. 2016. An update of the Angiosperm Phylogeny Group classification for the orders and families of flowering plants: APG IV. *Botanical Journal of the Linnean Society* 181:1–20.
- Chase, M.W. et al. (PPG I). 2016. New deals in the legume phylogeny. *Phytotaxa* 229(1):6–30. (Fern backbone: PPG I, *Journal of Systematics and Evolution* 54:563–603.)
- Christenhusz, M.J.M. et al. (eds). *A Linear Sequence of Extant Families and Genera of Ferns and Lycophytes* (PPG I classification).
- Kew Science. *Plants of the World Online* (POWO). Royal Botanic Gardens, Kew. https://powo.science.kew.org — backbone authority for accepted names and family/order placement.
- Stefanescu, C. (ed.). 2015. *The Power of Protein Interaction Networks*. Humana Press. (General graph modeling context for biological networks.)
- The Characteristic Function Group. 2020. The Open Biological and Biomedical Ontologies. *Database* 2020:baaa057. (Ontology-design precedent for controlled vocabularies.)

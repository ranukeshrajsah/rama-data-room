---
domain_id: EV-XXIV-104
title: Knowledge Architecture and Organization — Indices, Hierarchies, and Databases
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-gov
keywords: [knowledge architecture, master index, cross-references, controlled vocabulary, researcher database, organism database, citation database, update tracking]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/24_INTEGRATION_GOVERNANCE_AND_QUALITY/104_knowledge_architecture_and_organization.md
document_type: document
last_reviewed: 2026-11-25
---

# Knowledge Architecture and Organization — Indices, Hierarchies, and Databases

## Abstract

A corpus of this scale requires an organizational architecture that is navigable by humans and machine-readable by tools. This chapter specifies the corpus's knowledge architecture: the master disciplinary index that maps the entire field of evolutionary biology into a browsable hierarchy; the branch/subbranch taxonomy; the document-level organization (topic and subtopic documents); the dependency and cross-reference systems that connect related material; and the eight structured databases that support the corpus — a researcher/discovery database, an organism/lineage database, a fossil/geological-event database, a mathematical-model database, an experimental-study database, a citation database, a glossary/controlled vocabulary, and the integrated knowledge graph. For each component the chapter defines its schema, its relationship to prose chapters, and its update protocol. The architecture's central principle is **single source of truth with many views**: each fact is stored once, in the database or glossary where it is authoritative, and referenced — not duplicated — everywhere else. This prevents the divergence that plagues large multi-author works and ensures that a correction in one place propagates corpus-wide.

## Keywords

knowledge architecture, master index, cross-references, controlled vocabulary, researcher database, organism database, citation database, update tracking

## 1. Purpose and Design Principles

### 1.1 The organizational problem

A ~500,000-word corpus covering all of evolutionary biology — from population genetics to paleontology, from molecular evolution to human evolution, from history of science to philosophy — will inevitably contain overlapping topics, repeated concepts, and interdependent claims. Without a deliberate architecture, the corpus becomes a pile of chapters rather than a structured knowledge system: readers cannot find what they need, agents cannot ingest it coherently, and errors cannot be systematically corrected.

The architecture must satisfy four requirements: (a) **findability** — any topic, concept, organism, or researcher can be located quickly; (b) **consistency** — the same fact is stated identically everywhere; (c) **traceability** — every claim traces to sources and evidence labels; (d) **extensibility** — new content can be added without restructuring.

### 1.2 Design principles

- **Single source of truth**: each fact lives in exactly one authoritative location; all other mentions are references.
- **Hierarchical but cross-linked**: the primary organization is hierarchical (discipline → branch → topic), but cross-references handle the inevitable overlaps.
- **Machine-readable backbone**: the databases and knowledge graph are structured data, not prose; prose chapters point into them.
- **Human-navigable surface**: the architecture must work for a reader browsing a book, not only for a program querying a database.

## 2. The Master Disciplinary Index

### 2.1 Purpose

The master index is the corpus's top-level map: a hierarchical classification of evolutionary biology into branches and subbranches, each linked to its constituent chapters, topics, and databases. It serves as the table of contents at the discipline level and as the schema against which coverage is audited (Chapter 103 §3.3).

### 2.2 Structure

The index has three levels:

- **Level 1 — Disciplines**: the major branches (e.g., Population Genetics, Phylogenetics, Paleontology, Evo-Devo, Human Evolution, Philosophy of Biology, History of Evolutionary Thought).
- **Level 2 — Subbranches**: subdivisions within disciplines (e.g., under Population Genetics: selection, drift, mutation, migration, non-random mating).
- **Level 3 — Topics**: specific subjects (e.g., under drift: founder effect, bottleneck, effective population size).

Each index node carries: `id`, `name`, `level`, `parent_id`, `chapter_refs` (which chapters cover it), `database_refs` (which databases hold related structured data), `coverage_status` (complete, partial, planned), and `last_reviewed` date.

### 2.3 Coverage tracking

The index doubles as a coverage dashboard: every node has a status indicating whether the corpus adequately covers it. Gaps are visible at a glance — a subbranch marked `planned` or `partial` signals missing content. The coverage audit (Chapter 103) verifies that all index nodes marked `complete` actually have corresponding content, and that no content exists outside the index.

### 2.4 Index granularity and maintenance

The index is maintained at the granularity where coverage decisions are made: disciplines and subbranches are stable over editions; topics may be added or merged as the field evolves. Index nodes are never deleted — deprecated nodes are marked `deprecated` with a pointer to their successor, preserving historical navigation. The index's own version is tracked alongside the corpus edition, and changes to the index structure (new branches, reorganized subbranches) are documented in the changelog with justification.

## 3. Branch and Subbranch Hierarchy

### 3.1 The 25-part structure

The corpus is organized into 25 parts (Parts 0–25 in the directory structure), each corresponding to a major domain. The parts are not strictly sequential in topic — Part 24 (this governance section) provides the infrastructure that all other parts use — but they form a coherent progression from foundations (Part 2) through mechanisms (Part 4), theory (Part 5), speciation (Part 6), macroevolution (Part 7), evo-devo (Part 8), molecular/genomic evolution (Part 9), history of life (Part 10), paleontology (Part 11), ecology (Part 12), behavior (Part 13), human evolution (Part 14), microorganisms (Part 15), applied evolution (Part 16), artificial selection (Part 17), methods (Part 18), computational biology (Part 19), philosophy (Part 20), frontiers (Part 21), case studies (Part 22), reference (Part 23), governance (Part 24), and glossary (Part 25).

### 3.2 Cross-part dependencies

Topics span parts: speciation appears in Part 6 (core theory) and Part 14 (human speciation); molecular evolution appears in Part 9 (mechanisms) and Part 19 (methods); human evolution draws on Parts 3–13. The architecture handles this through cross-references and the knowledge graph rather than duplication. Each part declares its dependencies in the master index, and the coverage audit checks that dependent concepts are actually covered where claimed.

## 4. Document-Level Organization

### 4.1 Topic and subtopic documents

Within each part, content is organized into documents at two levels:

- **Topic documents**: comprehensive treatments of a major subject (e.g., "Natural Selection," "Genetic Drift," "Speciation Modes"). Each topic document is self-contained enough to be read independently but cross-references related topics.
- **Subtopic documents**: focused treatments of specific aspects (e.g., "Frequency-Dependent Selection," "The Founder Effect," "Sympatric Speciation"). Subtopics may be standalone or sections within topic documents, depending on length.

Each document carries frontmatter (domain_id, title, version, status, keywords, evidence_labels) and is registered in the master index. Documents are the unit of authorship, review, and versioning.

### 4.2 Document metadata schema

Every document's frontmatter includes: `domain_id` (unique identifier encoding part and sequence), `title`, `version`, `status` (DRAFT, REVIEW, PUBLISHED, SUPERSEDED), `created`, `last_updated`, `author_agent`, `keywords`, `evidence_labels`, and optionally `depends_on` (documents it builds on) and `related_to` (documents it references). This metadata enables automated index generation, dependency tracking, and staleness detection.

### 4.3 File naming and directory conventions

Documents follow a strict naming convention: `<part_number>_<descriptive_title>.md` within part directories (e.g., `24_INTEGRATION_GOVERNANCE_AND_QUALITY/100_integrated_evolutionary_knowledge_graph.md`). The numeric prefix within each part is sequential but not necessarily contiguous — gaps are permitted for future insertions. File names are lowercase with underscores; they are stable identifiers, not display titles. The directory structure mirrors the master index's top two levels, so the filesystem itself is navigable.

### 4.4 Document lifecycle

Documents move through a defined lifecycle: DRAFT (authoring in progress) → REVIEW (submitted for QA) → PUBLISHED (approved and indexed) → SUPERSEDED (replaced by a newer version, retained for reference). A document may return to DRAFT for major revision. The status is recorded in frontmatter and the index; only PUBLISHED documents appear in the public-facing table of contents.

## 5. Concept Dependency Maps

### 5.1 Purpose

Concepts in evolutionary biology are interdependent: understanding speciation requires genetics, population dynamics, and often ecology; understanding molecular evolution requires biochemistry and statistics. Dependency maps make these relationships explicit so that readers know what they need to know first, and so that the corpus can identify prerequisite gaps.

### 5.2 Structure

Each concept node in the dependency map links to: `prerequisites` (concepts that must be understood first), `dependents` (concepts that build on it), and `related` (concepts that are connected but not strictly prerequisite). The map is stored in the knowledge graph (Chapter 100) and rendered as a browsable graph for readers.

### 5.3 Pedagogical use

Dependency maps support multiple entry points: a reader interested in human evolution can trace backward to find the genetics and paleontology they need; a reader starting from population genetics can trace forward to see applications. The maps also reveal the corpus's conceptual backbone — the small set of concepts (e.g., heredity, variation, selection, drift, isolation) on which everything else depends.

## 6. Cross-Reference System

### 6.1 Conventions

Cross-references follow a standardized format: `see Chapter X, Section Y` for prose references; `[DB:database-name]` for database lookups; `[KG:node-id]` for knowledge-graph nodes; `[GLOSS:term]` for glossary entries. Every cross-reference is bidirectional where feasible — if Chapter A references Chapter B, Chapter B notes the back-reference, enabling navigation in both directions.

### 6.2 Types of cross-references

- **Prerequisite references**: "This section assumes familiarity with X (see Chapter Y)."
- **Extension references**: "For the molecular details, see Chapter Z."
- **Application references**: "This mechanism is exemplified in Chapter W's case study of X."
- **Contrast references**: "This view contrasts with the position in Chapter V."
- **Data references**: "The underlying data are in the organism database under taxon ID X."

### 6.3 Automated verification

Cross-references are checked automatically: every `see Chapter X` must resolve to an existing chapter; every `[DB:...]` must resolve to a database; every `[KG:...]` must resolve to a graph node. Broken references are SEV-2 findings (Chapter 103).

## 7. The Eight Structured Databases

The corpus maintains eight structured databases, each with a defined schema, update protocol, and relationship to the prose. These are the "single source of truth" for structured facts; prose chapters reference them rather than duplicating their contents.

### 7.1 Researcher/discovery database

**Purpose**: catalog all scientists whose work the corpus documents — their contributions, key publications, and historical context.

**Schema**: `researcher_id`, `name`, `birth/death years`, `nationality`, `institutional_affiliation`, `primary_contributions` (linked to theory/mechanism/study nodes), `key_publications` (citation IDs), `fields`, `portrait_or_photo` (optional), `notes`.

**Update protocol**: new researchers added as content requires; existing records verified for accuracy (dates, affiliations, contributions) at each audit.

**Examples of records**: Charles Darwin (1809–1882, English, primary contributions: theory of evolution by natural selection, extensive empirical work on barnacles, finches, orchids; key publications: *On the Origin of Species* 1859, *The Descent of Man* 1871); Theodosius Dobzhansky (1900–1975, Ukrainian-American, primary contributions: modern synthesis, *Genetics and the Origin of Species* 1937, experimental studies of *Drosophila*); Lynn Margulis (1938–2011, American, primary contributions: endosymbiotic theory, serial endosymbiosis hypothesis). Each record links to the chapters where the researcher's work is discussed and to the knowledge-graph `researcher` nodes.

### 7.2 Organism/lineage database

**Purpose**: catalog taxa, populations, and lineages discussed in the corpus — their classification, distribution, key traits, and evolutionary significance.

**Schema**: `taxon_id`, `scientific_name`, `common_name`, `rank`, `parent_taxon`, `classification` (domain→species), `distribution`, `key_traits`, `fossil_record` (quality, age range), `molecular_data` (genome availability, key genes), `evolutionary_significance`, `chapter_refs`, `external_ids` (NCBI taxonomy ID, PBDB ID, etc.).

**Update protocol**: taxonomic revisions tracked; new taxa added as content expands; synonymy and reclassification logged.

**Examples of records**: *Homo sapiens* (species, family Hominidae, distribution: cosmopolitan, key traits: large brain, bipedalism, symbolic culture, fossil record: rich but contentious, molecular data: complete reference genome GRCh38); *Anolis* (genus, family Dactyloidae, Caribbean adaptive radiation, ~400 species, key traits: dewlap display, toe-pad morphology, molecular data: multiple genomes); Archaea (domain, key traits: extremophilic diversity, unique membrane lipids, molecular data: extensive single-cell and metagenomic genomes); *Tiktaalik* (genus, extinct sarcopterygian, ~375 Ma, transitional fish-tetrapod morphology, fossil record: exceptional, three specimens from Nunavut). Each record links to external databases (NCBI Taxonomy, PBDB, Ensembl) via accession IDs.

### 7.3 Fossil/geological-event database

**Purpose**: catalog fossil taxa, specimens, localities, and geological events referenced in the corpus.

**Schema**: `fossil_id`/`event_id`, `name`, `type` (body fossil, trace fossil, Lagerstätte, mass extinction, oxygenation event, etc.), `age` (with uncertainty), `duration`, `locality`, `preservation`, `taxonomic_assignment`, `repository_accession`, `dating_method`, `significance`, `external_ids` (PBDB occurrence ID, etc.).

**Update protocol**: new fossil descriptions incorporated; taxonomic revisions tracked; geological timescales updated per current standards (e.g., ICS chart).

**Examples of records**: Burgess Shale (Cambrian Lagerstätte, ~508 Ma, British Columbia, exceptional soft-tissue preservation, key fauna: *Anomalocaris*, *Opabinia*, *Hallucigenia*); end-Permian extinction (event, ~252 Ma, ~96% marine species loss, causes: Siberian Traps volcanism, anoxia, possibly asteroid, dating: U-Pb zircon + biostratigraphy); Great Oxidation Event (event, ~2.4 Ga, atmospheric O₂ rise, causes: cyanobacterial photosynthesis, dating: sulfur isotope chemostratigraphy + BIFs); Chicxulub impact (event, ~66 Ma, 10 km asteroid, K-Pg boundary, evidence: iridium anomaly, shocked quartz, crater). Each record links to the chapters discussing it and to external databases (PBDB for fossils, Macrostrat for geology).

### 7.4 Mathematical-model database

**Purpose**: catalog the models used in the corpus — population-genetic models, phylogenetic methods, ecological models, simulations.

**Schema**: `model_id`, `name`, `model_class` (analytical, simulation, statistical), `purpose`, `assumptions`, `key_equations` (or references to them), `parameters`, `predictions`, `validation_status`, `key_references` (citation IDs), `software` (if applicable), `chapter_refs`.

**Update protocol**: new models added as methods chapters expand; model assumptions and limitations kept current.

**Examples of records**: Wright-Fisher model (analytical, diploid population genetics, assumptions: random mating, no selection/migration/mutation, discrete generations, key equations: allele frequency recursion, fixation probability); coalescent theory (analytical/statistical, backward-time genealogy, assumptions: neutral evolution, constant population size, key predictions: expected TMRCA, gene-tree discordance); Brownian motion model (statistical, trait evolution, assumptions: traits evolve by random walk, key predictions: trait variance scales with time); adaptive dynamics (analytical, evolutionary ecology, assumptions: rare mutations, resident population at equilibrium, key predictions: evolutionary branching, evolutionary suicide); Red Queen model (analytical/simulation, coevolution, assumptions: antagonistic interactions, frequency-dependent selection, key predictions: fluctuating selection coefficients, negative frequency dependence). Each record links to the chapter(s) where the model is derived or applied and to any software implementing it.

### 7.5 Experimental-study database

**Purpose**: catalog landmark empirical studies — field experiments, laboratory evolution experiments, observational studies — that the corpus cites as evidence.

**Schema**: `study_id`, `title`, `authors`, `year`, `venue`, `design` (experimental, observational, comparative, genomic, paleontological), `system` (organism(s), environment), `key_finding`, `evidence_category` (Chapter 101), `citation_id`, `replication_status`, `chapter_refs`.

**Update protocol**: new studies added; replication status updated as literature evolves; retracted studies flagged.

**Examples of records**: Lenski long-term *E. coli* experiment (design: experimental evolution, system: 12 replicate *E. coli* populations since 1988, key finding: citrate utilization evolved ~31,500 generations, evidence_category: 1 (direct observation) + 2 (mechanism), citation: Lenski et al. various); Grants' *Geospiza* study (design: long-term field observation, system: Darwin's finches on Daphne Major, key finding: beak-size shifts tracking drought, evidence_category: 1, citation: Grant & Grant various); peppered moth industrial melanism (design: field observation + predation experiments, system: *Biston betularia* in England, key finding: melanism frequency tracked soot deposition, evidence_category: 1 + 2, citation: Kettlewell, subsequent work); Reznick's guppy experiment (design: field transplant + observation, system: *Poecilia reticulata* in Trinidad, key finding: life-history traits evolved within decades, evidence_category: 1 + 2). Each record links to the chapters citing it as evidence.

### 7.6 Citation database

**Purpose**: the master bibliography — every source cited anywhere in the corpus, with full metadata and verification status.

**Schema**: `citation_id`, `type` (journal article, book, chapter, database record, historical document, preprint, etc.), `authors`, `year`, `title`, `venue`, `DOI`/`ISBN`/`accession`, `URL`, `retrieval_date`, `version` (for databases), `retraction_status`, `claim_refs` (which claims it supports), `chapter_refs`.

**Update protocol**: continuous; every citation verified before publication; retractions propagate automatically to dependent claims.

**Examples of records**: Darwin, C. R. (1859). *On the Origin of Species by Means of Natural Selection*. John Murray. (book, historical document, also contains original data); Futuyma, D. J. (2013). *Evolution* (4th ed.). Sinauer. (textbook); Green, R. E. et al. (2010). "A draft sequence of the Neandertal genome." *Science* 328: 710–722. doi:10.1126/science.1188021 (journal article, primary, genomic inference); Eldredge, N. & Gould, S. J. (1972). "Punctuated equilibria: an alternative to phyletic gradualism." In *Models in Paleobiology*. (book chapter, historical document + theoretical); PBDB occurrence record for *Tiktaalik* (database record, fossil data). Each citation record tracks which corpus claims it supports, enabling retraction propagation and usage analytics.

### 7.7 Glossary/controlled vocabulary

**Purpose**: the canonical definitions of all technical terms — the corpus's shared language.

**Schema**: `term`, `definition`, `part_of_speech`, `category` (concept, mechanism, method, taxon, etc.), `synonyms`/`variants`, `related_terms`, `first_defined_in` (chapter), `usage_notes`, `historical_usage` (if the term's meaning has shifted).

**Update protocol**: new terms added as content requires; definitions refined through editorial review; synonyms consolidated.

**Examples of records**: *adaptation* (noun: a trait that enhances fitness in a given environment; process sense: the evolutionary change producing such traits; usage note: distinguish product from process; related: exaptation, preadaptation); *genetic drift* (mechanism: random change in allele frequencies due to sampling error; related: founder effect, bottleneck, effective population size; historical: "random genetic drift" older usage); *speciation* (process: the formation of new species; concept-dependent: definition varies by species concept; related: reproductive isolation, allopatric/sympatric speciation); *fitness* (technical: reproductive success relative to others; warn against colloquial "physical fitness" usage). Each record links to the chapters where the term is defined and used.

### 7.8 Integrated knowledge graph

**Purpose**: the machine-readable relationship layer (Chapter 100) — nodes and typed edges connecting concepts, mechanisms, taxa, genes, fossils, events, researchers, theories, models, and studies.

**Schema**: as specified in Chapter 100 — ten node types, five epistemic edge classes plus structural relations, full provenance.

**Update protocol**: populated incrementally as chapters are authored; merged and reconciled continuously; audited per Chapter 103.

**Examples of graph content**: the node `concept:speciation` connects to mechanisms (reproductive isolation, divergent selection), taxa (ring species, *Anolis* radiations), studies ( Grants' finch work, *Rhagoletis* host-race studies), theories (biological species concept, punctuated equilibrium), and geological events (island formation, climate-driven range shifts). The node `mechanism:genetic_drift` connects to models (Wright-Fisher, coalescent), concepts (effective population size, neutral theory), and studies (founder-effect observations, bottleneck analyses). The graph's value is that these connections are typed — `speciation --caused_by--> reproductive_isolation` is a causal edge; `speciation --correlates_with--> geographic_isolation` is correlational; the distinction is preserved.

## 8. Relationship Between Databases and Prose

The databases are not separate from the prose; they are its structured backbone. The relationship works in both directions:

- **Prose → databases**: chapters reference database records for structured facts (dates, classifications, parameters) rather than duplicating them. A chapter on speciation cites the organism database for taxon names and the fossil database for fossil evidence; it does not re-list every fossil.
- **Databases → prose**: database records link back to the chapters that discuss them, enabling navigation from a taxon or researcher to the relevant prose.

This bidirectional linkage ensures consistency: a taxonomic revision in the database is reflected in every chapter that references it, and a chapter's claims are traceable to their structured data sources.

### 8.1 Integration with external resources

The corpus does not attempt to replicate external databases; it references them. Organism records carry NCBI Taxonomy IDs, PBDB occurrence IDs, and Ensembl genome accessions; fossil records carry PBDB IDs; citation records carry DOIs. Where the corpus derives data from an external source — e.g., a divergence-time estimate from TimeTree, a phenotype from Morphobank — the provenance records the external source and retrieval date. This keeps the corpus's databases manageable (they catalog *what the corpus discusses*, not *all of biology*) while preserving traceability to the authoritative external records.

### 8.2 Conflict between corpus and external sources

When external databases conflict with corpus claims — e.g., a taxonomy revision reclassifies a genus the corpus discusses, or a new fossil overturns a claimed transitional series — the corpus documents the conflict rather than silently updating. The claim is revised if warranted, the revision is logged, and the knowledge graph records the change. If the conflict is unresolved (e.g., taxonomic debate), both classifications are presented with their evidence.

## 9. Update and Revision Tracking

### 9.1 Document-level tracking

Every document carries version metadata: version number, creation date, last-updated date, changelog, and status (DRAFT → REVIEW → PUBLISHED → SUPERSEDED). Major revisions bump the version; minor corrections are logged in the changelog. Superseded documents are retained for historical reference but marked as such.

### 9.2 Database-level tracking

Each database maintains its own changelog: records added, modified, or deleted, with dates and justifications. Database versions are snapshot at each corpus edition, so that the 2026 edition's databases remain queryable even after 2029 updates.

### 9.3 Cross-component consistency

When a fact changes — a taxonomic revision, a retracted study, a corrected date — the update propagates through all components: the database record is updated, dependent chapters are flagged for revision, knowledge-graph edges are reclassified if necessary, and the changelog records the propagation. The QA framework (Chapter 103) audits that propagation is complete.

## 10. Navigation Aids for Readers

The architecture supports multiple reader navigation patterns:

- **Linear reading**: the parts and chapters in sequence, for comprehensive study.
- **Topical browsing**: the master index and cross-references for readers seeking specific topics.
- **Concept-first navigation**: dependency maps for readers who want to understand prerequisites before diving in.
- **Database lookup**: direct queries to the structured databases for specific facts (taxon classifications, researcher contributions, model parameters).
- **Graph exploration**: the knowledge graph for readers who want to see relationships visually.
- **Evidence-first navigation**: filtering by evidence label — a reader can ask "show me only ESTABLISHED claims about speciation" or "show me all HYPOTHESIS-labeled claims in human evolution," which is only possible because evidence labels are structured metadata rather than prose qualifiers.

## 11. Index Entry Format and Metadata Standards

Every indexable unit — chapter, topic document, database record, glossary term, knowledge-graph node — has a standardized index entry. The entry format ensures that search, browsing, and auditing all operate on the same metadata.

**Index entry fields**: `entry_id` (stable identifier), `entry_type` (chapter, topic, database_record, glossary_term, kg_node, figure, table), `title`, `primary_location` (file path or database table), `parent_index_node` (where it sits in the master index), `keywords` (controlled vocabulary terms), `evidence_labels` (aggregate of contained claims), `last_verified`, `version`, `related_entries` (cross-references), `coverage_status`.

**Metadata standards**: keywords are drawn from the controlled vocabulary (Part 25) where possible; free-text keywords are permitted but flagged for vocabulary review; dates use ISO 8601; identifiers are opaque and stable (never reused); version strings follow semantic versioning (major.minor.patch) where major = structural change, minor = content addition, patch = correction.

The index is generated from document frontmatter and database schemas, not maintained by hand — this ensures the index cannot drift from the actual content. A build step parses all frontmatter, validates against the schema, and emits the index; broken or missing metadata is a build error, not a silent omission.

## 12. Search, Retrieval, and Query Interfaces

The architecture supports three query interfaces:

- **Human browsing**: the master index rendered as a navigable tree; cross-references as hyperlinks; the glossary as an A–Z lookup; databases as browsable tables.
- **Full-text search**: keyword and semantic search across all prose, with filters by part, evidence label, and date.
- **Structured query**: direct queries against the databases and knowledge graph — "all taxa with fossil records in the Burgess Shale," "all researchers who contributed to neutral theory," "all ESTABLISHED causal edges into adaptation."

All three interfaces resolve to the same underlying data; a search result links to the authoritative location (prose chapter, database record, or graph node) rather than duplicating content. Search results carry evidence labels so that users can see at a glance whether a hit is ESTABLISHED, EMERGING, or HYPOTHESIS.

### 12.1 Accessibility and usability

The architecture is designed for multiple user types: the specialist seeking a specific gene's evolutionary history; the educator preparing a course; the student encountering evolutionary biology for the first time; the researcher checking a claim's provenance; the tool builder ingesting the corpus programmatically. Accessibility features include: plain-language summaries alongside technical content where appropriate; consistent navigation patterns across all parts; screen-reader-compatible structure; and multiple pathways to the same information (index, search, cross-reference, graph) so that no single point of failure blocks access.

## 13. Long-Term Preservation and Migration

A corpus designed to be cited and taught from must outlive its original formats. The architecture specifies preservation and migration policies:

- **Format durability**: canonical content is stored in plain-text markdown with YAML frontmatter — formats readable without proprietary software and likely to remain parseable for decades. Databases are stored in open formats (SQLite, CSV, JSON) rather than proprietary binaries.
- **Snapshot policy**: each corpus edition produces an immutable snapshot — a versioned archive of all documents, databases, and the knowledge graph — stored redundantly. Prior editions remain accessible so that citations to "the 2026 edition" remain valid.
- **Migration protocol**: when formats or schemas change, migration scripts transform old data to new formats with validation; the migration is logged and reversible where feasible.
- **External dependency management**: the corpus depends on external databases (GenBank, PBDB, etc.) that may change or disappear; critical external data is mirrored or accessioned locally where licensing permits, with provenance recorded.
- **Identifier stability**: all internal IDs (domain_ids, citation IDs, taxon IDs) are opaque and never reused, ensuring that references remain valid across editions.

## 14. Appendices, Indices, and Back Matter

The corpus's back matter is itself part of the architecture:

- **Master index**: the full hierarchical index rendered for browsing.
- **Glossary**: the controlled vocabulary in A–Z form (Part 25).
- **Citation index**: alphabetical and chronological lists of all sources.
- **Taxon index**: all organisms mentioned, with chapter references.
- **Researcher index**: all scientists mentioned, with contributions.
- **Subject index**: cross-cutting topics linking to all relevant chapters.
- **QA report**: the edition's quality-assurance summary (Chapter 103 §11).
- **Changelog**: what changed in this edition and why.

These indices are generated from the structured data, not maintained separately — the same metadata that powers search powers the printed indices, ensuring consistency.

## 15. Summary

The knowledge architecture is the corpus's skeleton. Its master index provides the map; its hierarchy provides the structure; its databases provide the authoritative facts; its cross-references provide the connections; and its version tracking provides the memory. The architecture does not contain the science — the chapters do — but it ensures that the science is findable, consistent, traceable, and maintainable. A well-architected corpus is a living reference work; a poorly architected one is a pile of documents.

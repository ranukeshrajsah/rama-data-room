---
domain_id: EV-XXIII-100
title: Integrated Evolutionary Knowledge Graph — Specification and Content Overview
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-gov
keywords: [knowledge graph, provenance, causal edges, evidence labels, lineage tracing, corpus architecture]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED, HISTORICAL]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/24_INTEGRATION_GOVERNANCE_AND_QUALITY/100_integrated_evolutionary_knowledge_graph.md
document_type: document
last_reviewed: 2026-11-25
---

# Integrated Evolutionary Knowledge Graph — Specification and Content Overview






## Abstract

The Integrated Evolutionary Knowledge Graph (IEKG) is the machine-readable backbone of the Evolutionary Biology corpus. It stores every significant claim, mechanism, organism, gene, fossil, geological event, researcher, theory, model, and study as typed nodes connected by typed, provenance-bearing edges. This chapter specifies the schema: the canonical node types, the edge typology, and — most critically — the mandatory distinction between five epistemic relations: causal influence, correlational co-occurrence, historical sequence, theoretical prediction, and unresolved hypothesis. Because evolutionary biology routinely conflates these relations (a pattern is not a mechanism; a sequence is not a cause), every edge must carry both an epistemic predicate class and an evidence label drawn from the corpus's ten-category evidence system. The chapter then enumerates ten canonical causal chains — from mutation to adaptation and from predation to arms races — that serve as validation examples: each chain is specified as a node-and-edge subgraph whose structure can be checked mechanically against the full corpus. Finally, the provenance model is specified: every edge records the evidential basis (direct observation, experimental demonstration, comparative pattern, genomic inference, theoretical derivation, or expert synthesis), the governing source files, the confidence tier, and the last-verification timestamp. The IEKG does not replace narrative chapters; it indexes them, exposes their internal structure, and enables cross-chapter, cross-domain queries that no single chapter can answer.

## Keywords

knowledge graph, provenance, causal epistemology, evidence labels, speciation chains, corpus architecture

## 1. Purpose and Scope

### 1.1 What the knowledge graph is for

A ~500,000-word corpus is too large for a reader to hold its structure in working memory. Questions such as "which chapters argue that gene duplication drives novelty versus drift?", "what is the full evidence trail for endosymbiosis?", or "which claims are supported only by comparative inference?" cannot be answered by search alone. The IEKG exists to answer them. It is a structured index of *relationships*, not a substitute for prose: every node and edge points back to the corpus documents in which the underlying claims are argued at length.

The graph serves four operational functions:

1. **Provenance.** Any assertion in the corpus can be traced to its supporting sources, models, or observations.
2. **Consistency.** Contradictory claims across chapters are made visible as competing edges between the same nodes, rather than discovered accidentally.
3. **Navigation.** Readers and downstream tools can traverse "related concept," "mechanism of," "evidence for," and "instance of" relations.
4. **Audit.** The quality-assurance framework (Chapter 103) uses the graph to verify coverage: every required concept must appear as a node, and every mandated chain must appear as a connected subgraph.

### 1.2 Design principles

Four principles govern every design decision in this chapter:

- **Epistemic honesty.** An edge's relation type declares *what kind of claim* it makes, never merely *that two things are related*. Correlation is stored as correlation and can never be silently promoted to causation.
- **Provenance completeness.** No edge exists without at least one evidence record. Edges that cannot be sourced are hypotheses, and hypotheses are stored under a dedicated predicate class with mandatory evidence labels.
- **Composability.** All ten canonical chains (Section 6) must be expressible in the schema without special-case node types. If a chain requires a hack, the schema is wrong.
- **Bidirectional tractability.** Every edge is traversable from both endpoints, and every node supports both inbound and outbound queries.

### 1.3 Relationship to other corpus components

The graph is specified here; its content is populated incrementally by the chapters of Parts 2–23. The glossary (Part 25) supplies canonical node names. The evidence-classification system (Chapter 101) supplies the label vocabulary. The source-and-reference architecture (Chapter 102) supplies the source identifiers that edge provenance records must cite. The quality-assurance framework (Chapter 103) specifies how graph integrity is audited.

## 2. Node Types

The graph uses ten node types. Each node has a stable identifier (e.g., `concept:adaptive-radiation`, `taxon:archaea`), a canonical label from the controlled vocabulary, a definition pointer to the glossary, and an evidence profile.

### 2.1 Concept nodes

**Concepts** are general theoretical constructs: natural selection, genetic drift, the founder effect, convergent evolution, punctuated equilibrium, molecular clocks, evolutionary developmental biology (evo-devo), exaptation, heterochrony, neutral theory. A concept node is the anchor for chapter-level discussion and typically has the highest connectivity in the graph.

**Node requirements:** canonical name; short definition; primary chapter locations; optional controversy flag if interpretations differ across the corpus.

### 2.2 Mechanism nodes

**Mechanisms** are causal processes that produce evolutionary change: mutation, recombination, gene conversion, transposition, natural selection of specific kinds (directional, stabilizing, disruptive), genetic drift, migration, non-random mating, horizontal gene transfer, endosymbiotic gene transfer, sexual selection, kin selection, niche construction, frequency-dependent selection.

Mechanism nodes differ from concept nodes in that they denote *processes with causal structure*, and therefore must have outgoing causal edges to their effects. A mechanism node with no documented causal outputs is flagged by QA as under-specified.

### 2.3 Taxon nodes

**Taxa** are named biological groups at any rank: species (e.g., *Anolis* lizards), genera, families, phyla, domains (Bacteria, Archaea, Eukarya), and higher clades. Taxon nodes carry attributes: rank, parent clade, divergence estimates where relevant, and key fossil or molecular evidence.

Taxa are never used as shorthand for "the lineage of X" in causal edges unless the lineage itself is modeled as a node type (§2.4). This prevents category errors such as treating "mammals" as a mechanism.

### 2.4 Lineage and population nodes (genes/proteins and genomes)

**Gene/protein nodes** represent specific loci or molecules: *FOXP2*, opsin genes, *Hox* clusters, globins, cytochrome *c*, mitochondrial genomes. Attributes include chromosome/position, protein function, known paralogs/orthologs, and expression domains where relevant.

**Fossil nodes** represent specific fossil taxa, specimens, or Lagerstätten: *Tiktaalik*, the Burgess Shale fauna, Ediacaran biota, Archaeopteryx, *Australopithecus* specimens. Attributes include age, locality, preservation quality, and taxonomic assignment confidence.

### 2.5 Geological-event nodes

**Geological events** are dated physical events: the Great Oxidation Event, Snowball Earth episodes, end-Permian and end-Cretaceous mass extinctions, asteroid impacts, flood basalt provinces, oxygenation of the oceans, Cambrian explosion interval, assembly and breakup of supercontinents (Pangaea, Rodinia), Neoproterozoic oxygenation pulses.

These nodes are essential because macroevolutionary explanations routinely invoke them; the graph must allow explicit edges from geological events to selection pressures, extinction pulses, and diversification events.

### 2.6 Researcher nodes

**Researchers** are the individuals whose contributions the corpus documents: Darwin, Wallace, Mendel, Fisher, Wright, Mayr, Dobzhansky, Haldane, Kimura, Gould, Eldredge, Margulis, Woese, King, Futuyma, Carroll, etc. Attributes include nationality/period, primary contribution(s), and key publications. Researcher nodes support "who proposed X" queries and chronology checks.

### 2.7 Theory, model, and study nodes

**Theory nodes** represent large explanatory frameworks: modern synthesis, neutral theory, punctuated equilibrium, extended evolutionary synthesis, gene-centered view, multilevel selection theory. They aggregate claims rather than processes.

**Model nodes** represent mathematical or computational models: Wright-Fisher, diffusion models, coalescent theory, phylogenetic comparative methods, individual-based simulations, adaptive dynamics, Red Queen models. Models are critical epistemic markers: they produce *predictions and possibilities*, not historical facts.

**Study nodes** represent landmark empirical investigations: Grants' *Geospiza* beak work, Lenski's long-term *E. coli* experiment, peppered moth industrial melanism studies, *Anolis* adaptive radiation studies, endosymbiosis evidence compilations, Denisovan genome analyses. Study nodes anchor evidence edges: "study S demonstrates E" edges connect studies to claims.

## 3. Edge Types and the Required Epistemic Distinctions

This section is the heart of the graph specification. Edges fall into five epistemic classes plus a small set of structural relations. The class assignment is mandatory and may not be inferred from the endpoint types alone.

### 3.1 Causal edges

A **causal edge** asserts that variation in the source produces, or contributes to producing, variation in the target, under specified conditions. Formally: source S has a causal influence on target T such that intervening on S (or its proxy) would change the distribution of T.

Required attributes: `mechanism` (how the influence operates, in prose or controlled vocabulary), `conditions` (taxa, environments, time scales where the influence holds), `evidence_label`, `strength` (ESTABLISHED, STRONG, PROVISIONAL).

Examples: `gene_mutation --causes--> genetic_variation`; `selection_pressure --causes--> allele_frequency_change`; `reproductive_isolation --causes--> speciation` (with `conditions: sufficient duration and no gene flow`); `endosymbiont_integration --causes--> organelle_evolution`.

Causal edges must never be asserted on correlational grounds alone. If the corpus has only a correlational association, the edge must be typed `correlates_with` or, where a mechanism is hypothesized but untested, `hypothesized_cause` (see §3.5).

### 3.2 Correlational edges

A **correlational edge** asserts statistical association between two nodes without a demonstrated causal mechanism. Examples: body size correlates with extinction risk across marine invertebrates during mass extinctions; GC content correlates with thermal habitat in bacteria; morphological disparity correlates with taxonomic richness in the Phanerozoic.

Correlational edges are legitimate and necessary — most macroevolutionary patterns are correlational — but they carry a mandatory warning attribute: `causal_status: unknown | contested | refuted | partially_explained`. A correlational edge may never be upgraded to causal without a mechanism citation.

### 3.3 Historical-sequence edges

A **historical-sequence edge** asserts temporal precedence or documented succession without asserting mechanism: "X occurred before Y" or "X was followed by Y in the lineage." Examples: `end_permian_extinction --preceded_by--> end_triassic_radiation`; `origin_of_eukaryotes --preceded_by--> origin_of_mitochondria` is *wrong* as stated (the correct sequence is mitochondria *before* crown eukaryotes — the graph must encode the direction correctly); `glaciation episodes --interleaved_with--> hominin dispersals`.

Historical-sequence edges support ordering claims and chronology audits. They must carry a temporal scope (`before`, `during`, `after`, `contemporaneous`) and a dating basis (radiometric, biostratigraphic, molecular-clock, relative).

### 3.4 Theoretical-prediction edges

A **prediction edge** links a model or theory node to a claim about what *should* be observed if the theory is correct. Examples: neutral theory predicts that molecular divergence should correlate with generation time and effective population size; Red Queen models predict fluctuating selection coefficients; phylogenetic comparative methods predict correlated trait evolution under Brownian motion.

Prediction edges are directional: `model --predicts--> empirical_pattern`. They are distinct from causal edges because the model does not claim the mechanism operates in nature; it claims that *if* the mechanism operates, the pattern follows. Prediction edges support consistency checking: if a corpus chapter states the pattern is observed but the model was abandoned, the edge is flagged.

### 3.5 Hypothesis edges

A **hypothesis edge** asserts a proposed causal or historical relationship that is active but unproven. Attributes: `hypothesis_status` (active, contested, refuted, superseded), `testability` (falsifiable statement or program), and mandatory `evidence_label` of HYPOTHESIS or lower.

Examples: `horizontal_gene_transfer --hypothesized_role_in--> eukaryogenesis` (partially supported but debated); `punctuated_equilibrium --hypothesized_explanation_for--> morphological_gaps_in_fossil_record` (testable via fossil completeness analyses).

Hypothesis edges are the graph's primary mechanism for representing scientific openness. A chapter that presents an idea as established must not rest on hypothesis edges; the QA framework checks this.

### 3.6 Structural edges

Beyond epistemic edges, the graph uses structural relations: `is_a`/`part_of` (taxonomy and composition), `instance_of` (fossil specimen → taxon), `evidenced_by` (claim → study or data source), `located_in` (fossil → locality), `authored_by` (study → researcher), `discussed_in` (any node → corpus chapter), `synonym_of` (terminology), and `supersedes`/`refuted_by` (theory revision history).

## 4. Provenance and Evidence-Label Requirements

Every epistemic edge carries a **provenance record**:

- `evidence_label`: one of the ten corpus labels (Chapter 101), at minimum EMERGING for causal edges.
- `evidence_class`: which of the ten categories (direct observation, experiment, historical reconstruction, comparative, genomic inference, theoretical, accepted explanation, hypothesis, contested, speculative).
- `sources`: identifiers into the citation database (Chapter 102), including primary papers, reviews, databases, or corpus chapter sections.
- `confidence`: HIGH / MEDIUM / LOW, assigned by the chapter author and audited.
- `last_verified`: date of the most recent source check.
- `contested_by`: pointers to edges or nodes that assert a competing claim, where applicable.

Rules: (1) A causal edge requires at least one source of class experiment, direct observation, or accepted explanation; comparative-only support caps the label at EMERGING and forces `causal_status: partially_explained` on any correlational companion. (2) Model-derived edges must cite the model node. (3) Every `hypothesized_cause` edge must name the discriminating test that would resolve it. (4) Edges derived from a single study carry a `single_source: true` flag until corroborated.

## 5. Canonical Edge Patterns

The following predicate vocabulary is canonical; chapter authors should use it rather than inventing synonyms:

- `mutates_into`, `recombines_with`, `duplicates_into`
- `influences` (weak causal), `causes` (strong causal), `constrains`
- `correlates_with`, `anti_correlates_with`
- `precedes`, `follows`, `overlaps_in_time`, `replaces`
- `predicts`, `is_predicted_by`
- `hypothesized_cause_of`, `hypothesized_consequence_of`
- `evidenced_by`, `contradicted_by`, `consistent_with`
- `is_a`, `part_of`, `instance_of`, `synonym_of`
- `authored_by`, `discussed_in`, `located_in`

## 6. The Ten Canonical Chains

The graph is validated against ten canonical chains that every complete corpus must represent. Each is specified as a sequence of nodes and required edge types. These chains appear throughout Parts 3–15; the QA coverage audit (Chapter 103) checks that each is instantiated with at least the minimum edge structure below.

### 6.1 Mutation → genetic variation → selection → adaptation

Nodes: `mechanism:mutation`, `concept:genetic_variation`, `mechanism:selection`, `concept:adaptation`. Required edges: `mutation --causes--> genetic_variation` (ESTABLISHED); `selection --acts_on--> genetic_variation` (ESTABLISHED); `selection --causes--> adaptation` (ESTABLISHED, with `conditions` noting sufficient time and heritability). Companion correlational edges may link specific traits to fitness components but must not substitute for the causal core.

### 6.2 Drift → allele-frequency change → divergence

Nodes: `mechanism:genetic_drift`, `concept:allele_frequency_change`, `concept:population_divergence`. Required edges: `drift --causes--> allele_frequency_change` (ESTABLISHED); `allele_frequency_change --accumulates_into--> divergence` (EMERGING-to-ESTABLISHED depending on timescale); companion edge `effective_population_size --modulates--> drift_strength` (causal, well-supported). Neutral-theory model nodes attach via prediction edges to observed divergence patterns.

### 6.3 Isolation → reproductive isolation → speciation

Nodes: `concept:geographic_isolation` (and sibling mechanisms: temporal, behavioral, mechanical, gametic), `concept:reproductive_isolation`, `concept:speciation`. Required edges: `isolation --promotes--> divergence` (causal-conditional); `divergence --produces--> reproductive_isolation` (EMERGING; strength varies by taxon and mechanism); `reproductive_isolation --constitutes--> speciation` under the biological species concept, with a `concept:species_concept` qualifier node because alternative concepts (phylogenetic, morphological, ecological) change the endpoint definition. This chain is the canonical example of why qualifier nodes matter.

### 6.4 Gene duplication → functional divergence → innovation

Nodes: `mechanism:gene_duplication` (whole-genome, segmental, tandem), `concept:paralogs`, `concept:functional_divergence`, `concept:novelty`. Required edges: `duplication --causes--> paralog_pair` (ESTABLISHED); `paralogs --diverge_via--> functional_divergence` (causal, mechanisms: subfunctionalization, neofunctionalization, dosage effects); `functional_divergence --enables--> novelty` (EMERGING; novelty itself is a contested construct — a `concept:novelty` node carries a controversy flag). Examples instantiated: *Hox* cluster duplications in vertebrates, opsin duplication in primates.

### 6.5 Photosynthesis → oxygenation → environmental transformation → diversification

Nodes: `mechanism:oxygenic_photosynthesis` (originating in cyanobacteria), `event:great_oxidation_event`, `event:neoproterozoic_oxygenation`, `concept:aerobic_metabolism`, `concept:ozone_layer_formation`, `concept:diversification_of_complex_life`. Required edges include `photosynthesis --causes--> atmospheric_oxygen_rise` (ESTABLISHED for the GOE attribution, though timing debates attach as contested edges); `oxygen_rise --enables--> aerobic_metabolism` (ESTABLISHED); `oxygen_rise --enables--> ozone_layer` (ESTABLISHED); `oxygenation --precedes--> eukaryotic_diversification` (historical sequence + enabling causal claim, labeled EMERGING where the causal contribution is debated). This chain deliberately mixes causal and sequence edges — the graph must keep them distinct.

### 6.6 Endosymbiosis → organelles → eukaryotic evolution

Nodes: `mechanism:endosymbiosis`, `organelle:mitochondrion`, `organelle:plastid`, `domain:eukarya`, `mechanism:gene_transfer_to_nucleus`. Required edges: `endosymbiosis --produces--> mitochondria` (ESTABLISHED); `secondary_endosymbiosis --produces--> plastids` (ESTABLISHED); `endosymbiotic_integration --causes--> eukaryotic_complexity` (EMERGING — a major contested claim); `gene_transfer --causes--> nuclear_genome_mosaicism` (ESTABLISHED). Margulis's historical role attaches via researcher nodes and `authored_by`/`discussed_in` edges.

### 6.7 Developmental regulation → morphological variation → evolutionary change

Nodes: `concept:gene_regulatory_networks`, `concept:cis_regulatory_evolution`, `concept:heterochrony`, `concept:phenotypic_plasticity`, `concept:morphological_evolution`. Required edges: `regulatory_change --causes--> morphological_variation` (EMERGING-to-ESTABLISHED; evidence from *Hox* and *Pitx1* systems); `morphological_variation --subject_to--> selection` (ESTABLISHED); `developmental_constraint --modulates--> evolvability` (EMERGING; evo-devo's contribution to the Extended Evolutionary Synthesis is a contested theoretical node). This chain links Parts 8 and 4 explicitly.

### 6.8 Predation → reciprocal selection → arms races

Nodes: `concept:predator-prey_interaction`, `mechanism:reciprocal_selection`, `concept:arms_race`, `concept:aposematism`, `concept:mimicry`, `concept:trait_escalation`. Required edges: `predation --exerts--> selection_pressure` (ESTABLISHED); `reciprocal_selection --drives--> trait_escalation` (ESTABLISHED as a mechanism class; specific instances vary); `arms_race --produces--> aposematism/mimicry` (EMERGING, frequency-dependent). Red Queen model nodes attach via prediction edges to observed fluctuations in resistance/virulence traits.

### 6.9 Environmental change → selection pressure → adaptation or extinction

Nodes: `event:climate_change` (multiple instances), `event:mass_extinction`, `mechanism:natural_selection`, `concept:adaptation`, `concept:extinction`, `concept:trait_shift`. Required edges: `environmental_change --alters--> selection_regime` (causal-conditional); `selection_regime --causes--> adaptation` where populations persist, `--causes--> extinction` where they do not (both ESTABLISHED as mechanisms; specific event outcomes are empirical per-case edges). Mass-extinction nodes connect to selectivity patterns (body size, geographic range, larval mode) via correlational edges with `causal_status: partially_explained`.

### 6.10 Cultural transmission → gene-culture interaction → human evolution

Nodes: `mechanism:cultural_transmission`, `concept:gene-culture_coevolution`, `concept:demic_diffusion`, `taxon:homo_sapiens`, `concept:lactase_persistence` (canonical example). Required edges: `cultural_practice --exerts--> selection_on_genes` (ESTABLISHED for lactase persistence); `gene_culture_interaction --causes--> human_adaptation` (ESTABLISHED for documented cases; EMERGING for broader claims); `cultural_transmission --accelerates--> phenotypic_evolution` (EMERGING). This chain is the bridge to Part 14 and carries the strictest provenance requirements because gene-culture claims are frequently overstated in popular accounts.

## 7. Graph Population Workflow

Population proceeds chapter by chapter. For each corpus document, the authoring agent (a) extracts candidate nodes using the controlled vocabulary, (b) creates edges with full epistemic typing and provenance, (c) resolves node identifiers against the master index (Chapter 104), and (d) flags any claim that requires a node type not in this schema — schema extensions require governance approval, not ad-hoc creation. A merge tool reconciles independently authored subgraphs, deduplicating nodes by canonical identifier and surfacing edge conflicts for human or agent adjudication.

## 8. Query and Traversal Semantics

Supported query classes: (1) *mechanism queries* — "all documented causes of speciation"; (2) *evidence queries* — "all ESTABLISHED causal edges into adaptation"; (3) *chain queries* — "instantiate chain 6.6 with all supporting studies"; (4) *controversy queries* — "nodes with contested edges and their competing claims"; (5) *coverage queries* — "required nodes absent from the graph"; (6) *chronology queries* — "all events between 2.4 and 2.0 Ga with outgoing causal edges." Traversal respects epistemic classes: expanding along `causes` edges yields only causal claims; expanding along `correlates_with` never silently upgrades.

### 8.1 Example queries in detail

A **mechanism query** such as "what causes reproductive isolation?" returns all edges targeting `concept:reproductive_isolation` where predicate ∈ {causes, influences, hypothesized_cause_of}, grouped by evidence class. The answer distinguishes pre-zygotic mechanisms (habitat, behavioral, temporal, mechanical isolation — predominantly ESTABLISHED in model organisms) from post-zygotic mechanisms (hybrid inviability, hybrid sterility — EMERGING-to-ESTABLISHED depending on clade) and from cryptic-species genotyping evidence (comparative, labeled accordingly).

An **evidence query** such as "all ESTABLISHED causal edges into `concept:adaptation`" returns the corpus's backbone of well-supported evolutionary causation: selection on heritable variation, but also genetic accommodation, phenotypic plasticity canalization, and niche construction where the corpus has graded the evidence accordingly. The query output must include `chapter_refs` so a reader can descend from the edge to the argument, not just the claim.

A **chain query** instantiates a canonical chain and returns the full subgraph plus *all* supporting evidence edges — studies, models, and datasets — so the chain can be audited end-to-end. A **controversy query** returns nodes whose incident edges carry `contested_by` links, with the competing claims rendered side by side. A **coverage query** lists required nodes (from the Chapter 104 master index) that have no instantiated edges — the primary input to coverage audits. A **chronology query** reconstructs event sequences with dating confidence, which feeds the historical-chronology checks of Chapter 103.

### 8.2 Linkage to corpus databases

The graph is not a monolith; it links outward to the databases specified in Chapter 104. Taxon nodes resolve to the organism/lineage database; fossil nodes to the fossil/geological-event database and external repositories such as the Paleobiology Database; gene nodes to sequence repositories (GenBank/Ensembl); study nodes to the citation database; model nodes to the mathematical-model database; researcher nodes to the discovery database. Each link is typed (`resolved_in`, `mirrored_by`) so that graph queries can delegate detail lookups without duplicating content. This separation keeps the graph small enough to audit while preserving depth.

## 9. Node Attribute Schema in Detail

Every node carries a common envelope — `id`, `type`, `label`, `glossary_ref`, `definition`, `evidence_profile`, `controversy_flag`, `chapter_refs` — plus type-specific attributes. This section fixes the attribute sets so that independently authored subgraphs merge cleanly.

**Concept nodes** require: `scope` (molecular, organismal, population, macroevolutionary, or cross-scale); `discipline_home` (primary chapter); `alternative_labels` (synonyms mapped to the glossary); `stability` (core construct vs. contested framing). Example: `concept:species_concept` carries `stability: contested` and `alternative_labels: [biological, phylogenetic, morphological, ecological species concepts]` because the corpus explicitly treats species delimitation as concept-dependent.

**Mechanism nodes** require: `scale` (molecular, cellular, organismal, population, ecosystem); `directionality` (random vs. non-random with respect to fitness); `heritability` (whether the mechanism's output is heritable); `timescale_range`. Example: `mechanism:genetic_drift` has `directionality: random`, `heritability: yes (of allele frequencies, not direction)`, `timescale_range: generations to deep time (frequency-dependent)`.

**Taxon nodes** require: `rank`, `parent_id`, `divergence_estimate` (with dating method), `fossil_record_quality` (Lagerstätten-dependent, poor, moderate, rich), `molecular_data_availability`. Example: `taxon:archaea` carries `rank: domain`, `parent_id: null`, `divergence_estimate: ~3.5–4.0 Ga (deep, poorly resolved)`, `molecular_data_availability: high (single-cell genomics)`.

**Gene/protein nodes** require: `molecular_type` (protein-coding, rRNA, regulatory RNA, pseudogene), `known_paralogs`, `known_orthologs`, `expression_domain_summary`, `chromosomal_location` where applicable. Orthology/paralogy relations are first-class edges (`ortholog_of`, `paralog_of`) because they carry homology claims that downstream analyses depend on.

**Fossil nodes** require: `age` (with uncertainty), `locality`, `preservation_type` (compression, permineralization, Lagerstätte, trace fossil), `taxonomic_confidence` (assigned, disputed, incertae sedis), `repository_accession` where the specimen is catalogued. Trace fossils and body fossils are distinguished because their evidential roles differ.

**Geological-event nodes** require: `age_range`, `duration`, `causes` (the physical driver), `magnitude_metrics` (e.g., extinction percentage, atmospheric O₂ change), `dating_method`. The Great Oxidation Event carries `age_range: 2.4–2.0 Ga`, `duration: uncertain (possibly pulsed)`, `causes: oxygenic photosynthesis exceeding sinks`, `magnitude_metrics: atmospheric O₂ rise to ~1–10% PAL`, `dating_method: sulfur isotope chemostratigraphy`.

**Researcher nodes** require: `active_period`, `institutional_affiliation` (historical), `primary_contributions` (controlled list linking to theory/mechanism/study nodes), `key_publications` (citation-database identifiers). Researchers are not ranked by importance; the node exists to anchor attribution edges.

**Theory nodes** require: `scope`, `founding_publications`, `current_status` (mainstream, minority, contested, historical), `key_proponents` (researcher node IDs), `superseded_by` where applicable. **Model nodes** require: `model_class` (analytical, simulation, statistical), `assumptions` (explicit list — this is where drift models record panmixia and constant population size), `free_parameters`, `predictions_generated` (edge targets), `validation_status`. **Study nodes** require: `design` (observational, experimental, comparative, genomic, paleontological), `sample_scope`, `key_finding_claim` (edges to the claims it supports), `replication_status`, `year`, `venue_tier`.

## 10. Worked Example: Subgraph for the Endosymbiosis Chain

To make the schema concrete, consider the instantiated subgraph for canonical chain 6.6 (endosymbiosis → organelles → eukaryotic evolution). The following is the intended minimal instantiation; chapters may add supporting nodes and evidence edges.

Nodes: `mechanism:endosymbiosis` (type mechanism, scale: cellular); `event:mitochondrial_endosymbiosis` (fossil/genomic-anchored event node, age ~1.5–2.0 Ga, dating: molecular clock + geochemistry, `dating_method: molecular_clock`); `organelle:mitochondrion`; `event:plastid_endosymbiosis` (primary, in Archaeplastida; secondary events in euglenids, chromalveolates per current consensus); `organelle:plastid`; `mechanism:gene_transfer_to_nucleus` (endosymbiotic gene transfer, EGT); `domain:eukarya`; `concept:eukaryotic_complexity`; `study:mitochondrial_genome_mosaicism` (genomic evidence: mitochondria retain bacterial-type ribosomes, cardiolipin, division by fission); `study:plastid_three_membranes` (structural evidence of secondary endosymbiosis); `researcher:margulis` (Sagan, 1967; *Origin of Eukaryotic Cells*, 1981).

Edges (epistemic class in parentheses):

- `event:mitochondrial_endosymbiosis --produces(causal, ESTABLISHED)--> organelle:mitochondrion` — supported by `evidenced_by` edges to `study:mitochondrial_genome_mosaicism` and geochemical proxies for rising O₂.
- `event:plastid_endosymbiosis --produces(causal, ESTABLISHED)--> organelle:plastid`; `organelle:plastid --exhibits--> three_membrane_structure` linking to `study:plastid_three_membranes` (correlational→mechanistic via membrane-trafficking models).
- `mechanism:endosymbiosis --causes(causal, ESTABLISHED)--> organelle:mitochondrion` and `--> organelle:plastid` (the general mechanism node to its products).
- `mechanism:gene_transfer_to_nucleus --causes(causal, ESTABLISHED)--> nuclear_genome_mosaicism` — ESTABLISHED by comparative genomics: hundreds of genes of clear α-proteobacterial (mitochondrial) and cyanobacterial (plastid) ancestry now reside in the nucleus.
- `organelle:mitochondrion --precedes(historical_sequence, ESTABLISHED)--> crown_eukaryote_diversification` — temporal ordering from molecular clocks and geochemical biomarkers; labeled sequence, not mechanism.
- `endosymbiotic_integration --hypothesized_cause_of(hypothesis, EMERGING)--> eukaryotic_complexity` — the claim that endosymbiosis *caused* eukaryotic complexity (internal membranes, nucleus, cytoskeleton) is actively debated; the discriminating tests involve whether pre-endosymbiotic archaeal hosts already possessed membrane-trafficking machinery (Asgard archaea evidence, EMERGING).
- `researcher:margulis --authored_by_reverse--> theory:endosymbiotic_theory`; `theory:endosymbiotic_theory --discussed_in--> chapter_10_sections` etc.

This example illustrates three disciplines enforced by the schema: (1) sequence vs. causation (`precedes` vs. `causes`); (2) evidence anchoring (`evidenced_by` to specific studies, not vague "scientists agree"); (3) hypothesis labeling for the contested complexity claim.

## 11. Serialization, Storage, and Versioning

The graph is stored as a set of JSON-Lines files, one per node type and one per edge class, plus an index file mapping canonical identifiers to chapter locations. Each record carries the full provenance block. A graph database (or even flat files plus a query layer) may back queries; the corpus ships the serialized form so that downstream tools can rebuild indexes.

**Versioning.** The graph is versioned per corpus release. Within a version, edges are immutable once QA-signed; revisions create new edge IDs and a `supersedes` link, preserving audit trails. Node merges (two identifiers discovered to denote the same entity) are recorded as `merge_event` records with timestamp and justification; downstream consumers must treat merged nodes as aliases thereafter.

**Edge promotion/demotion.** An edge's epistemic class may change between editions only through documented adjudication: e.g., a `hypothesized_cause` promoted to `causes` requires the evidence-label upgrade path in Chapter 101 §2 and a QA audit record. Demotion (e.g., a causal claim found to rest on a retracted study) follows the same path in reverse. The graph never silently rewrites history.

**Conflict representation.** Competing claims coexist as parallel edges distinguished by `edge_id` and `contested_by` cross-links. The UI/query layer may render a "majority view," but the store retains all claims with their evidence labels — the graph's job is faithful representation, not adjudication by fiat.

## 12. Graph Health Metrics

The QA framework tracks graph-specific metrics: node coverage (percentage of required nodes instantiated); edge density per node type; provenance completeness (percentage of edges with full provenance records); epistemic-class distribution (what fraction of edges are causal vs. correlational vs. hypothetical — a graph dominated by correlational edges may indicate under-developed mechanistic coverage); canonical-chain completeness (all ten chains instantiated); and contradiction coverage (whether known scientific controversies are represented as contested edges rather than absent). These metrics are reported alongside prose QA metrics so that the graph's health is visible as a first-class corpus component, not an afterthought.

## 13. Limitations and Open Problems

The graph cannot capture narrative argument, historiographic nuance, or the rhetorical structure of scientific debate; it complements rather than replaces prose. Edge weights for causal strength remain partly subjective. The hypothesis-edge lifecycle (how edges are promoted, demoted, or refuted over editions) requires a versioning protocol consistent with Chapter 103. Finally, the graph inherits all biases of the corpus's coverage: underrepresented taxa and regions produce sparse subgraphs, which QA must report rather than conceal.

Two further limitations deserve explicit statement. First, **temporal granularity**: the graph records *that* relationships hold but compresses the time course of evidence accumulation — the fact that endosymbiotic theory was heretical in 1967 and textbook consensus by 1990 is a historical-sequence fact stored on theory nodes, not a property the edge semantics natively express. Second, **quantitative edges**: the schema represents qualitative causal claims well but cannot natively encode effect sizes, confidence intervals, or phylogenetic-tree uncertainty; where quantitative claims matter (e.g., divergence-time estimates), the graph defers to study and model nodes that carry the numbers, and edges reference them rather than duplicating them. A future revision may add a `magnitude` attribute to causal edges, but only if a genuine query need is demonstrated — schema growth without demand produces maintenance debt.

## 14. Summary

The Integrated Evolutionary Knowledge Graph is the corpus's structured memory: ten node types, five epistemic edge classes plus structural relations, mandatory provenance records tied to the ten-category evidence system, and ten canonical chains that function as both content map and test suite. Its central discipline is the refusal to collapse correlation into causation, sequence into mechanism, or prediction into fact — distinctions on which the credibility of evolutionary biology itself rests.

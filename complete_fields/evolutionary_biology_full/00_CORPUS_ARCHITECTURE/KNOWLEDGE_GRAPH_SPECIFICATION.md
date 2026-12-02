---
domain_id: EV-00-005
title: Knowledge Graph Specification — Integrated Evolutionary Knowledge Graph (Chapter 100)
version: 0.1
status: DRAFT
created: 2026-11-25
last_updated: 2026-11-25
author_agent: evo-agent-arch
keywords: [knowledge graph, semantic network, evolutionary biology, nodes, edges, provenance, causal chains]
evidence_labels: [ESTABLISHED]
corpus_id: evolutionary_biology
corpus_path: complete_fields/evolutionary_biology_full/00_CORPUS_ARCHITECTURE/KNOWLEDGE_GRAPH_SPECIFICATION.md
document_type: document
last_reviewed: 2026-11-25
---

# Knowledge Graph Specification — Integrated Evolutionary Knowledge Graph

## Abstract

This document specifies the formal schema for the Integrated Evolutionary Knowledge Graph described in Chapter 100. The knowledge graph is the corpus's semantic backbone: a directed graph in which nodes represent evolutionary entities (concepts, mechanisms, taxa, genes, fossils, events, researchers, models, studies) and edges represent relationships between them (causal, correlational, historical, theoretical, hypothetical). Every edge carries an evidence label indicating the strength of the relationship, and every node carries provenance metadata linking it to the chapter(s) that discuss it. The specification defines node types, edge types, canonical example chains, provenance requirements, and query patterns. The goal is to make the corpus navigable by software — enabling automated consistency checking, cross-reference validation, and discovery of implicit connections — while remaining useful to human readers who consult it through the chapter files.

## Keywords

knowledge graph; semantic network; evolutionary biology; nodes; edges; provenance; causal chains

## 1. Design Rationale

### 1.1 Why a knowledge graph?

A 500,000-word corpus with 104 chapters contains thousands of implicit and explicit relationships. A reader who wants to trace the causal chain from "mutation" to "adaptation" must currently read multiple chapters and mentally integrate the connections. A knowledge graph makes these connections explicit and machine-traversable.

The graph serves three functions:

1. **Navigation:** Readers and software can traverse from any node to related nodes, discovering connections they might not have known to look for.
2. **Consistency checking:** Automated tools can verify that claims labeled `[ESTABLISHED]` in one chapter are not labeled `[HYPOTHESIS]` in another.
3. **Discovery:** Researchers can query the graph to find clusters of related concepts, identify gaps in coverage, and generate hypotheses.

### 1.2 Graph, not database

The knowledge graph is a semantic network, not a relational database. It prioritizes relationships over entities. A node's identity is defined by its connections, not by its attributes. This makes it well-suited to evolutionary biology, where understanding requires tracing causal chains and historical sequences rather than looking up isolated facts.

## 2. Node Types

### 2.1 Concept nodes

**Definition:** Abstract ideas or categories that are not tied to a specific organism, gene, or event.

**Examples:** natural selection, genetic drift, speciation, adaptation, fitness, homology, convergent evolution, punctuated equilibrium.

**Attributes:**
- `name`: canonical name (e.g., "natural selection")
- `definition`: concise definition (1–2 sentences)
- `domain_id`: pointer to the chapter(s) where the concept is developed
- `evidence_label`: the concept's epistemic status (usually `ESTABLISHED`)

### 2.2 Mechanism nodes

**Definition:** Specific causal processes that produce evolutionary change.

**Examples:** mutation, recombination, gene flow, genetic drift, natural selection, sexual selection, genetic bottleneck, founder effect, introgression, transposition.

**Attributes:**
- `name`: canonical name
- `mechanism_type`: one of `variation`, `inheritance`, `selection`, `drift`, `migration`, `mutation`
- `domain_id`: pointer to chapter(s)
- `evidence_label`: epistemic status

### 2.3 Taxon nodes

**Definition:** Named groups of organisms (species, genera, families, higher taxa).

**Examples:** *Homo sapiens*, *Pan troglodytes*, *Escherichia coli*, Aves, Mammalia, Metazoa, Viridiplantae.

**Attributes:**
- `name`: scientific name (italicized for species/genus)
- `rank`: taxonomic rank (species, genus, family, etc.)
- `parent_taxon`: edge to the parent taxon (if applicable)
- `domain_id`: pointer to chapter(s)

### 2.4 Gene nodes

**Definition:** Specific genes or gene families.

**Examples:** *Hox* genes, *FOXP2*, *AMY1*, *CCR5*, globin genes, opsin genes.

**Attributes:**
- `name`: gene name
- `function`: brief functional description
- `organism`: organism(s) where the gene is found
- `domain_id`: pointer to chapter(s)

### 2.5 Fossil nodes

**Definition:** Specific fossils or fossil taxa.

**Examples:** *Archaeopteryx*, *Tiktaalik*, *Australopithecus afarensis*, Burgess Shale fauna, Ediacaran biota.

**Attributes:**
- `name`: fossil name
- `age`: geological age
- `location`: geographic location
- `domain_id`: pointer to chapter(s)

### 2.6 Event nodes

**Definition:** Specific historical events in evolutionary history.

**Examples:** endosymbiosis of mitochondria, Cambrian explosion, K–Pg extinction, Great Oxidation Event, origin of life, colonization of land by plants.

**Attributes:**
- `name`: event name
- `date`: approximate date (geological or absolute)
- `domain_id`: pointer to chapter(s)

### 2.7 Researcher nodes

**Definition:** Scientists who made significant contributions to evolutionary biology.

**Examples:** Charles Darwin, Alfred Russel Wallace, Gregor Mendel, Ronald Fisher, J.B.S. Haldane, Sewall Wright, Theodosius Dobzhansky, Ernst Mayr, Motoo Kimura, Stephen Jay Gould, Niles Eldredge, Lynn Margulis.

**Attributes:**
- `name`: full name
- `birth_year`, `death_year`: lifespan
- `domain_id`: pointer to chapter(s) where the researcher is discussed

### 2.8 Model nodes

**Definition:** Mathematical or computational models used in evolutionary biology.

**Examples:** Hardy–Weinberg equilibrium, Wright–Fisher model, coalescent theory, Price equation, Lande equation, replicator dynamics, adaptive dynamics, individual-based models.

**Attributes:**
- `name`: model name
- `type`: `mathematical`, `simulation`, `statistical`
- `domain_id`: pointer to chapter(s)

### 2.9 Study nodes

**Definition:** Specific empirical studies or experiments.

**Examples:** Lenski's LTEE, Grants' Darwin's finch studies, industrial melanism studies, ancient DNA analyses of Neanderthals.

**Attributes:**
- `name`: study name
- `authors`: lead author(s)
- `year`: publication year
- `domain_id`: pointer to chapter(s)

## 3. Edge Types

### 3.1 Causal edges

**Definition:** Edges representing direct causal relationships.

**Subtypes:**
- `causes`: A directly causes B (e.g., mutation causes variation).
- `enables`: A makes B possible (e.g., recombination enables adaptation by breaking down linkage disequilibrium).
- `inhibits`: A prevents or reduces B (e.g., purifying selection inhibits deleterious mutations).

**Evidence labels:** Usually `ESTABLISHED` for well-understood mechanisms; `HYPOTHESIS` for proposed causal links.

**Example:** `mutation` --[causes]--> `genetic-variation` [ESTABLISHED]

### 3.2 Correlational edges

**Definition:** Edges representing statistical associations without established causation.

**Subtypes:**
- `correlates_with`: A is statistically associated with B.
- `predicts`: A is a predictor of B (not necessarily causal).

**Evidence labels:** Usually `EMERGING` or `ESTABLISHED` depending on strength of evidence.

**Example:** `body-size` --[correlates_with]--> `metabolic-rate] [ESTABLISHED]

### 3.3 Historical sequence edges

**Definition:** Edges representing temporal ordering or sequence in evolutionary history.

**Subtypes:**
- `precedes`: A occurred before B.
- `follows`: A occurred after B.
- `leads_to`: A directly resulted in B (historical causation).

**Evidence labels:** Usually `ESTABLISHED` for well-documented sequences; `CONTESTED` for debated orderings.

**Example:** `endosymbiosis` --[leads_to]--> `eukaryotes` [ESTABLISHED]

### 3.4 Theoretical prediction edges

**Definition:** Edges representing what a model predicts.

**Subtypes:**
- `predicts`: Model M predicts outcome O.
- `implies`: Theory T implies consequence C.

**Evidence labels:** Usually `EMERGING` (Category 6: mathematical/theoretical prediction).

**Example:** `neutral-theory` --[predicts]--> `molecular-clock] [EMERGING]

### 3.5 Hypothetical edges

**Definition:** Edges representing proposed but unproven relationships.

**Subtypes:**
- `hypothesized_to_cause`: A is hypothesized to cause B.
- `may_have_led_to`: A may have led to B.
- `speculated_to_enable`: A is speculated to enable B.

**Evidence labels:** Usually `HYPOTHESIS` or `CONTESTED`.

**Example:** `niche-construction` --[hypothesized_to_cause]--> `adaptive-radiation] [HYPOTHESIS]

### 3.6 Taxonomic edges

**Definition:** Edges representing taxonomic relationships.

**Subtypes:**
- `is_a`: A is a member of B (e.g., *Homo sapiens* is_a primate).
- `descended_from`: A evolved from B (e.g., birds descended_from dinosaurs).
- `sister_to`: A and B share a most recent common ancestor.

**Evidence labels:** Usually `ESTABLISHED` for well-supported phylogenies; `CONTESTED` for debated relationships.

### 3.7 Functional edges

**Definition:** Edges representing functional relationships between genes, traits, or behaviors.

**Subtypes:**
- `encodes`: Gene G encodes trait T.
- `regulates`: Gene G regulates gene H.
- `functions_in`: Trait T functions in process P.

**Evidence labels:** Usually `ESTABLISHED` for well-characterized functions; `EMERGING` for newly discovered relationships.

## 4. Canonical Example Chains

### 4.1 Mutation → variation → selection → adaptation

```
mutation --[causes]--> genetic-variation [ESTABLISHED]
genetic-variation --[provides_raw_material_for]--> natural-selection [ESTABLISHED]
natural-selection --[produces]--> adaptation [ESTABLISHED]
adaptation --[increases]--> fitness [ESTABLISHED]
```

**Chapters:** Chapter 5 (Genetic Variation and Mutation), Chapter 9 (Natural Selection), Chapter 3 (Fundamental Concepts).

### 4.2 Isolation → reproductive isolation → speciation

```
geographic-isolation --[leads_to]--> reduced-gene-flow [ESTABLISHED]
reduced-gene-flow --[enables]--> genetic-divergence [ESTABLISHED]
genetic-divergence --[produces]--> reproductive-isolation [ESTABLISHED]
reproductive-isolation --[results_in]--> speciation [ESTABLISHED]
```

**Chapters:** Chapter 21 (Mechanisms of Speciation), Chapter 22 (Reproductive Isolation), Chapter 20 (Species Concepts).

### 4.3 Endosymbiosis → organelles → eukaryotes

```
endosymbiosis --[leads_to]--> mitochondria [ESTABLISHED]
endosymbiosis --[leads_to]--> plastids [ESTABLISHED]
mitochondria --[characterizes]--> eukaryotes [ESTABLISHED]
plastids --[characterizes]--> plants-and-algae [ESTABLISHED]
```

**Chapters:** Chapter 40 (Evolution of Eukaryotes), Chapter 42 (Evolution of Plants).

### 4.4 Mutation → drug resistance → treatment failure

```
mutation --[causes]--> antibiotic-resistance [ESTABLISHED]
antibiotic-resistance --[leads_to]--> treatment-failure [ESTABLISHED]
antibiotic-resistance --[increases_under]--> antibiotic-selection-pressure [ESTABLISHED]
```

**Chapters:** Chapter 67 (Evolution of Antimicrobial Resistance), Chapter 64 (Viral Evolution).

### 4.5 Sexual selection → ornamentation → mate choice

```
sexual-selection --[produces]--> ornamentation [ESTABLISHED]
ornamentation --[signals]--> genetic-quality [ESTABLISHED]
genetic-quality --[influences]--> mate-choice [ESTABLISHED]
mate-choice --[reinforces]--> sexual-selection [ESTABLISHED]
```

**Chapters:** Chapter 13 (Sexual Selection), Chapter 55 (Communication and Signaling).

### 4.6 Human evolution → brain expansion → cognition

```
bipedalism --[frees]--> hands-for-tool-use [ESTABLISHED]
tool-use --[selects_for]--> brain-expansion [EMERGING]
brain-expansion --[enables]--> increased-cognition [ESTABLISHED]
increased-cognition --[supports]--> cumulative-culture [ESTABLISHED]
cumulative-culture --[feeds_back_to]--> brain-evolution [EMERGING]
```

**Chapters:** Chapter 58 (Hominin Evolution), Chapter 60 (Human Cognitive and Behavioral Evolution), Chapter 62 (Cultural Evolution).

## 5. Provenance and Evidence Requirements

### 5.1 Every node must have provenance

Every node must link to at least one `domain_id` (chapter or encyclopedia entry) where it is discussed. Nodes without provenance are invalid. This ensures that the graph is grounded in the corpus's content, not in external knowledge.

### 5.2 Every edge must have an evidence label

Every edge must carry an evidence label from the ten-category system (see `EVIDENCE_AND_SCIENTIFIC_RELIABILITY_SYSTEM.md`). The label indicates the strength of the relationship:

- `ESTABLISHED`: well-supported causal or historical relationship.
- `EMERGING`: comparative, genomic, or theoretical evidence.
- `HYPOTHESIS`: proposed but unproven relationship.
- `CONTESTED`: genuine scientific disagreement.
- `HISTORICAL`: specific historical reconstruction.

### 5.3 Edge provenance

In addition to the evidence label, every edge should link to the chapter(s) where the relationship is discussed. For example, the edge `mutation --[causes]--> genetic-variation` should link to Chapter 5 (Genetic Variation and Mutation) and Chapter 3 (Fundamental Concepts).

### 5.4 Node attributes vs. edge attributes

Node attributes (e.g., `name`, `definition`, `domain_id`) describe the node itself. Edge attributes (e.g., `evidence_label`, `confidence`, `source`) describe the relationship. This separation allows the same node to participate in edges with different evidence labels.

## 6. Query Patterns

### 6.1 Find all causal chains leading to a node

```
QUERY: What are all the causal chains that lead to "speciation"?
TRAVERSE: speciation <--[leads_to]-- * (recursive)
RETURN: all nodes and edges in the causal subgraph
```

### 6.2 Find all nodes of a given type

```
QUERY: What are all the mechanism nodes?
FILTER: node.type = "mechanism"
RETURN: all mechanism nodes with their definitions and domain_ids
```

### 6.3 Find contested relationships

```
QUERY: What relationships in the graph are labeled CONTESTED?
FILTER: edge.evidence_label = "CONTESTED"
RETURN: all contested edges with their source and target nodes
```

### 6.4 Find shortest path between two nodes

```
QUERY: What is the shortest path from "mutation" to "cancer"?
ALGORITHM: Dijkstra or BFS on the directed graph
RETURN: the shortest path and its edge labels
```

## 7. Implementation Notes

### 7.1 Storage format

The knowledge graph may be stored as:

- **RDF/OWL:** For semantic web compatibility.
- **JSON-LD:** For web-native linked data.
- **Graph database:** For efficient traversal (e.g., Neo4j, Amazon Neptune).
- **Simple JSON:** For human-readable export and version control.

The corpus will likely use a simple JSON format for the First Edition, with the option to export to RDF/OWL or a graph database in future editions.

### 7.2 Versioning

The knowledge graph is versioned independently of the corpus. Each version has a `graph_version` field. Changes to the graph (new nodes, new edges, changed labels) are tracked in a changelog. The graph version is referenced in the `CORPUS_VERSION.md` file.

### 7.3 Consistency checking

Automated tools will periodically check:

- Every node has at least one `domain_id`.
- Every edge has an `evidence_label`.
- No orphaned nodes (nodes with no edges).
- No circular causal chains without temporal justification.
- Evidence labels are consistent with the chapter content.

## 8. Detailed Node Type Specifications

### 8.1 Concept nodes — Extended Specification

Concept nodes represent abstract ideas that are not tied to a specific organism, gene, or event. They are the most numerous node type in the graph.

**Required attributes:**
- `id`: unique identifier (e.g., `concept:natural-selection`)
- `name`: canonical name (e.g., "natural selection")
- `definition`: concise definition (1–2 sentences)
- `domain_ids`: list of `domain_id`s where the concept is developed
- `evidence_label`: epistemic status (usually `ESTABLISHED`)

**Optional attributes:**
- `aliases`: list of alternative names (e.g., "selection" for natural selection)
- `category`: broader category (e.g., "mechanism" for natural selection)
- `see_also`: list of related concept node IDs

**Examples:**
```json
{
  "id": "concept:natural-selection",
  "name": "Natural Selection",
  "definition": "The differential survival and reproduction of individuals due to differences in heritable traits.",
  "domain_ids": ["EV-04-009", "EV-03-007"],
  "evidence_label": "ESTABLISHED",
  "aliases": ["selection", "survival of the fittest"],
  "category": "mechanism"
}
```

### 8.2 Mechanism nodes — Extended Specification

Mechanism nodes represent specific causal processes that produce evolutionary change. They are a subset of concept nodes, distinguished by their causal role.

**Required attributes:**
- `id`: unique identifier (e.g., `mechanism:mutation`)
- `name`: canonical name
- `mechanism_type`: one of `variation`, `inheritance`, `selection`, `drift`, `migration`, `mutation`
- `domain_ids`: list of `domain_id`s
- `evidence_label`: epistemic status

**Optional attributes:**
- `operates_at`: level of organization (e.g., "individual", "population", "species")
- `timescale`: typical timescale (e.g., "generations", "millions of years")
- `see_also`: list of related mechanism node IDs

**Examples:**
```json
{
  "id": "mechanism:mutation",
  "name": "Mutation",
  "mechanism_type": "mutation",
  "domain_ids": ["EV-03-005", "EV-09-033"],
  "evidence_label": "ESTABLISHED",
  "operates_at": "individual",
  "timescale": "generations"
}
```

### 8.3 Taxon nodes — Extended Specification

Taxon nodes represent named groups of organisms. They form the backbone of the tree of life in the graph.

**Required attributes:**
- `id`: unique identifier (e.g., `taxon:homo-sapiens`)
- `name`: scientific name (italicized for species/genus)
- `rank`: taxonomic rank (species, genus, family, order, class, phylum, kingdom, domain)
- `domain_ids`: list of `domain_id`s

**Optional attributes:**
- `parent_taxon`: ID of the parent taxon node
- `common_name`: common name (e.g., "human" for *Homo sapiens*)
- `clade`: higher-level clade membership

**Examples:**
```json
{
  "id": "taxon:homo-sapiens",
  "name": "Homo sapiens",
  "rank": "species",
  "domain_ids": ["EV-14-058", "EV-14-061"],
  "parent_taxon": "taxon:homo",
  "common_name": "human"
}
```

### 8.4 Gene nodes — Extended Specification

Gene nodes represent specific genes or gene families. They connect genomic data to phenotypic traits and evolutionary processes.

**Required attributes:**
- `id`: unique identifier (e.g., `gene:foxp2`)
- `name`: gene name
- `function`: brief functional description
- `organisms`: list of organisms where the gene is found
- `domain_ids`: list of `domain_id`s

**Optional attributes:**
- `gene_family`: family membership (e.g., "Hox genes")
- `chromosome`: chromosome location
- `expression_pattern`: tissue or developmental stage expression

**Examples:**
```json
{
  "id": "gene:foxp2",
  "name": "FOXP2",
  "function": "Transcription factor involved in speech and language development",
  "organisms": ["Homo sapiens", "Pan troglodytes", "Mus musculus"],
  "domain_ids": ["EV-14-060", "EV-09-033"],
  "gene_family": "forkhead box"
}
```

### 8.5 Fossil nodes — Extended Specification

Fossil nodes represent specific fossils or fossil taxa. They provide temporal anchors for evolutionary history.

**Required attributes:**
- `id`: unique identifier (e.g., `fossil:archaeopteryx`)
- `name`: fossil name
- `age`: geological age (e.g., "150 Ma")
- `location`: geographic location
- `domain_ids`: list of `domain_id`s

**Optional attributes:**
- `taxonomic_assignment`: taxonomic classification
- `preservation_type`: type of preservation (e.g., "compression", "permineralization")
- `significance`: why the fossil is important

**Examples:**
```json
{
  "id": "fossil:archaeopteryx",
  "name": "Archaeopteryx",
  "age": "150 Ma",
  "location": "Solnhofen limestone, Germany",
  "domain_ids": ["EV-11-047", "EV-14-058"],
  "taxonomic_assignment": "Aves",
  "significance": "Earliest known bird, transitional between dinosaurs and birds"
}
```

### 8.6 Event nodes — Extended Specification

Event nodes represent specific historical events in evolutionary history. They provide temporal anchors for macroevolutionary processes.

**Required attributes:**
- `id`: unique identifier (e.g., `event:km-pg-extinction`)
- `name`: event name
- `date`: approximate date (geological or absolute)
- `domain_ids`: list of `domain_id`s

**Optional attributes:**
- `duration`: duration of the event (if applicable)
- `cause`: hypothesized or established cause
- `consequences`: major consequences

**Examples:**
```json
{
  "id": "event:km-pg-extinction",
  "name": "K–Pg Extinction",
  "date": "66 Ma",
  "domain_ids": ["EV-11-048", "EV-10-044"],
  "cause": "Chicxulub impactor",
  "consequences": "Extinction of non-avian dinosaurs, diversification of mammals"
}
```

### 8.7 Researcher nodes — Extended Specification

Researcher nodes represent scientists who made significant contributions to evolutionary biology. They provide historical context for the development of ideas.

**Required attributes:**
- `id`: unique identifier (e.g., `researcher:charles-darwin`)
- `name`: full name
- `birth_year`, `death_year`: lifespan
- `domain_ids`: list of `domain_id`s where the researcher is discussed

**Optional attributes:**
- `nationality`: nationality
- `institution`: primary institutional affiliation
- `key_contribution`: brief description of key contribution

**Examples:**
```json
{
  "id": "researcher:charles-darwin",
  "name": "Charles Darwin",
  "birth_year": 1809,
  "death_year": 1882,
  "domain_ids": ["EV-02-002", "EV-22-090"],
  "nationality": "British",
  "key_contribution": "Theory of evolution by natural selection"
}
```

### 8.8 Model nodes — Extended Specification

Model nodes represent mathematical or computational models used in evolutionary biology. They provide the theoretical framework for understanding evolutionary processes.

**Required attributes:**
- `id`: unique identifier (e.g., `model:hardy-weinberg`)
- `name`: model name
- `type`: `mathematical`, `simulation`, `statistical`
- `domain_ids`: list of `domain_id`s

**Optional attributes:**
- `assumptions`: key assumptions
- `predictions`: key predictions
- `limitations`: known limitations

**Examples:**
```json
{
  "id": "model:hardy-weinberg",
  "name": "Hardy–Weinberg Equilibrium",
  "type": "mathematical",
  "domain_ids": ["EV-03-007", "EV-05-017"],
  "assumptions": ["infinite population size", "no mutation", "no migration", "random mating", "no selection"],
  "predictions": ["allele frequencies remain constant in the absence of evolutionary forces"]
}
```

### 8.9 Study nodes — Extended Specification

Study nodes represent specific empirical studies or experiments. They provide the empirical foundation for evolutionary claims.

**Required attributes:**
- `id`: unique identifier (e.g., `study:lenski-ltee`)
- `name`: study name
- `authors`: lead author(s)
- `year`: publication year
- `domain_ids`: list of `domain_id`s

**Optional attributes:**
- `journal`: publication venue
- `doi`: digital object identifier
- `key_finding`: brief description of key finding

**Examples:**
```json
{
  "id": "study:lenski-ltee",
  "name": "Lenski's Long-Term Evolution Experiment",
  "authors": ["Richard Lenski"],
  "year": 1988,
  "domain_ids": ["EV-18-076", "EV-22-089"],
  "journal": "American Naturalist",
  "key_finding": "Evolution of citrate utilization in E. coli after ~31,500 generations"
}
```

## 9. Detailed Edge Type Specifications

### 9.1 Causal edges — Extended Specification

Causal edges represent direct causal relationships. They are the most important edge type for understanding evolutionary mechanisms.

**Required attributes:**
- `source`: ID of the source node
- `target`: ID of the target node
- `type`: `causes`, `enables`, or `inhibits`
- `evidence_label`: epistemic status

**Optional attributes:**
- `strength`: strength of the causal relationship (e.g., "strong", "weak", "conditional")
- `conditions`: conditions under which the causal relationship holds
- `domain_ids`: list of `domain_id`s where the relationship is discussed

**Examples:**
```json
{
  "source": "mechanism:mutation",
  "target": "concept:genetic-variation",
  "type": "causes",
  "evidence_label": "ESTABLISHED",
  "strength": "strong",
  "domain_ids": ["EV-03-005", "EV-03-007"]
}
```

### 9.2 Correlational edges — Extended Specification

Correlational edges represent statistical associations without established causation. They are weaker than causal edges but still informative.

**Required attributes:**
- `source`: ID of the source node
- `target`: ID of the target node
- `type`: `correlates_with` or `predicts`
- `evidence_label`: epistemic status

**Optional attributes:**
- `correlation_strength`: strength of the correlation (e.g., "strong", "moderate", "weak")
- `sample_size`: size of the sample used to establish the correlation
- `domain_ids`: list of `domain_id`s

**Examples:**
```json
{
  "source": "concept:body-size",
  "target": "concept:metabolic-rate",
  "type": "correlates_with",
  "evidence_label": "ESTABLISHED",
  "correlation_strength": "strong",
  "domain_ids": ["EV-12-049"]
}
```

### 9.3 Historical sequence edges — Extended Specification

Historical sequence edges represent temporal ordering or sequence in evolutionary history. They are essential for reconstructing evolutionary narratives.

**Required attributes:**
- `source`: ID of the source node
- `target`: ID of the target node
- `type`: `precedes`, `follows`, or `leads_to`
- `evidence_label`: epistemic status

**Optional attributes:**
- `time_gap`: approximate time gap between events
- `confidence`: confidence in the temporal ordering
- `domain_ids`: list of `domain_id`s

**Examples:**
```json
{
  "source": "event:endosymbiosis",
  "target": "taxon:eukaryotes",
  "type": "leads_to",
  "evidence_label": "ESTABLISHED",
  "time_gap": "~2 billion years",
  "domain_ids": ["EV-10-040", "EV-10-044"]
}
```

### 9.4 Theoretical prediction edges — Extended Specification

Theoretical prediction edges represent what a model predicts. They connect models to their predicted outcomes.

**Required attributes:**
- `source`: ID of the source node (usually a model or theory)
- `target`: ID of the target node (usually a concept or mechanism)
- `type`: `predicts` or `implies`
- `evidence_label`: epistemic status (usually `EMERGING`)

**Optional attributes:**
- `prediction_strength`: strength of the prediction
- `testability`: whether the prediction can be tested empirically
- `domain_ids`: list of `domain_id`s

**Examples:**
```json
{
  "source": "model:neutral-theory",
  "target": "concept:molecular-clock",
  "type": "predicts",
  "evidence_label": "EMERGING",
  "prediction_strength": "strong",
  "testability": "high",
  "domain_ids": ["EV-05-019", "EV-09-033"]
}
```

### 9.5 Hypothetical edges — Extended Specification

Hypothetical edges represent proposed but unproven relationships. They are essential for tracking active research questions.

**Required attributes:**
- `source`: ID of the source node
- `target`: ID of the target node
- `type`: `hypothesized_to_cause`, `may_have_led_to`, or `speculated_to_enable`
- `evidence_label`: epistemic status (usually `HYPOTHESIS` or `CONTESTED`)

**Optional attributes:**
- `supporting_evidence`: brief description of supporting evidence
- `testability`: whether the hypothesis can be tested
- `domain_ids`: list of `domain_id`s

**Examples:**
```json
{
  "source": "concept:niche-construction",
  "target": "concept:adaptive-radiation",
  "type": "hypothesized_to_cause",
  "evidence_label": "HYPOTHESIS",
  "supporting_evidence": "Some theoretical models suggest niche construction can drive diversification",
  "testability": "medium",
  "domain_ids": ["EV-16-069", "EV-07-025"]
}
```

### 9.6 Taxonomic edges — Extended Specification

Taxonomic edges represent taxonomic relationships. They form the tree of life in the graph.

**Required attributes:**
- `source`: ID of the source node
- `target`: ID of the target node
- `type`: `is_a`, `descended_from`, or `sister_to`
- `evidence_label`: epistemic status

**Optional attributes:**
- `confidence`: confidence in the taxonomic relationship
- `supporting_evidence`: brief description of supporting evidence
- `domain_ids`: list of `domain_id`s

**Examples:**
```json
{
  "source": "taxon:homo-sapiens",
  "target": "taxon:homo",
  "type": "is_a",
  "evidence_label": "ESTABLISHED",
  "confidence": "high",
  "domain_ids": ["EV-14-058"]
}
```

### 9.7 Functional edges — Extended Specification

Functional edges represent functional relationships between genes, traits, or behaviors. They connect genotype to phenotype.

**Required attributes:**
- `source`: ID of the source node
- `target`: ID of the target node
- `type`: `encodes`, `regulates`, or `functions_in`
- `evidence_label`: epistemic status

**Optional attributes:**
- `strength`: strength of the functional relationship
- `conditions`: conditions under which the function is expressed
- `domain_ids`: list of `domain_id`s

**Examples:**
```json
{
  "source": "gene:foxp2",
  "target": "trait:speech-production",
  "type": "functions_in",
  "evidence_label": "ESTABLISHED",
  "strength": "strong",
  "domain_ids": ["EV-14-060", "EV-09-033"]
}
```

## 10. Graph Maintenance and Evolution

### 10.1 Adding nodes and edges

New nodes and edges are added as chapters are written or updated. The process is:

1. **Author identifies relevant entities:** The chapter author identifies concepts, mechanisms, taxa, genes, fossils, events, researchers, models, and studies discussed in the chapter.
2. **Author creates nodes:** For each entity, the author creates a node with the required attributes (see Section 8).
3. **Author creates edges:** For each relationship, the author creates an edge with the required attributes (see Section 9).
4. **Validation:** Automated tools validate the new nodes and edges against the schema.
5. **Integration:** The new nodes and edges are added to the graph.

### 10.2 Updating existing nodes and edges

When a chapter is updated, the corresponding nodes and edges may need to be updated. The process is:

1. **Identify affected nodes and edges:** The author identifies which nodes and edges are affected by the update.
2. **Update attributes:** The author updates the node or edge attributes as needed.
3. **Update evidence labels:** If the evidence for a claim has changed, the evidence label is updated.
4. **Validation:** Automated tools validate the updated nodes and edges.
5. **Changelog:** The update is recorded in the graph changelog.

### 10.3 Handling conflicts

When two chapters describe the same entity differently, the following process is used:

1. **Identify the conflict:** Is it a factual disagreement, a difference in emphasis, or a difference in terminology?
2. **Consult the evidence:** What does the scientific literature say?
3. **Resolve the conflict:** If the disagreement is factual, the correct information is used. If the disagreement is interpretive, both perspectives may be represented (e.g., by creating separate nodes for different interpretations).
4. **Document the resolution:** The resolution is documented in the graph changelog.

### 10.4 Deprecation

Nodes and edges may be deprecated when they are no longer relevant or when they are superseded by new information. Deprecated nodes and edges are not deleted but are marked as deprecated and excluded from queries by default.

## 11. Query Language and Interface

### 11.1 Query language

The knowledge graph supports a simple query language for common operations:

- **Node lookup:** Find nodes by ID, name, or attribute.
- **Edge lookup:** Find edges by source, target, or type.
- **Path finding:** Find paths between two nodes.
- **Subgraph extraction:** Extract a subgraph based on criteria (e.g., all nodes of a given type).
- **Aggregation:** Count nodes or edges by type, label, or attribute.

### 11.2 Interface

The knowledge graph is accessible through:

- **Command-line interface:** For power users and automated tools.
- **Web interface:** For interactive exploration (future edition).
- **API:** For programmatic access (future edition).

### 11.3 Visualization

The knowledge graph can be visualized using tools like Gephi, Cytoscape, or custom D3.js visualizations. Visualizations are useful for:

- Exploring clusters of related concepts.
- Identifying gaps in coverage.
- Communicating the structure of evolutionary biology to non-experts.

## 12. Conclusion

The knowledge graph is the corpus's semantic backbone. By making relationships explicit and machine-traversable, it transforms the corpus from a collection of chapters into an integrated knowledge system. The specification defined here provides the schema, node types, edge types, canonical examples, and provenance requirements needed to build and maintain the graph. As the corpus grows, the graph will grow with it, enabling increasingly sophisticated queries and discovery.

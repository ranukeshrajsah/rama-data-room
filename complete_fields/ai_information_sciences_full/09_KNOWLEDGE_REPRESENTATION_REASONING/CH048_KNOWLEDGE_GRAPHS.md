---
domain_id: AIIS-09-048
title: Knowledge Graphs — RDF, Property Graphs, and Construction
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div09-11
keywords: [knowledge graph, RDF, property graph, triple store, entity resolution, relation extraction, knowledge graph embedding, graph neural network, link prediction]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/09_KNOWLEDGE_REPRESENTATION_REASONING/CH048_KNOWLEDGE_GRAPHS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Knowledge Graphs — RDF, Property Graphs, and Construction

## Abstract

Knowledge graphs (KGs) are large-scale structured knowledge bases that represent entities and their relationships as graphs, supporting querying, reasoning, and machine learning. This chapter surveys the field comprehensively. We formalize the knowledge graph model and its relation to ontologies (CH046–CH047), compare the two dominant data models — RDF/triplestores and labeled property graphs — and survey supporting infrastructure (triplestores, graph databases, SPARQL/Cypher). We then address the KG lifecycle: construction from structured, semi-structured, and unstructured sources; entity resolution and linking; relation extraction; schema induction; quality assessment; and evolution. The chapter covers knowledge graph embeddings and graph neural networks for completion and downstream tasks, temporal and provenance-aware KGs, and evaluates the strengths and weaknesses of each approach. Finally, we discuss applications (search, QA, recommender systems, drug discovery) and open problems (scalability, quality, dynamics, evaluation).

## Keywords

knowledge graph, RDF, property graph, triple store, entity resolution, relation extraction, knowledge graph embedding, link prediction, SPARQL, Cypher

## 1. Introduction

A knowledge graph is a graph-structured knowledge base: nodes represent entities (people, places, concepts, events), edges represent relationships, and both carry attributes and types. Google popularized the term in 2012; the concept descends from semantic networks (CH046), description logics (CH047), databases, and the semantic web [HISTORICAL]. Today KGs underpin search engines, question answering, recommender systems, and increasingly LLM grounding [ESTABLISHED].

KGs occupy a unique position: they are *data structures* (graphs), *databases* (queryable stores), *knowledge representations* (with semantics from ontologies), and *machine learning inputs* (embeddings, GNNs). This chapter treats them as all four.

## 2. Formal Foundations

### 2.1 The knowledge graph model

A knowledge graph can be formalized as a tuple

$$\mathcal{KG} = \langle \mathcal{E}, \mathcal{R}, \mathcal{T}, \mathcal{A}, \mathcal{L}, \mathcal{G} \rangle$$

where $\mathcal{E}$ is a set of entities, $\mathcal{R}$ a set of relation types, $\mathcal{T}$ a set of entity types/classes, $\mathcal{A}$ a set of attribute-value pairs, $\mathcal{L}$ a set of literals (text, numbers, dates), and $\mathcal{G}$ optionally a set of named graphs for provenance/context [ESTABLISHED]. The schema (ontology, CH047) constrains which $\mathcal{R}$ and $\mathcal{T}$ are permitted between entity types.

A *fact* is a triple $(h, r, t)$ with $h, t \in \mathcal{E} \cup \mathcal{L}$ and $r \in \mathcal{R}$; an *attribute assertion* is a triple with $t \in \mathcal{L}$. Facts may carry qualifiers (valid time, source, confidence) — as in Wikidata's statement model — extending the basic triple [ESTABLISHED].

### 2.2 KGs vs databases vs ontologies

- **Relational databases**: closed-world, schema-first, set-based queries (SQL); poor at variable-length paths and heterogeneous data.
- **Graph databases**: open-schema, traversal-optimized; weaker formal semantics.
- **Ontologies** (CH047): formal TBox semantics enabling inference; usually small relative to instance data.
- **Knowledge graphs**: instance-scale (ABox) graphs with optional ontology (TBox) overlay; balance structure and flexibility.

The distinction between *data graph* and *ontology* is often blurred in practice — many KGs (Wikidata, DBpedia, Freebase's successors) ship both schema and data, evolving together [ESTABLISHED].

### 2.3 Open vs closed world in KGs

KGs inherit the RDF/SPARQL open-world semantics unless explicitly constrained [ESTABLISHED]. This affects everything: entity resolution (two nodes *might* be the same entity until proven otherwise), query answers (absence of a triple doesn't mean the fact is false), and consistency checking (an inconsistent graph doesn't necessarily error). Practical systems bridge this with SHACL constraints, consistency rules, and application-specific closed-world assumptions — a recurring engineering tension [ESTABLISHED].

## 3. Data Models and Infrastructure

### 3.1 RDF and triplestores

RDF represents knowledge as subject–predicate–object triples with URI identifiers; RDF 1.1 adds named graphs (quads). Triplestores (GraphDB, Virtuoso, Jena TDB, RDF4J, Oxigraph, Blazegraph) store triples in indexed structures (SPO, POS, OSP) optimized for SPARQL pattern matching [ESTABLISHED]. RDF's URI-based global identification enables federation — data from different sources can be merged if they use the same URIs — but creates the *identity problem*: the same entity may have different URIs across sources.

### 3.2 Property graphs and graph databases

Labeled Property Graphs (LPG) — Neo4j, Amazon Neptune, JanusGraph, TigerGraph — represent data as nodes and edges with arbitrary key-value properties, supporting rich attributes on both entities and relationships [ESTABLISHED]. Query languages (Cypher, Gremlin, GQL — now an ISO standard) emphasize traversal patterns. LPGs are often more performant for path queries and more flexible schema-wise, but lack RDF's formal semantics and URI-based federation; reasoning is typically application-level rather than built-in.

### 3.3 RDF-star, RDF*, and convergence

RDF-star (now RDF 1.2 star) allows quoting triples as subjects — enabling statements *about* statements, i.e., first-class provenance and metadata on edges. Property graphs are adding similar capabilities (Neo4j's reification alternatives, GQL's graph types). The two models are converging: RDF gaining property-graph-like expressiveness; LPG gaining semantic web features. The practical choice depends on ecosystem, query patterns, and semantic requirements rather than inherent superiority [EMERGING].

### 3.4 Supporting infrastructure

- **ETL pipelines**: extraction, transformation, loading — the unglamorous bulk of KG construction.
- **Entity linking services**: DBpedia Spotlight, Wikidata tools, spaCy pipelines.
- **Graph processing frameworks**: Apache Spark GraphX, GraphFrames, networkx for analytics.
- **Graph query engines**: SPARQL endpoints, Gremlin servers, GQL databases.
- **Visualization**: Gephi, Cytoscape, yFiles, KG-specific browsers (neo4j Bloom, GraphDB Workbench).

## 4. Knowledge Graph Construction

Construction is the dominant cost in KG projects — typically 70–80% of effort [ESTABLISHED]. Sources fall into tiers:

### 4.1 Structured sources

Databases, spreadsheets, APIs, XML/JSON feeds. Relational-to-RDF mapping (R2RML, direct mappings) automates conversion but requires schema alignment — the ontology must be designed to accommodate source structure without losing semantics [ESTABLISHED].

### 4.2 Semi-structured sources

Web tables, infoboxes, HTML with microdata/RDFa, wikitables. Extraction uses wrappers, table understanding (column typing, entity linking), and schema.org annotation harvesting. Wikipedia infoboxes → DBpedia/Wikidata is the canonical pipeline [HISTORICAL].

### 4.3 Unstructured sources

Text, documents, images. Pipeline: document processing → named entity recognition → entity linking → relation extraction → coreference resolution → knowledge fusion → ontology alignment → validation. Modern systems replace hand-crafted components with pretrained models (transformer-based NER, RE, coreference) and LLMs for extraction [EMERGING]. Each stage has failure modes that compound: NER errors propagate to linking, linking errors to RE, RE errors to the graph — end-to-end precision is the product of stage-wise precisions, which is why KG construction remains labor-intensive despite ML advances [ESTABLISHED].

### 4.4 The construction pipeline in detail

A typical enterprise KG construction proceeds in phases [ESTABLISHED]:

1. **Source analysis**: inventory data sources, assess structure, volume, quality, update frequency.
2. **Ontology design**: define classes, properties, constraints — driven by competency questions (CH047, Section 5.4).
3. **Schema mapping**: align source schemas to the ontology; design transformation rules.
4. **Extraction**: batch or streaming ETL; entity recognition and linking for unstructured sources.
5. **Fusion and resolution**: deduplicate entities, resolve conflicts across sources.
6. **Enrichment**: link to external KGs (Wikidata, DBpedia), infer missing facts via reasoning or ML.
7. **Validation and governance**: SHACL constraints, consistency checks, curation workflows.
8. **Deployment and maintenance**: materialization, indexing, API/SPARQL endpoint, monitoring, update pipelines.

Each phase has dedicated tooling and failure modes; the pipeline is iterative — ontology gaps discovered during extraction feed back to schema design.

### 4.5 Knowledge fusion and conflict resolution

When sources disagree (two birthdates, conflicting classifications), fusion strategies include: source reliability weighting, majority voting, temporal precedence (newer wins), and probabilistic truth discovery [ESTABLISHED]. Knowledge fusion is a research area in its own right — deciding which assertions to believe given noisy, conflicting evidence. Truth discovery algorithms (e.g., probabilistic models of source accuracy) provide principled solutions but assume source independence that often doesn't hold [CONTESTED].

### 4.6 Incremental and streaming construction

Real-world KGs are built incrementally: new documents arrive, sources update, schemas evolve. Incremental construction avoids full rebuilds by processing deltas and propagating changes through dependent inferences — but creates consistency challenges (a fact added today may contradict one inferred yesterday). Streaming KG systems (e.g., for social media, IoT) process facts in real time with approximate reasoning; batch systems prioritize correctness. The trade-off between freshness and consistency is a fundamental operational tension [ESTABLISHED].

### 4.7 Quality dimensions

KG quality is multi-dimensional [ESTABLISHED]: accuracy (are facts correct?), completeness (what's missing?), consistency (do facts contradict?), freshness (how current?), and connectivity (are entities linked?). Assessment combines automated methods (SHACL validation, reasoner consistency checks, sampling-based precision estimation) with manual curation. Wikidata's constraint system and community curation exemplify hybrid quality control at scale.

## 5. Entity Resolution and Linking

Entity resolution (ER) — determining whether two mentions refer to the same real-world entity — is the hardest subproblem of KG construction [ESTABLISHED]. It operates at two levels:

- **Mention-level**: link an entity mention in text to a KG entity (entity linking / wikification). Tools: BLINK, REL, GENRE, and LLM-based approaches.
- **Record-level**: merge duplicate entities within/across sources (deduplication, record linkage). Classic techniques: blocking (candidate generation), similarity features, classification, clustering.

Challenges [ESTABLISHED]: homonyms (same name, different entities), polysemy, spelling variations, temporal drift (entities change), and scale (billions of candidate pairs). Modern approaches use pretrained entity embeddings, cross-encoders for pairwise matching, and LLMs for ambiguous cases with human-in-the-loop validation (CH050). ER quality directly determines KG quality — errors propagate through reasoning and embeddings.

## 6. Reasoning over Knowledge Graphs

### 6.1 Logic-based reasoning

With an OWL ontology (CH047), reasoners derive implicit facts: class membership via subsumption, property chains, transitivity, cardinality constraints [ESTABLISHED]. Materialization precomputes inferences; query-time reasoning computes on demand. For property graphs without formal semantics, reasoning is typically implemented as application rules or graph algorithms (e.g., transitive closure, reachability).

### 6.2 Graph algorithms

Beyond logic: centrality measures (PageRank, betweenness, eigenvector), community detection (Louvain, label propagation), path finding (shortest path, k-shortest, random walk with restart), and subgraph matching. These support applications from recommendation to fraud detection — treating the KG as a graph for structural analysis rather than a knowledge base [ESTABLISHED].

### 6.3 Probabilistic and statistical reasoning

KGs can encode uncertainty: edge weights as probabilities, confidence scores on facts, or probabilistic soft logic rules. Markov logic networks and probabilistic graphical models over KGs combine logical structure with uncertainty — bridging to CH050 [ESTABLISHED].

### 6.4 Knowledge-based question answering (KBQA)

KBQA translates natural language questions into graph queries: "Which movies did the director of Inception also direct?" → parse → identify entities (Inception, director) → construct graph pattern → execute SPARQL/Cypher → verbalize answer. Modern KBQA uses semantic parsing (seq2seq, transformer-based), graph neural networks for schema linking, and LLMs for query generation with execution feedback [EMERGING]. KBQA is a key application of KGs and a testbed for neuro-symbolic AI — combining NL understanding with structured reasoning. Challenges include compositional questions (multi-hop), ambiguity, and coverage gaps when the KG lacks needed facts.

### 6.5 Semantic search and entity cards

KGs enhance search by providing structured context: entity disambiguation (distinguishing "Apple" company vs fruit), knowledge panels (infobox-like summaries), related entity suggestions, and query understanding (mapping "capital of France" to a graph pattern). Google's Knowledge Graph, Bing's entity index, and Wikipedia's linked data all demonstrate KG-enhanced search at scale [ESTABLISHED].

## 7. Knowledge Graph Embeddings and Graph Neural Networks

### 7.1 Knowledge graph embeddings (KGE)

KGE represents entities and relations as low-dimensional vectors $\mathbf{e}_h, \mathbf{e}_t \in \mathbb{R}^d$, $\mathbf{r} \in \mathbb{R}^d$ such that scoring functions measure plausibility of $(h, r, t)$ [ESTABLISHED]:

- **TransE**: $\mathbf{e}_h + \mathbf{r} \approx \mathbf{e}_t$ — translation in embedding space.
- **DistMult**: bilinear $\mathbf{e}_h^T \text{diag}(\mathbf{r}) \mathbf{e}_t$ — efficient but symmetric.
- **ComplEx**: complex-valued embeddings enabling asymmetric relations.
- **RotatE**: rotations in complex space modeling symmetry, antisymmetry, inversion, composition.
- **ConvE, TuckER**: convolutional and tensor decomposition variants.

Training optimizes a margin-based ranking loss over positive vs corrupted triples. KGE enables link prediction (predict missing facts), entity classification, and downstream ML features. Limitations [ESTABLISHED]: poor at literal/attribute reasoning, struggles with many-to-many relations, doesn't handle unseen entities, and embeddings can encode spurious correlations.

### 7.2 Knowledge graph embedding models compared

| Model | Scoring function | Handles asymmetry | Handles composition | Complexity |
|---|---|---|---|---|
| TransE | $\mathbf{h}+\mathbf{r}\approx\mathbf{t}$ | No | Partial | Low |
| DistMult | $\mathbf{h}^T\text{diag}(\mathbf{r})\mathbf{t}$ | No (symmetric) | No | Low |
| ComplEx | Re($\mathbf{h}\circ\mathbf{r}\circ\bar{\mathbf{t}}$) | Yes | No | Medium |
| RotatE | Rotation in $\mathbb{C}^d$ | Yes | Yes | Medium |
| ConvE | 2D convolution over reshaped embeddings | Yes | Partial | Medium |
| TuckER | Tensor decomposition | Yes | Yes | Medium |
| CompGCN | GNN message passing | Yes | Yes | Higher |

No single model dominates; selection depends on relation patterns in the target KG. Benchmarks (FB15k-237, WN18RR, YAGO3-10, OpenBioLink) show RotatE/ComplEx strong on general KGs, CompGCN/TuckER competitive, with task-specific models often better [ESTABLISHED].

### 7.3 Graph neural networks on KGs

GNNs generalize message passing to graph-structured data: nodes aggregate features from neighbors iteratively, learning representations for node classification, link prediction, and graph-level tasks [ESTABLISHED]. On KGs, relational GNNs (R-GCN, CompGCN, SACN) handle multiple edge types; GraphSAGE and GAT provide scalable inductive variants. KGE and GNNs are complementary: KGE learns global relation patterns; GNNs capture local neighborhood structure and can incorporate node features.

### 7.4 Evaluation and benchmarks

KG evaluation is notoriously difficult [ESTABLISHED]. Link prediction uses filtered MRR and Hits@k, but suffers from: test leakage (inverse relations in train/test), popularity bias (predicting frequent relations), and incompleteness (a "wrong" prediction may be true but unobserved). KGQA evaluation uses exact match or F1 on answer sets, but doesn't measure explanation quality. Construction evaluation relies on precision/recall against gold standards — expensive to create. The field lacks standardized, realistic benchmarks; recent work emphasizes task-oriented evaluation (does the KG improve downstream application performance?) over intrinsic metrics [EMERGING].

### 7.5 Foundation models and KGs

LLMs implicitly encode vast knowledge but hallucinate; KGs provide explicit, verifiable structure. Hybrid approaches [EMERGING]: (a) KG-augmented generation (retrieve relevant subgraph, provide as context); (b) KG-enhanced LLM training (structure-aware objectives); (c) LLM-assisted KG construction (extraction, entity linking); (d) KGs as verifiers for LLM outputs (check generated facts against KG). The synergy addresses both systems' weaknesses — KG incompleteness and LLM opacity — but integration challenges remain.

## 8. Temporal, Provenance, and Dynamic KGs

### 8.1 Temporal KGs

Facts have validity intervals: "Obama was president of the US from 2009–2017." Temporal KGs add timestamps or intervals to facts, enabling historical queries ("who was CEO in 2015?") and temporal reasoning (event ordering, duration, trends) [ESTABLISHED]. Models: TTransE, HyTE, TNTComplex for temporal KGE; Wikidata's statement qualifiers (point in time, start/end) exemplify practical implementation. Temporal KGs connect to temporal reasoning (CH049) and event representation (CH046).

### 8.2 Provenance-aware KGs

Every fact should answer "where did this come from?" RDF-star/quads enable statement-level metadata: source, derivation, timestamp, confidence. W3C PROV provides a vocabulary for provenance; nanopublications formalize atomic, attributed, provenance-linked assertions. Provenance is essential for trust, reproducibility, and debugging KG errors — and increasingly for AI accountability (Division 22) [ESTABLISHED].

### 8.3 Dynamic KGs

Real-world KGs evolve continuously: entities merge/split, facts are added/retracted, schemas change. Challenges [ESTABLISHED]: incremental construction (adding new sources without rebuilding), versioning (tracking fact history), and consistency maintenance under updates. Streaming KG construction and temporal KGs partially address this; full dynamic KG management remains an open problem.

## 9. Applications

KGs support diverse applications [ESTABLISHED]:

- **Search and QA**: semantic search (understanding query intent via KG), question answering over KGs (KBQA — translate question to graph query), entity cards in search results.
- **Recommender systems**: KG-enhanced recommendation (knowledge-aware embeddings, path-based features) — e.g., Alibaba, Amazon product graphs.
- **Drug discovery**: biomedical KGs (DrugBank, Hetionet, PrimeKG) for repurposing, target identification, interaction prediction.
- **Fraud detection**: transaction KGs revealing suspicious patterns via graph algorithms.
- **Enterprise knowledge management**: corporate KGs integrating siloed data sources for analytics and AI grounding.
- **Scientific knowledge**: citation networks, experiment KGs, hypothesis generation.

## 10. Limitations and Open Problems

- **Scalability**: construction and querying at web scale remains challenging; reasoning over billion-edge graphs is hard.
- **Quality and completeness**: KGs are always incomplete; benchmarks (FB15k, WN18) are criticized as too easy and saturated.
- **Evaluation**: link prediction metrics (MRR, Hits@k) don't capture real-world utility; KGQA evaluation is an open problem.
- **Dynamic nature**: keeping KGs current and consistent under continuous change.
- **Semantic heterogeneity**: integrating KGs built on different schemas/ontologies (the alignment problem, CH047).
- **Neuro-symbolic integration**: combining KGs with neural systems effectively is an active frontier.
- **Explainability**: KGE predictions are opaque; explaining *why* a fact was predicted remains hard (CH050).

## 11. Conclusion / Synthesis

Knowledge graphs are the practical embodiment of knowledge representation at scale: they take the primitives of CH046 (entities, relations, attributes, events) and the semantics of CH047 (ontologies, description logics) and instantiate them as queryable, learnable, evolvable data structures. The field has matured from academic prototypes to industrial infrastructure (Google Knowledge Graph, Wikidata, enterprise KGs), driven by the synergy of graph databases, embeddings, and LLMs. The central unsolved problems — construction quality, completeness, dynamics, and neuro-symbolic integration — define the research frontier. For the AIIS corpus, KGs are the bridge between information organization (Division 15) and machine reasoning (CH049).

## Cross-References

- Chapter 46 (Knowledge Representation Foundations; AIIS-09-046) — primitives formalized in KGs
- Chapter 47 (Ontologies and Semantic Web Languages; AIIS-09-047) — schema/semantics layer for KGs
- Chapter 49 (Reasoning Methods; AIIS-09-049) — inference over KGs
- Chapter 50 (Uncertainty, Knowledge Acquisition, and Explainable Reasoning; AIIS-09-050) — construction quality, ER, explanation
- Division 15 (Information Organization) — classification, metadata, linked data
- Division 16 (Information Retrieval) — KG-enhanced search, semantic retrieval
- Division 17 (Databases) — graph databases, query optimization
- Division 05 (Deep Learning) — GNNs, embeddings

## References / Further Reading

- Hogan, A., et al. (2021). "Knowledge Graphs." *ACM Computing Surveys*.
- Ji, S., et al. (2021). "A Survey on Knowledge Graphs: Representation, Acquisition, and Applications." *IEEE TNNLS*.
- Nickel, M., et al. (2016). "A Review of Relational Machine Learning for Knowledge Graphs." *Proceedings of the IEEE*.
- Wang, Q., et al. (2017). "Knowledge Graph Embedding: A Survey." *arXiv*.
- Bordes, A., et al. (2013). "Translating Embeddings for Modeling Multi-relational Data." *NeurIPS*.
- Sun, Z., et al. (2019). "RotatE: Knowledge Graph Embedding by Relational Rotation in Complex Space." *ICLR*.
- Schlichtkrull, M., et al. (2018). "Modeling Relational Data with Graph Convolutional Networks." *ESWC*.
- Vrandečić, D., & Krötzsch, M. (2014). *Wikidata: A Free Collaborative Knowledgebase*. CACM.
- Noy, N., et al. (2019). "Industry-Scale Knowledge Graphs." *Communications of the ACM*.
- Pan, J. Z., et al. (2017). "Unifying Linked Data." *Reasoning Web*.
- Auer, S., et al. (2007). "DBpedia: A Nucleus for a Web of Open Data." *ISWC*.
- Bollacker, K., et al. (2008). "Freebase: A Collaboratively Created Graph Database." *SIGMOD*.

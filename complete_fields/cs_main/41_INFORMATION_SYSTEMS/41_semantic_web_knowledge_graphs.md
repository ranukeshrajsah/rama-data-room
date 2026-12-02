---
id: is-010
title: "Semantic Web, Knowledge Graphs, and Linked Data"
domain: information_systems
subdomain: semantic_web_knowledge_graphs
abstract: "The Semantic Web vision seeks to make web data machine-interpretable through standardized vocabularies, ontologies, and linked data. This treatise covers RDF, RDFS, OWL, SPARQL, the Linked Data principles, knowledge graph construction and querying, the gap between Semantic Web vision and practice, enterprise knowledge graphs, and the resurgence of graph-based AI through GraphRAG and neuro-symbolic approaches."
keywords: [semantic web, RDF, OWL, SPARQL, linked data, knowledge graph, ontology, GraphRAG, neuro-symbolic]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources: ["Berners-Lee, Hendler & Lassila, 'The Semantic Web' (2001)", "W3C Semantic Web standards", "Hogan et al., 'Knowledge Graphs' (2021)", "Edge et al., 'From Local to Global: A Graph RAG Approach' (2024)"]
evidence_class: officially_specified
related: [is-007, is-009, is-011]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/41_INFORMATION_SYSTEMS/41_semantic_web_knowledge_graphs.md
document_type: document
last_reviewed: 2026-11-24
---

# Semantic Web, Knowledge Graphs, and Linked Data

The Semantic Web is a vision—articulated by Tim Berners-Lee, James Hendler, and Ora Lassila in their 2001 Scientific American article—for extending the World Wide Web from a network of documents for humans into a network of data for machines. The core idea: web content should be not just linked but *described* in machine-interpretable ways, using standardized vocabularies and logical frameworks that enable automated reasoning, integration, and discovery. Two decades later, the Semantic Web's explicit standards (RDF, OWL, SPARQL) coexist with a more pragmatic descendant: the knowledge graph.


## The Semantic Web stack

### RDF (Resource Description Framework)

RDF is the foundational data model: everything is a **resource** (identified by a URI), and relationships are expressed as **triples**: subject–predicate–object. A triple like `<ex:Alice> <ex:knows> <ex:Bob>` asserts that Alice knows Bob. RDF can represent any graph-structured data and is serialized in formats like Turtle, JSON-LD, and RDF/XML.

RDF's key properties:

- **URI-based identification**: resources are globally identified, enabling linking across datasets.
- **Graph model**: triples form directed labeled graphs—natural for relationships.
- **Schema-free**: RDF itself imposes no constraints; schemas are layered on top.

### RDFS and OWL

**RDFS** (RDF Schema) adds classes, properties, and basic inference: class hierarchies, property domains/ranges, and subclass relationships.

**OWL** (Web Ontology Language) is the full ontology language: it supports complex class definitions (intersection, union, complement), property characteristics (transitivity, symmetry, functionality), and enables logical reasoning—inferring implicit facts from explicit assertions. OWL 2 profiles (EL, QL, RL) trade expressiveness for tractable reasoning.

The practical challenge: OWL's full expressiveness is computationally expensive (reasoning is often undecidable), while its restricted profiles are tractable but limited. Most real-world ontologies use lightweight semantics—RDFS plus a few OWL constructs.

### SPARQL

SPARQL is the query language for RDF data—roughly SQL for graphs. It supports graph pattern matching, filters, aggregation, federation (querying multiple endpoints), and update operations. SPARQL endpoints expose RDF datasets for querying over HTTP.

## Linked Data

Linked Data is Tim Berners-Lee's pragmatic restatement of the Semantic Web vision, articulated as four principles:

1. Use URIs as names for things.
2. Use HTTP URIs so people can look up those names.
3. When someone looks up a URI, provide useful information (RDF) about the resource.
4. Include links to other URIs so people can discover more.

Linked Data is less ambitious than the full Semantic Web—no required ontologies, no mandated reasoning—but more achievable. It has produced large public datasets: DBpedia (extracted from Wikipedia), Wikidata (community-curated structured data), Freebase (discontinued but influential), and countless domain-specific datasets published by governments, libraries, and scientific communities.

## Knowledge graphs

The knowledge graph (KG) is the modern, pragmatic descendant of Semantic Web technology. A knowledge graph is a graph-structured knowledge base that organizes entities (people, places, organizations, concepts) and their relationships in a queryable, machine-readable form.

### Enterprise knowledge graphs

Organizations build KGs to unify fragmented data: customer 360 views, supply chain mapping, regulatory compliance, drug discovery, fraud detection. Construction involves:

- **Ontology design**: defining entity types, relationship types, and constraints.
- **Entity resolution**: identifying when records from different sources refer to the same real-world entity.
- **Knowledge extraction**: extracting entities and relationships from text, databases, and APIs—historically rule-based or ML, increasingly LLM-assisted.
- **Storage and querying**: graph databases (Neo4j, Amazon Neptune, TigerGraph, ArangoDB) or RDF triple stores (Virtuoso, GraphDB, Stardog, Blazegraph).
- **Reasoning**: applying logical rules or ML models to infer implicit knowledge.

### Public knowledge graphs

- **Wikidata**: the largest public KG—over 100 million items with structured statements, community-maintained.
- **Google Knowledge Graph**: powers knowledge panels in search; not public but influential.
- **DBpedia**: structured extraction from Wikipedia infoboxes.
- **YAGO**: combines Wikipedia, WordNet, and GeoNames into a large ontology.

## GraphRAG and neuro-symbolic AI

The 2024 introduction of **GraphRAG** (Microsoft Research, Edge et al.) marked a significant convergence: knowledge graphs are being used to ground LLM responses by providing structured context that pure vector retrieval misses. GraphRAG builds a knowledge graph from a document corpus, detects communities, generates summaries, and uses graph traversal to answer global questions ("what are the main themes across this corpus?") that vector RAG struggles with.

This is part of a broader **neuro-symbolic AI** trend: combining neural networks (for perception, language, pattern recognition) with symbolic reasoning (for logic, structure, explainability). Knowledge graphs provide the symbolic substrate; LLMs provide the neural interface.

## Why the Semantic Web vision underdelivered

The Semantic Web did not achieve its original vision of a fully machine-interpretable web. Reasons:

1. **Ontology engineering is hard**: agreeing on shared vocabularies across organizations is a socio-technical challenge, not just a technical one.
2. **Data quality**: linked data is only as good as its sources; errors propagate.
3. **Reasoning performance**: OWL reasoning doesn't scale to web-sized data.
4. **Adoption friction**: RDF/XML and SPARQL have steep learning curves compared to JSON and SQL.
5. **The web moved on**: the practical web standardized on JSON APIs and schema.org microdata rather than full RDF stacks.

But the vision was not wrong—it was premature. The infrastructure (RDF stores, SPARQL endpoints, ontology tools) exists and works at scale for domains where structure matters: scientific data, government open data, bibliographic metadata, and increasingly enterprise knowledge management.

## Current state and trajectory

The Semantic Web has bifurcated:

- **Formal Semantic Web**: RDF/OWL/SPARQL continues in domains requiring rigorous semantics—scientific publishing, cultural heritage, government data, pharmaceutical research.
- **Pragmatic knowledge graphs**: property graph databases (Neo4j, Neptune) with simpler schemas have become the dominant enterprise approach—less formal than OWL but more practical.
- **AI-augmented KGs**: LLMs are now used for ontology generation, entity extraction, and question answering over KGs, lowering the barrier to KG construction.

The convergence of knowledge graphs with LLMs—GraphRAG, KG-enhanced reasoning, neuro-symbolic systems—represents the most promising current direction. The Semantic Web's core insight (that data should be structured, linked, and machine-interpretable) is more relevant than ever; its original implementation path was simply too heavyweight for mainstream adoption.

## History and intellectual lineage

The Semantic Web traces to Tim Berners-Lee's original 1989 vision of the web as a universal information space. By the late 1990s, frustration with the web's unstructured HTML led to two parallel efforts: the **Semantic Web** (machine-understandable data via RDF/OWL) and the **Semantic Web Services** effort (machine-interpretable service descriptions via OWL-S). The 2001 Scientific American article by Berners-Lee, Hendler, and Lassila articulated the vision for a broad audience and gave it its name.

The W3C standardized the stack through the 2000s: RDF (1999/2004), RDF Schema, OWL (2004, OWL 2 in 2009), SPARQL (2008). The community produced reference ontologies (FOAF for people, Dublin Core for bibliographic metadata, SKOS for thesauri, schema.org for web markup), tools (Protégé ontology editor, Jena framework, Virtuoso triple store), and public datasets (DBpedia 2007, Linked Open Data cloud).

The **Linked Open Data (LOD) cloud** grew from a few dozen datasets in 2007 to thousands by the 2010s—government open data, bibliographic records, geographic data, scientific datasets. But growth stalled as the difficulty of ontology engineering and data quality became apparent. Wikidata (launched 2012) emerged as the pragmatic successor: community-curated structured data with a simpler model than full OWL.

## RDF and the triple model in depth

RDF's elegance is its simplicity: subject–predicate–object triples form a directed labeled graph. Resources are identified by URIs—ideally dereferenceable HTTP URIs so that a URI returns information about the resource (Linked Data principle 3). Literals (strings, numbers, dates) can be objects but not subjects.

Serialization matters for adoption. **Turtle** is the human-readable compact format; **JSON-LD** embeds RDF in JSON and became the dominant web serialization (schema.org markup uses it); **RDF/XML** was the original W3C standard but is verbose and rarely used today. **N-Triples/N-Quads** are line-based formats for bulk data exchange; **HDT** and **RDF4J** binary formats optimize storage.

RDF's schema-free nature means the same data can be expressed many ways. Without shared vocabularies, interoperability fails—two datasets may both describe "author" but use different properties with different semantics. This is why ontologies matter: they provide the shared vocabulary that makes linked data meaningful.

## Ontology engineering

An ontology defines the concepts and relationships in a domain: classes (Person, Organization, Publication), properties (author, affiliatedWith, publishedIn), and constraints (a Person has exactly one birthDate; an Organization is located in a Country). OWL adds formal semantics: class hierarchies, property domains/ranges, cardinality restrictions, and logical operators (intersection, union, complement, existential/universal quantification).

Ontology engineering is a socio-technical discipline. It requires domain experts to agree on concepts, IT teams to implement them, and governance to maintain them over time. The history of ontologies is littered with ambitious projects that failed because stakeholders couldn't agree on the vocabulary. Successful ontologies are usually narrow (a single domain), pragmatic (covering 80% of cases, not 100%), and maintained by a community.

Notable ontologies: **FOAF** (Friend of a Friend, for people and relationships), **Dublin Core** (bibliographic metadata), **SKOS** (Simple Knowledge Organization System, for thesauri), **schema.org** (web markup vocabulary used by Google, Bing, Yahoo), **BIBFRAME** (bibliographic framework successor to MARC), **SNOMED CT** (clinical terminology), **Gene Ontology** (molecular biology), **CIDOC-CRM** (cultural heritage).

## Knowledge graph construction

Building a knowledge graph involves several stages:

1. **Ontology design**: defining entity types, relationship types, properties, and constraints. This is the intellectual core—what do we know about, and how do things relate?
2. **Data acquisition**: collecting data from databases, APIs, documents, web scraping, and user input.
3. **Entity resolution**: identifying when records from different sources refer to the same real-world entity. "Albert Einstein" in one database, "A. Einstein" in another, "Einstein, Albert" in a third must be recognized as the same person. This is a hard ML problem involving blocking, matching, and clustering.
4. **Knowledge extraction**: extracting entities and relationships from unstructured text using NLP, pattern matching, or LLMs. Named entity recognition, relation extraction, and coreference resolution are the key tasks.
5. **Storage and indexing**: graph databases (Neo4j, Amazon Neptune, TigerGraph, ArangoDB) for property graphs; RDF triple stores (Virtuoso, GraphDB, Stardog, Blazegraph) for semantic graphs. Property graphs are more common in enterprise; RDF stores dominate in semantic web and scientific domains.
6. **Reasoning and inference**: applying logical rules or ML models to derive implicit knowledge. OWL reasoners perform logical deduction; ML models predict missing links.
7. **Querying and serving**: SPARQL for RDF; Cypher (Neo4j), Gremlin (TinkerPop), or SQL-like query languages for property graphs.

## Knowledge graph applications

Knowledge graphs power diverse applications:

- **Search enhancement**: Google's Knowledge Graph powers knowledge panels; Bing's entity understanding uses KGs; Amazon's product graph structures its catalog.
- **Recommendation**: LinkedIn's Economic Graph maps professional relationships; Spotify's knowledge graph connects artists, albums, and listening patterns.
- **Fraud detection**: financial institutions use KGs to detect money laundering, fraud rings, and sanctions violations by mapping relationships.
- **Drug discovery**: biomedical KGs (e.g., Hetionet, PrimeKG) link genes, diseases, drugs, and pathways to identify repurposing candidates.
- **Supply chain**: mapping suppliers, parts, and dependencies for risk analysis and resilience.
- **Customer 360**: unifying customer data across CRM, support, and product usage into a queryable graph.

## Technical details: storage, querying, and reasoning

**Triple stores** are specialized databases for RDF data. They index triples by subject, predicate, and object (SPO, POS, OSP indexes) to support efficient graph pattern matching. Leading open-source stores include Apache Jena TDB, RDF4J (Eclipse), and Blazegraph; commercial options include GraphDB (Ontotext), Stardog, and MarkLogic (multi-model). Virtuoso (OpenLink) powers DBpedia's SPARQL endpoint. These stores typically scale to billions of triples but performance degrades for complex queries.

**SPARQL** query patterns mirror SQL but for graphs: `SELECT ?person ?name WHERE { ?person a :Person . ?person :name ?name }` finds all persons and their names. SPARQL supports federation (querying multiple endpoints via `SERVICE`), aggregation, property paths (transitive closure), and update operations. The challenge is query optimization—graph pattern matching is NP-complete in general, though practical queries are usually tractable.

**Property graph databases** (Neo4j, Amazon Neptune, TigerGraph, ArangoDB, Memgraph) store nodes and relationships with properties directly on both. They use Cypher (Neo4j), Gremlin (Apache TinkerPop), or SQL-like languages (Neptune openCypher/Gremlin). Property graphs are more intuitive for developers and better suited to traversals (shortest path, variable-length patterns). They lack OWL's formal semantics but gain performance and usability.

**Reasoning** in OWL involves description logic inference: given a TBox (terminology/schema) and ABox (assertions), derive implicit facts. Reasoners like Pellet, HermiT, and FaCT++ perform consistency checking, classification, and realization. The trade-off is expressiveness vs. decidability: OWL 2 EL is polynomial-time tractable but limited; OWL 2 DL is expressive but reasoning is NEXPTIME-complete; OWL 2 RL supports rule-based reasoning.

## The pragmatic turn: property graphs over RDF

Enterprise adoption has overwhelmingly favored **property graph databases** over RDF triple stores. Reasons:

- **Developer experience**: Cypher is more intuitive than SPARQL; property graphs map naturally to object-oriented thinking.
- **Performance**: property graphs are optimized for traversals and pattern matching; RDF stores excel at SPARQL federation but struggle with deep traversals.
- **Flexibility**: property graphs impose fewer formal constraints, allowing iterative schema evolution.
- **Ecosystem**: Neo4j's tooling, visualization, and community are far larger than RDF's.

RDF/OWL remains dominant in domains requiring formal semantics: scientific publishing (schema.org, BIBFRAME), cultural heritage (CIDOC-CRM), government linked data, and pharmaceutical research. But the broader enterprise market has chosen pragmatism over formalism.

## LLM integration and the new wave

The 2020s brought knowledge graphs back into prominence through **GraphRAG** and **KG-enhanced LLMs**:

- **GraphRAG** (Microsoft Research, 2024): builds a knowledge graph from a document corpus, detects communities, generates summaries, and uses graph traversal for global questions that vector RAG misses.
- **KG-grounded generation**: LLMs use KGs as structured context, improving factual accuracy and reducing hallucination.
- **Entity linking**: LLMs extract entities from text and link them to KG entries, enabling structured knowledge access.
- **Ontology generation**: LLMs assist in creating ontologies by suggesting classes, properties, and relationships.

This convergence represents the Semantic Web's intellectual legacy realized through different means: the structured, linked, machine-interpretable data vision persists, but the implementation path is now pragmatic graph databases plus LLM interfaces rather than formal OWL reasoning.

## Schema.org and the pragmatic web

**Schema.org** deserves special mention as the most successful Semantic Web artifact. Launched in 2011 by Google, Microsoft, Yahoo, and Yandex, it provides a shared vocabulary for structured web markup—types like Article, Product, Event, Person, Organization, and properties like author, datePublished, review, and address. Websites embed schema.org markup (JSON-LD, Microdata, or RDFa) to help search engines understand content, powering rich results (knowledge panels, star ratings, event listings, recipe cards).

Schema.org's success illustrates the Semantic Web's pragmatic turn: instead of full RDF/OWL stacks, the web adopted a lightweight vocabulary embedded in HTML. The vocabulary continues to evolve (adding types for COVID data, job postings, vehicle listings) and now includes actions (potential actions for search engines) and datasets. Its adoption is driven by SEO benefit—sites with schema markup rank better for rich results—rather than philosophical commitment to semantic web ideals.

## Cultural heritage and linked open data

Cultural heritage institutions were early Semantic Web adopters. Projects like **Europeana** aggregate millions of cultural objects with linked metadata; **CIDOC-CRM** provides an ontology for cultural heritage documentation; **IIIF** standardizes image delivery. These institutions valued linked data for interoperability across collections and for enabling new scholarship (e.g., tracing provenance, mapping relationships between artists and works).

The **Linked Open Data (LOD) cloud** grew from dozens of datasets in 2007 to thousands by the 2010s, but growth stalled as ontology engineering proved harder than expected. Wikidata emerged as the pragmatic successor, offering community-curated structured data without the formality of OWL.

## Future directions

The convergence of knowledge graphs with LLMs is the most active frontier. **KG-enhanced retrieval** (GraphRAG, KAG, Think-on-Graph) uses structured knowledge to ground LLM responses, reducing hallucination and improving multi-hop reasoning. **Neuro-symbolic AI** combines neural pattern recognition with symbolic reasoning: KGs provide the symbolic substrate for logic, explainability, and compositionality that pure neural systems lack.

**Automated KG construction** is improving: LLMs extract entities and relationships from text, generate ontologies, and suggest schema mappings. This lowers the barrier to KG adoption but raises quality concerns—extracted knowledge requires validation.

The long-term vision remains Berners-Lee's: a web of machine-interpretable, linked data that enables automated reasoning and integration. Whether this is realized through formal RDF/OWL or through pragmatic property graphs plus LLMs, the underlying insight—that data should be structured, linked, and machine-accessible—is more relevant than ever.

## Practical implementation considerations

Organizations building knowledge graphs face recurring decisions. **Schema design** should start minimal—a core ontology covering the most important entity and relationship types, extended iteratively as use cases emerge. Over-engineering the ontology upfront is the most common failure mode. **Entity resolution** is often the hardest technical problem: matching "IBM", "International Business Machines", and "IBM Corp." requires fuzzy matching, context, and sometimes human review. **Incremental construction** beats big-bang: start with a high-value subset (e.g., customers and products), prove value, then expand. **Governance** matters as much as technology: who can add entities, who approves ontology changes, and how are conflicts resolved? **Hybrid approaches** combine structured KGs with vector search—KGs for relationships and reasoning, embeddings for semantic similarity.

## Concluding remarks

This treatise has surveyed the field's architecture, history, and open challenges. The durable patterns—structured data models, governed metadata, workflow-driven processes, and AI-augmented access—will continue to shape how organizations manage information.

## Assessment

The Semantic Web is best understood as a vision that was partially realized through different means than originally intended. RDF/OWL/SPARQL remain valuable standards for domains requiring formal semantics, but the broader impact has come through knowledge graphs—pragmatic, graph-structured knowledge bases that power enterprise AI, search, and now LLM grounding. The resurgence of interest through GraphRAG and neuro-symbolic AI suggests the Semantic Web's intellectual legacy is far from exhausted.

---
domain_id: AIIS-15-075
title: Semantic Web, Linked Data, and KOS Quality and Governance
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div12-15
keywords: [semantic web, linked data, URI, RDF, RDFS, OWL, SPARQL, schema.org, knowledge organization quality, governance]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/15_INFORMATION_ORGANIZATION_KNOWLEDGE_STRUCTURES/CH075_SEMANTIC_WEB_LINKED_DATA_KOS_QUALITY.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Semantic Web, Linked Data, and KOS Quality and Governance

## Abstract

The semantic web and linked data represent the convergence of knowledge organization theory with web-scale data infrastructure. This chapter covers the technical stack — URIs as global identifiers, RDF as the data model, RDFS and OWL as the schema and ontology languages, SPARQL as the query language, and linked data principles as the publication architecture — and then addresses the quality and governance problem that determines whether this infrastructure is trustworthy. It presents SPARQL formally with a worked example, explains the five-star linked data scheme, describes schema.org's role as the web's dominant vocabulary, and examines the quality dimensions (accuracy, consistency, completeness, timeliness, provenance) that apply to KOS artifacts themselves — not just the data they describe. The chapter closes with the governance question: who controls the vocabularies and ontologies that structure the world's knowledge, and whether the semantic web's promise of machine-readable meaning will be realized or remain a niche infrastructure for specialists.

## Keywords

semantic web, linked data, URI, RDF, RDFS, OWL, SPARQL, schema.org, knowledge organization quality, governance, linked open data

## 1. The Semantic Web Vision and Reality

### 1.1 Berners-Lee's vision

Tim Berners-Lee's 2001 Scientific American article articulated the semantic web: the web of documents evolving into a web of data, where machines can understand and act on information [ESTABLISHED]. The key insight: HTML describes how to *display* information; semantic web technologies describe what information *means* [ESTABLISHED].

The semantic web stack: URIs identify things, RDF describes relationships between things, RDFS/OWL define vocabularies and constraints, SPARQL queries the data, and inference engines derive new knowledge [ESTABLISHED].

### 1.2 Adoption reality

The semantic web did not achieve its original vision of a universal web of machine-readable meaning — but it succeeded in specific domains: scientific data (Bio2RDF, Wikidata), government data (data.gov), cultural heritage (Europeana), and increasingly, search engines and knowledge graphs [ESTABLISHED]. The practical legacy is that semantic web technologies became the infrastructure for knowledge graphs — the dominant AI-era application of linked data principles [EMERGING].

## 2. Core Technologies

### 2.1 URIs: Global Identification

A URI (Uniform Resource Identifier) is a string that uniquely identifies a resource — not necessarily by location (URL) but by name (URN). In the semantic web, every concept, entity, and relationship gets a URI: `http://xmlns.com/foaf/0.1/Person` identifies the concept "person"; `http://dbpedia.org/resource/Paris` identifies the city of Paris [ESTABLISHED].

URI design embodies knowledge organization decisions: dereferenceable URIs (resolving to descriptions) enable linked data; opaque URIs (identifiers without retrieval) are more stable but less informative [ESTABLISHED]. The choice between readable slugs (`/resource/Paris`) and opaque identifiers (`/resource/abc123`) is a governance and usability tradeoff [CONTESTED].

### 2.2 RDF: The Data Model

RDF (Resource Description Framework) represents knowledge as triples: **subject–predicate–object** statements [ESTABLISHED]. A triple asserts that a subject has a property (predicate) with a value (object):

```
<http://dbpedia.org/resource/Paris>
    <http://dbpedia.org/ontology/country>
    <http://dbpedia.org/resource/France> .
```

Objects may be literals (strings, numbers, dates) or other resources — enabling graph structure [ESTABLISHED]. RDF is schema-free at the instance level: any URI can be used as a predicate, enabling heterogeneous data integration [ESTABLISHED]. The graph model (RDF graphs can be merged by union) is what makes linked data possible — datasets from different sources can be combined without a central schema [ESTABLISHED].

RDF serializations: Turtle (human-readable), RDF/XML (verbose but standard), JSON-LD (JSON-based, web-friendly), N-Triples (canonical) [ESTABLISHED].

### 2.3 RDFS: Lightweight Schema

RDFS (RDF Schema) provides vocabulary definition on top of RDF [ESTABLISHED]:

- `rdfs:Class`, `rdfs:subClassOf`: class hierarchies.
- `rdfs:Property`, `rdfs:domain`, `rdfs:range`: property definitions and constraints.
- `rdfs:label`, `rdfs:comment`, `rdfs:seeAlso`: documentation.

RDFS is deliberately lightweight — it supports hierarchy and basic typing but not complex constraints. Its simplicity enabled broad adoption; its limitation motivated OWL [ESTABLISHED].

### 2.4 OWL: Web Ontology Language

OWL (Web Ontology Language) adds formal logic to RDFS, enabling description-logic reasoning [ESTABLISHED]. OWL 2 profiles balance expressiveness and tractability:

- **OWL EL**: existential restrictions, good for large biomedical ontologies.
- **OWL QL**: query-oriented, rewritable to SQL — used in databases.
- **OWL RL**: rule-based, scalable reasoning.
- **OWL DL**: full description logic, decidable but expensive.

OWL enables inference: if `Paris rdf:type City` and `City rdfs:subClassOf Place`, then `Paris rdf:type Place` follows automatically [ESTABLISHED]. This is the semantic web's key differentiator from plain RDF — ontologies can derive implicit knowledge [ESTABLISHED]. The tradeoff: reasoning complexity grows with expressiveness; OWL DL reasoning is undecidable in general [ESTABLISHED].

### 2.5 Embedding linked data in the web

Linked data does not require a separate infrastructure — it can be embedded directly in web pages. **RDFa** (RDF in attributes) and **microdata** add RDF triples to HTML elements; **JSON-LD** embeds JSON-formatted linked data in a `<script>` tag — now the dominant embedding method [ESTABLISHED]. This is how schema.org markup works: a web page carries its own structured description in JSON-LD, which search engines parse to build knowledge panels and rich results [ESTABLISHED]. The practical effect is that the entire web is a potential linked data source — every page can describe itself in machine-readable form [ESTABLISHED].

### 2.6 SPARQL: The Query Language

SPARQL (SPARQL Protocol and RDF Query Language) queries RDF graphs [ESTABLISHED]. A basic query finds all bindings matching a graph pattern:

```sparql
PREFIX dbo: <http://dbpedia.org/ontology/>
PREFIX dbp: <http://dbpedia.org/property/>

SELECT ?person ?birthYear
WHERE {
  ?person dbo:birthPlace dbr:Paris ;
          dbo:birthYear ?birthYear .
}
```

This finds all people born in Paris with their birth years. SPARQL supports graph patterns (BGPs), filters (`FILTER`), optional clauses (`OPTIONAL`), unions (`UNION`), aggregation (`GROUP BY`, `COUNT`), subqueries, and federation (`SERVICE` for querying remote endpoints) [ESTABLISHED].

SPARQL is the semantic web's SQL — but where SQL queries tables, SPARQL queries graphs [ESTABLISHED]. Major endpoints: DBpedia, Wikidata Query Service, Europeana, PubChem [ESTABLISHED].

## 3. Linked Data Principles

### 3.1 The five-star scheme

Berners-Lee's five-star linked data scheme ranks data publication quality [ESTABLISHED]:

- ★ Available on the web (any format).
- ★★ Available as machine-readable structured data (e.g., Excel, not PDF scan).
- ★★★ Available in a non-proprietary format (e.g., CSV, not XLS).
- ★★★★ Uses URIs to identify things (not just rows).
- ★★★★★ Links to other data (RDF, dereferenceable URIs).

Most government and scientific data achieve 3–4 stars; full linked open data (5 stars) requires RDF with dereferenceable URIs and outbound links [ESTABLISHED].

### 3.2 Linked Open Data cloud

The Linked Open Data cloud (lod-cloud.net) visualizes datasets that publish RDF and link to each other — DBpedia, Wikidata, GeoNames, MusicBrainz, PubChem, and thousands more [ESTABLISHED]. The cloud grew from ~300 datasets in 2007 to thousands today, though growth has slowed and many datasets remain isolated silos [EMERGING — the "linked" promise is partially realized; many datasets link poorly].

### 3.3 Knowledge graphs as the practical successor

The dominant practical application of linked data principles is the knowledge graph: a graph of entities and relationships powering Google Knowledge Panel, Bing, Alexa, and enterprise data platforms [ESTABLISHED]. Knowledge graphs use RDF or property-graph models (see Chapter 48, AIIS-09-048) with ontologies for schema — the semantic web's vision, scaled to industrial deployment [ESTABLISHED]. Wikidata (the free, collaborative knowledge base) is the largest public linked dataset, with ~100 million items [ESTABLISHED].

### 3.4 Linked data in practice: major deployments

The most significant linked datasets illustrate both the promise and the limits of the approach [ESTABLISHED]:

- **DBpedia** (2007–): extracts structured data from Wikipedia infoboxes into RDF — ~4.5 billion triples covering millions of entities; powers Wikipedia's structured content and many research projects.
- **Wikidata** (2012–): the free collaborative knowledge base — ~100 million items with statements, references, and sitelinks; the largest community-governed linked dataset; its data model (items, properties, qualifiers, references) is a pragmatic ontology.
- **GeoNames**: geographical database with ~12 million toponyms; linked to DBpedia and others; demonstrates gazetteer-as-linked-data.
- **Europeana**: aggregates metadata from European cultural institutions into a linked data model; demonstrates cross-institutional data integration.
- **PubChem, ChEBI, UniProt**: scientific linked data for chemistry and biology; demonstrate domain-specific linked data at scale.

These deployments show that linked data works when there is a clear use case, community governance, and sustained funding — and struggles when the motivation is abstract interoperability rather than concrete application [EMERGING].

## 4. schema.org: The Web's Dominant Vocabulary

schema.org is a vocabulary for structured data markup on web pages, developed by Google, Microsoft, Yahoo, and Yandex in 2011 [ESTABLISHED]. It defines types (Person, Organization, Product, Event, Article) and properties, embeddable in HTML via microdata, RDFa, or JSON-LD [ESTABLISHED].

schema.org's success is pragmatic: it is not a formal ontology with logical axioms — it is a lightweight vocabulary designed for search engines to extract structured data [ESTABLISHED]. Billions of web pages carry schema.org markup; Google uses it for rich snippets (star ratings, event times, product prices) [ESTABLISHED]. The lesson: vocabulary design succeeds when it is simple, well-documented, and aligned with a killer application — schema.org's killer app is search [ESTABLISHED].

### 4.2 Limits and lessons of schema.org

schema.org's success is instructive [ESTABLISHED]: it is not a formal ontology — no OWL axioms, no description logic — but a pragmatic vocabulary aligned with a concrete application (search). Its governance is industry-led (a steering group of major search engines) rather than community-consensus-driven, which enables rapid evolution but concentrates control [ESTABLISHED]. The lesson for KOS design is that adoption depends less on formal rigor than on utility and low barrier to entry — a lesson that challenges the semantic web's original top-down ontology vision [CONTESTED]. schema.org also demonstrates vocabulary drift: types and properties accrete over time without formal deprecation, creating a messy but practical vocabulary [ESTABLISHED].

## 5. KOS Quality and Governance

### 5.1 Quality dimensions for KOS artifacts

The quality of a KOS (classification scheme, thesaurus, ontology, vocabulary) can be assessed on dimensions parallel to metadata quality (Chapter 73) [ESTABLISHED]:

- **Accuracy**: do terms correctly represent concepts?
- **Consistency**: are relations logically coherent (no cycles, proper hierarchy)?
- **Completeness**: does the scheme cover its domain?
- **Timeliness**: is it updated as the domain evolves?
- **Interoperability**: can it be mapped to other schemes?
- **Usability**: can users understand and apply it?

Formal quality assessment methods exist: ontology metrics (depth, breadth, relation density), thesaurus evaluation (term coverage, ambiguity rates), and user studies (task completion, satisfaction) [ESTABLISHED].

### 5.2 Ontology quality metrics

Ontologies can be evaluated computationally [ESTABLISHED]:

- **Structural metrics**: number of classes, properties, individuals; average depth and breadth.
- **Logical metrics**: consistency (no contradictions), satisfiability (classes can be instantiated), coherence.
- **Semantic metrics**: term ambiguity, synonym coverage, definition quality.
- **Functional metrics**: reasoning performance, query response time.

Tools like the Ontology Evaluation for Reuse (OntoQA) and the SemQuaRE framework provide automated quality reports [ESTABLISHED]. Quality is domain-dependent — a biomedical ontology demands different rigor than a folksonomy [ESTABLISHED].

### 5.3 Governance of vocabularies and ontologies

The governance question — who decides what concepts exist and how they relate — is the deepest problem in KOS [CONTESTED]:

- **Centralized governance**: standards bodies (W3C, OASIS, ISO) define formal standards; communities maintain specific vocabularies (schema.org steering group, SKOS community) [ESTABLISHED].
- **Community governance**: Wikidata's community model allows anyone to edit — fast and inclusive but prone to inconsistency and vandalism [ESTABLISHED].
- **Institutional governance**: libraries, archives, and museums maintain their own vocabularies (LCSH, AAT, TGN) with editorial processes [ESTABLISHED].
- **Emergent governance**: folksonomies and ML-generated vocabularies have no formal governance — quality emerges from usage patterns [EMERGING].

The governance challenge is scaling: maintaining a vocabulary of 400,000 terms (LCSH) requires an editorial infrastructure; maintaining a knowledge graph of 100 million items (Wikidata) requires community infrastructure; maintaining a web-wide vocabulary (schema.org) requires industry coordination [ESTABLISHED].

### 5.4 The politics of vocabulary

Vocabularies are not neutral — they encode power structures [CONTESTED]. LCSH's historical treatment of marginalized groups, the Western bias in classification schemes (Chapter 71), and the English-centricity of most ontologies are documented problems [ESTABLISHED — the bias is documented; the remedy is contested]. The semantic web inherits these problems at machine scale: a biased ontology produces biased knowledge graphs, which produce biased AI systems [EMERGING]. Vocabulary governance is therefore not just a technical problem but a political one — who gets to define "terrorist," "illegal immigrant," or "fake news" in a machine-readable vocabulary? [CONTESTED].

### 5.5 Provenance and trust in linked data

Linked data inherits the web's trust problem at machine scale [ESTABLISHED]: a triple `(Paris, country, France)` is only as trustworthy as its source. Provenance mechanisms — named graphs, RDF reification, PROV-O annotations — can attach source and derivation information to triples, but adoption is limited [EMERGING]. Trust infrastructure for linked data — digital signatures, authority verification, reputation systems — remains underdeveloped compared to the web's PKI for documents [EMERGING]. As knowledge graphs feed AI systems, the provenance of their triples becomes critical: an AI system reasoning over unverified linked data inherits its errors [EMERGING].

### 5.6 Ontology evaluation frameworks and tools

Formal ontology evaluation has produced several frameworks [ESTABLISHED]:

- **OntoQA**: computes structural metrics (inheritance richness, relationship richness, attribute richness) from the ontology graph — a quantitative profile of ontology design.
- **OntoClean**: evaluates ontological cleanliness — whether properties are essential, rigid, or anti-rigid — using philosophical criteria applied computationally.
- **SemQuaRE**: a quality framework for ontologies covering structural, functional, and usability dimensions.
- **OOPS! (Ontology Pitfall Scanner)**: an automated tool that detects common ontology design pitfalls — e.g., missing domain/range, inverse relationships, naming inconsistencies.
- **User studies**: task-based evaluation measuring whether users can successfully query, browse, or reason with the ontology.

These tools operationalize quality assessment but cannot replace domain expertise — an ontology can be structurally clean and semantically wrong [ESTABLISHED].

## 6. Interoperability in Practice

### 6.1 The interoperability stack

Interoperability operates at multiple levels [ESTABLISHED]:

- **Technical**: can systems exchange data? (syntax, encoding, protocols)
- **Semantic**: do systems understand data the same way? (vocabularies, ontologies, mappings)
- **Syntactic**: do systems structure data the same way? (schemas, formats)
- **Pragmatic**: do systems use data for the same purpose? (context, intent)

Linked data addresses the semantic and syntactic levels; the pragmatic level remains largely unsolved [ESTABLISHED].

### 6.2 Crosswalks vs. shared vocabularies

Two strategies for interoperability [ESTABLISHED]:

- **Crosswalks/mappings**: translate between vocabularies — pairwise, brittle, maintenance-heavy.
- **Shared vocabularies**: converge on common terms — schema.org's strategy, Wikidata's strategy — reduces mappings but requires governance and adoption.

The trend is toward shared vocabularies for common concepts (schema.org for web, Wikidata for entities) and mappings for domain-specific concepts [EMERGING].

### 6.3 Query federation and the SPARQL ecosystem

SPARQL's `SERVICE` clause enables federated queries across distributed endpoints — a query can span DBpedia, Wikidata, and GeoNames simultaneously [ESTABLISHED]. In practice, federation is limited by endpoint availability, latency, and the difficulty of optimizing distributed queries; most production systems materialize (copy) data locally rather than query remotely [ESTABLISHED]. The SPARQL ecosystem includes endpoints (public query services), stores (Virtuoso, Blazegraph, Jena Fuseki, GraphDB), and frameworks (RDFLib, rdflib, pyoxigraph) — a mature but niche toolchain compared to SQL's ubiquity [ESTABLISHED]. Property graph databases (Neo4j, Amazon Neptune) offer an alternative query model (Cypher) that trades RDF's formal semantics for developer ergonomics [ESTABLISHED].

## 7. Limitations and Open Problems

- **Adoption gap**: the semantic web's full vision (ubiquitous machine-readable meaning) remains unrealized; RDF/OWL are complex and sparsely deployed outside specialist communities [ESTABLISHED].
- **Ontology engineering cost**: building and maintaining ontologies is expensive and expertise-dependent; automated ontology learning is immature [ESTABLISHED].
- **Reasoning scalability**: OWL DL reasoning does not scale to web-size graphs; most production systems use lightweight RDFS or property graphs [ESTABLISHED].
- **Vocabulary politics**: who controls semantic infrastructure is a governance question with power implications — largely unresolved [CONTESTED].
- **LLM disruption**: LLMs can generate and interpret natural language without formal ontologies — whether this bypasses or reinforces the need for semantic infrastructure is an open question [EMERGING].
- **Provenance and trust**: linked data inherits the web's trust problems — who vouches for a triple's accuracy? [EMERGING].

### 7.1 The vocabulary–ontology spectrum

KOS quality assessment must recognize that not all KOS artifacts demand the same rigor [ESTABLISHED]. A **folksonomy** needs minimal governance — usage patterns self-organize; a **thesaurus** needs editorial control for consistency; an **ontology** demands logical consistency and formal semantics; a **classification scheme** needs hierarchical integrity and notation stability [ESTABLISHED]. Applying ontology-level rigor to a folksonomy is wasteful; applying folksonomy-level looseness to an ontology is dangerous [ESTABLISHED]. The quality framework must be matched to the artifact's purpose and consumers — a principle that applies equally to library vocabularies, web vocabularies, and AI knowledge graphs [ESTABLISHED].

## 8. Conclusion / Synthesis

The semantic web and linked data represent knowledge organization's encounter with the web: the attempt to make the world's information machine-readable and interoperable at scale. The technical stack — URIs, RDF, RDFS, OWL, SPARQL — provides the machinery; schema.org provides the pragmatic vocabulary; Wikidata provides the collaborative knowledge base; knowledge graphs provide the industrial application. The quality and governance problem is the field's deepest challenge: vocabularies and ontologies are not neutral technical artifacts but contested infrastructure that shapes what machines can know and do. The semantic web's original vision — a universal web of machine-readable meaning — was not realized as imagined, but its descendant, the knowledge graph, is arguably more impactful: it is the semantic layer beneath search engines, AI systems, and enterprise data platforms. Knowledge organization has become infrastructure for artificial intelligence.

## Cross-References

- Chapter 71 (KOS Foundations; AIIS-15-071) — classification schemes are pre-digital KOS; linked data is their machine-readable successor.
- Chapter 72 (Controlled Vocabularies; AIIS-15-072) — SKOS is the RDF representation of thesauri; controlled vocabularies become linked data.
- Chapter 73 (Metadata, Schemas, Crosswalks; AIIS-15-073) — schema.org, Dublin Core, and PROV are the vocabularies of linked data metadata.
- Chapter 74 (Cataloging; AIIS-15-074) — BIBFRAME is cataloging's linked-data encoding; PIDs are URI infrastructure.
- Chapter 47 (Ontologies and Semantic Web; AIIS-09-047) — OWL, description logics, and ontology engineering in depth.
- Chapter 48 (Knowledge Graphs; AIIS-09-048) — knowledge graphs as the industrial application of linked data.
- Chapter 76 (Information Retrieval; AIIS-16-076) — semantic search and knowledge-graph-enhanced retrieval.
- Chapter 63 (Data Preparation and Integration; AIIS-13-063) — entity resolution and data integration at web scale.
- Chapter 22 (AI Ethics and Governance; division 22) — vocabulary bias, AI governance, and the politics of semantic infrastructure.

## References / Further Reading

- Berners-Lee, T., Hendler, J., & Lassila, O. (2001). The semantic web. *Scientific American*, 284(5), 34–43.
- Berners-Lee, T. (2006). Linked data. *Design Issues*, W3C.
- W3C. (2014). *RDF 1.1 Concepts and Abstract Syntax*. W3C Recommendation.
- W3C. (2014). *OWL 2 Web Ontology Language*. W3C Recommendation.
- W3C. (2013). *SPARQL 1.1 Query Language*. W3C Recommendation.
- W3C. (2009). *SKOS Simple Knowledge Organization System Reference*. W3C Recommendation.
- Guha, R. V., McCool, R., & Miller, E. (2008). Semantic Web Programming for the Absolute Beginner. *The Semantic Web*, 3.
- Hogan, A., et al. (2021). *Knowledge Graphs*. ACM Books.
- Hitzler, P., Krötzsch, M., & Rudolph, S. (2012). *Foundations of Semantic Web Technologies*. CRC Press.
- Heath, T., & Bizer, C. (2011). *Linked Data: Evolving the Web into a Global Data Space*. Morgan & Claypool.
- Auer, S., Bizer, C., Kobilarov, G., Lehmann, J., Cyganiak, R., & Ives, Z. (2007). DBpedia: A nucleus for a web of open data. *ISWC*.
- Vrandečić, D., & Krötzsch, M. (2014). *Wikidata: A Free Collaborative Knowledge Base*. CACM.
- schema.org. (2024). *Schema.org Vocabulary*. schema.org.
- Noy, N. F., & McGuinness, D. L. (2001). *Ontology Development 101*. Stanford Knowledge Systems Laboratory.

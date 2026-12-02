---
id: ontologies-semantic-web
title: "Ontologies, Knowledge Graphs, and the Semantic Web"
domain: artificial_intelligence
subdomain: knowledge_representation
abstract: "A treatise on ontologies and knowledge graphs: definitions, description-logic semantics, ontology engineering methodology, knowledge graph construction and completion, and applications of structured knowledge in AI systems."
keywords: ["ontology", "knowledge graph", "RDF", "OWL", "semantic web", "linked data"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Gruber, T. R. (1993). A translation approach to portable ontology specifications. Knowledge Acquisition, 5(2), 199–220."
  - "Baader, F. et al. (2017). The Description Logic Handbook, 2nd ed. Cambridge University Press."
  - "Hogan, A. et al. (2021). Knowledge Graphs. ACM Computing Surveys, 54(4)."
  - "W3C OWL 2 Web Ontology Language documents (2023 recommendation series)."
evidence_class: officially_specified
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/25_ARTIFICIAL_INTELLIGENCE/06_ontologies_semantic_web.md
document_type: document
last_reviewed: 2026-11-25
---

# Ontologies, Knowledge Graphs, and the Semantic Web









## What is an ontology?

An **ontology** is an explicit, formal specification of a shared conceptualization (Gruber, 1993). In AI practice it is a set of classes (concepts), properties (relations), axioms (constraints and definitions), and instances, organized so that automated reasoning can check consistency and derive implicit facts. In the Semantic Web stack, ontologies are expressed in **OWL 2** (W3C Recommendation, 2012/2023 series), built on **RDF** for data and **RDFS/OWL** for vocabulary. RDF represents facts as triples `(subject, predicate, object)`; OWL adds class hierarchies, property restrictions, disjointness, cardinality, and logical constructors mapped to description logics.

## Description-logic foundations

OWL 2 profiles correspond to tractable DL fragments:

- **OWL 2 EL**: polynomial-time reasoning for large biomedical ontologies (SNOMED CT, ~350k classes; Gene Ontology).
- **OWL 2 RL**: rule-based reasoning compatible with Datalog engines.
- **OWL 2 QL**: query rewriting over relational databases.
- **OWL 2 DL**: full expressive power (ExpTime-complete reasoning).

Reasoners (HermiT, Pellet, FaCT++, Konclude) implement these decision procedures. Key inference services: **classification** (computing the class hierarchy), **satisfiability** (does a class have instances?), **instance checking**, and **realization** (assigning instances to most specific classes).

## Building ontologies

Ontology engineering methodology (Noy & McGuinness's "Ontology Development 101"; METHONTOLOGY; NeOn) typically includes:

1. **Scope and competency questions**: what questions must the ontology answer?
2. **Reusing existing vocabularies** (upper ontologies like BFO, DOLCE, schema.org).
3. **Conceptualization**: classes, hierarchies (is-a), properties (object vs. datatype), axioms.
4. **Formalization**: choosing an OWL profile, encoding axioms.
5. **Population**: adding instances, often via extraction from text/databases.
6. **Evaluation**: consistency checking, competency-question testing, coverage metrics.

Costs scale with domain complexity; biomedical ontologies represent decades of expert curation. Tools: Protégé (the dominant open-source ontology editor), WebProtégé, and increasingly LLM-assisted ontology construction (e.g., auto-generating candidate axioms from text, though quality requires expert validation).

![Empirical scaling: O(n) vs O(n log n) vs O(n²) timings](assets/big_o.png) <!-- asset:cs_main-big_o.png -->

![Sorting algorithm timing comparison (simulated)](assets/sort_scaling.png) <!-- asset:cs_main-sort_scaling.png -->

## Knowledge graphs

A **knowledge graph (KG)** is a graph of entities and typed relations, often materialized as RDF triples or property graphs (Neo4j, Amazon Neptune, RDF stores like Virtuoso). Major KGs:

- **Wikidata** (Wikimedia): crowd-sourced, ~100M+ items, SPARQL-queryable.
- **Freebase** (archived 2016, now hosted by Google/Meta as part of Wikidata lineage) and **DBpedia** (extracted from Wikipedia infoboxes).
- **Google Knowledge Graph**: powers knowledge panels; proprietary.
- **Domain KGs**: UMLS/SNOMED (biomedical), schema.org (web markup), enterprise KGs.

KG **completion** (link prediction) embeds entities/relations via models like TransE (`h + r ≈ t`), ComplEx, RotatE (Sun et al., 2019), or GNN-based methods; coverage remains far from complete, and embeddings can hallucinate plausible-but-false links.

## Applications in AI

- **RAG**: KGs provide structured grounding for retrieval-augmented generation — query decomposition over relations, fact verification, and multi-hop reasoning paths.
- **Question answering**: semantic parsing maps questions to SPARQL/SQL over KGs (KBQA systems; QALD benchmarks).
- **Explainability**: KG paths offer human-readable evidence chains for model outputs.
- **Data integration**: ontologies mediate heterogeneous schemas.
- **Constraint enforcement**: ontological axioms can validate generated content.

## Challenges

- **Ontology alignment/matching**: merging independently built ontologies remains partially manual.
- **Coverage vs. precision**: crowdsourced KGs contain errors; embeddings amplify noise.
- **Dynamics**: real-world facts change; temporal modeling (4D fluents, RDF-star reification) is immature.
- **LLM-era question**: whether neural models will subsume symbolic KGs or need them as auditable substrate is an active research question; current consensus favors hybrid use rather than replacement.

## Formal semantics of RDF and OWL

RDF represents knowledge as triples `(subject, predicate, object)`, typically written as `<subject> <predicate> <object>`. A set of triples forms a directed graph. RDF itself is schema-light: it does not prescribe what predicates mean, only how statements are structured. RDFS adds classes, subclasses, domains, ranges, and basic inference. OWL adds richer description logic constructs, enabling precise classification and consistency checking.

In description logic notation, a concept `C` denotes a set of individuals, a role `R` a binary relation, and axioms constrain the interpretation. For example, `Student ⊑ Person` means every student is a person; `∃enrolledIn.Course ⊑ Student` means anyone enrolled in a course is a student; `∀hasPrerequisite.Course` means all prerequisites are courses. Reasoners such as HermiT and Pellet perform satisfiability, subsumption, and instance checking over these axioms.

The semantics matter because they determine what can be inferred. If `Alice rdf:type Student` and `Student rdfs:subClassOf Person`, then `Alice rdf:type Person` is entailed. If the ontology says every person has exactly one birth date, a reasoner can detect inconsistent data with two birth dates. These inferences are not just conveniences; they are the basis for data integration, validation, and query answering.

## Ontology engineering methodology

Building an ontology is not merely writing axioms; it is a socio-technical process. The typical lifecycle includes specification, conceptualization, formalization, implementation, evaluation, and maintenance. Specification defines scope, competency questions, and intended users. Conceptualization identifies concepts, relations, and constraints through workshops or literature review. Formalization chooses a representation language such as OWL or a simpler schema. Implementation encodes the ontology in a tool like Protégé. Evaluation tests whether the ontology answers competency questions and supports reasoning tasks.

Competency questions are crucial. A good ontology should answer questions such as "Which courses require CS101?" or "Which employees are eligible for project X?" If it cannot answer them, it is incomplete. If it answers them incorrectly, it is inconsistent. Evaluation should include both logical tests and user studies.

Ontology reuse is common. Upper ontologies such as BFO or DOLCE provide general categories; domain ontologies such as SNOMED CT for medicine or schema.org for web data provide specialized vocabularies. Alignment maps equivalent or related concepts across ontologies, enabling integration. However, alignment is error-prone: similar names may have different meanings, and identical meanings may have different names.

## Knowledge graph construction

A knowledge graph is a graph of entities and relations, often stored as RDF triples or property graphs. Construction typically involves entity extraction, relation extraction, entity resolution, and schema alignment. Entity extraction identifies mentions of people, places, organizations, and concepts. Relation extraction identifies predicates such as `worksFor`, `locatedIn`, or `causedBy`. Entity resolution merges duplicate mentions that refer to the same real-world entity. Schema alignment maps extracted relations to ontology terms.

Knowledge graph completion predicts missing links. Methods include embedding models such as TransE and ComplEx, graph neural networks, and rule mining. Embeddings represent entities and relations as vectors and score triples by plausibility. They are scalable but may violate logical constraints. Rule mining discovers patterns such as "if A is located in B and B is part of C, then A is in C." Hybrid systems combine both.

Quality is a major challenge. Knowledge graphs may contain errors, outdated facts, or biased sources. Provenance tracking helps: each triple should record where it came from and when it was asserted. Confidence scores help prioritize facts. Human curation remains necessary for high-stakes domains.

## Applications in AI

Ontologies and knowledge graphs support question answering, recommendation, search, and reasoning. In question answering, a system may parse a question into a SPARQL query over a knowledge graph. In recommendation, ontological categories help explain why items are similar. In search, semantic annotations improve retrieval beyond keyword matching. In reasoning, ontologies provide constraints and background knowledge for planners or expert systems.

Large language models increasingly use retrieval over knowledge graphs or structured documents. Rather than relying solely on parametric memory, systems can query external knowledge for facts, citations, or relationships. This hybrid approach can improve factuality and reduce hallucination, but it requires robust entity linking and query generation.

## Comparison of representation choices

| Representation | Expressiveness | Inference | Scalability | Best use |
|---|---|---|---|---|
| RDF triples | Low-medium | SPARQL, RDFS | High | Linked data, integration |
| OWL ontology | High | Description logic | Medium | Domain modeling, reasoning |
| Property graph | Medium | Graph queries | High | Flexible, scalable graphs |
| Embedding model | Low | Similarity scoring | Very high | Link prediction, recommendation |
| Hybrid | High | Combined | Medium-high | Modern AI systems |

## Worked example: a university ontology

Suppose we model courses, instructors, students, and enrollment. Classes include `Course`, `Instructor`, `Student`, and `Department`. Relations include `taughtBy`, `enrolledIn`, `hasPrerequisite`, and `memberOf`. Axioms might state that every course is taught by exactly one instructor, every student is enrolled in at most six courses per semester, and every graduate course has at least one prerequisite.

A SPARQL query can retrieve all courses taught by a specific instructor. A reasoner can infer that a student enrolled in a graduate course must have completed its prerequisites. A knowledge graph embedding can predict likely enrollments based on similar students and courses. A recommendation system can explain suggestions using ontology paths: "You may like CS401 because you completed CS201, which is a prerequisite."

## Challenges and limitations

Ontologies face several challenges. Scope creep: trying to model everything leads to unwieldy ontologies. Maintenance burden: knowledge changes and ontologies must be updated. Semantic ambiguity: terms may have multiple meanings across domains. Scalability: reasoning over large ontologies can be expensive. User adoption: ontologies are often too complex for non-experts.

There is also a tension between expressiveness and usability. More expressive logics enable richer reasoning but require more expertise and computation. Simpler schemas are easier to use but may not support complex queries. The right choice depends on the application and the users.

## Exercises

1. Design an ontology for a hospital domain. Identify classes, relations, and competency questions.
2. Write a SPARQL query to find all courses that satisfy a set of constraints.
3. Explain how entity resolution differs from ontology alignment.
4. Compare TransE and a graph neural network for knowledge graph completion.
5. Propose a hybrid system that uses a knowledge graph and a language model for question answering.

## Practical recommendations

Start with a clear scope and competency questions. Reuse existing ontologies where possible. Use the simplest representation that meets requirements. Invest in data quality and provenance. Test reasoning performance and user usability. Plan for maintenance and evolution. Finally, integrate ontologies with other AI components rather than treating them as isolated artifacts.

## Ontology design patterns

Good ontology design follows reusable patterns. The **entity-attribute-value** pattern represents properties as triples, which is flexible but can be verbose. The **class-subclass** pattern supports inheritance and is intuitive for hierarchies. The **part-whole** pattern models composition, such as "engine is part of car." The **role** pattern models relations between entities, such as "person plays role of instructor." The **event** pattern models actions and their participants, useful for temporal reasoning.

Each pattern has trade-offs. Entity-attribute-value is easy to extend but may not support complex constraints. Class-subclass is intuitive but can lead to deep hierarchies that are hard to maintain. Part-whole is powerful for physical objects but may not apply to abstract concepts. Roles are flexible but require careful modeling to avoid ambiguity. Events are essential for temporal reasoning but add complexity.

A common mistake is mixing patterns inconsistently. For example, representing "author" both as a class and as a relation can cause confusion. A better approach is to choose a primary pattern and use others only when necessary. Consistency improves reasoning and maintainability.

## Reasoning services and inference

Ontology reasoners perform several tasks. **Classification** computes the subsumption hierarchy: which classes are subclasses of others. **Consistency checking** detects contradictions, such as an individual belonging to two disjoint classes. **Instance checking** determines whether an individual belongs to a class. **Realization** computes all classes an individual belongs to. These services are essential for validation and query answering.

Reasoning can be exact or approximate. Exact reasoners guarantee correctness but may be slow. Approximate reasoners trade accuracy for speed. For large ontologies, approximate reasoning may be necessary. However, approximate results should be clearly labeled to avoid misuse.

Query answering can be done in two ways. **Ontology-mediated query answering** rewrites user queries using ontology axioms before executing them on data. For example, a query for "all employees" may be expanded to include subclasses like "engineers" and "managers." **Query rewriting** can also incorporate constraints, such as excluding terminated employees. This improves recall and precision.

## Knowledge graph embeddings and neural-symbolic integration

Knowledge graph embeddings represent entities and relations as vectors. The score of a triple `(h, r, t)` is computed by a function of their embeddings, such as distance or dot product. TransE models relations as translations: `h + r ≈ t`. ComplEx uses complex-valued embeddings to handle asymmetric relations. These models are scalable and can predict missing links, but they may not respect logical constraints.

Neural-symbolic integration combines embeddings with symbolic reasoning. For example, a system may use embeddings to retrieve candidate facts and a symbolic reasoner to verify them. This can improve accuracy and explainability. However, integrating the two is nontrivial: embeddings may produce inconsistent results, and symbolic reasoning may be too slow for large graphs.

## Evaluation and benchmarking

Evaluating ontologies and knowledge graphs requires multiple metrics. **Coverage** measures how much of the domain is represented. **Accuracy** measures whether facts are correct. **Consistency** measures whether the ontology is logically coherent. **Usability** measures whether users can query it effectively. **Performance** measures reasoning and query speed.

Benchmark datasets such as LUBM (Lehigh University Benchmark) and SP2B provide standardized tests. However, benchmarks may not reflect real-world complexity. Evaluation should include both synthetic and real data, and should measure end-to-end performance rather than isolated components.

## Case studies

In healthcare, ontologies such as SNOMED CT support clinical decision support, interoperability, and research. They enable standardized coding of diseases, procedures, and medications. However, they are complex and require specialized expertise to use effectively.

In e-commerce, schema.org provides a vocabulary for product data, enabling rich snippets and better search. Knowledge graphs power product recommendations and question answering. However, data quality and entity resolution remain challenges.

In scientific research, ontologies such as the Gene Ontology support functional annotation and data integration. They enable researchers to query genes by biological process, molecular function, or cellular component. However, ontology evolution and community adoption are ongoing challenges.

## Exercises: advanced ontology problems

1. Design an ontology for a smart city domain. Include classes for sensors, events, infrastructure, and services. Identify competency questions.
2. Implement a simple knowledge graph embedding model and evaluate it on a small dataset.
3. Compare ontology-mediated query answering with direct SPARQL querying. When is each more appropriate?
4. Propose a method for detecting and resolving inconsistencies in a large knowledge graph.
5. Design a hybrid system that uses a language model and a knowledge graph for question answering. Identify failure modes.

## Future directions

Ontologies and knowledge graphs are evolving with the rise of large language models. Future systems may use ontologies to constrain and verify LLM outputs, while LLMs may assist in ontology construction and maintenance. The challenge is to integrate symbolic and neural approaches in a way that preserves both accuracy and explainability.

A practical roadmap is to start with a narrow domain, define clear competency questions, and build incrementally. Use existing ontologies and vocabularies where possible. Invest in data quality and provenance. Test reasoning and query performance early. Plan for maintenance and evolution. Finally, integrate ontologies with other AI components rather than treating them as isolated artifacts.

## References within the treatise



Gruber (1993); Noy & McGuinness (2001); Baader et al. (2017); Hogan et al. (2021); Sun et al. (2019) RotatE; Bordes et al. (2013) TransE; W3C OWL 2 specifications.

## SPARQL query language in depth

SPARQL is the W3C-standard query language for RDF graphs. Its core is the **triple pattern**: a query like

```sparql
SELECT ?student ?course WHERE {
  ?student rdf:type ex:Student .
  ?student ex:enrolledIn ?course .
  ?course ex:hasPrerequisite ex:CS101 .
}
```

binds variables `?student` and `?course` to every triple matching the pattern. Beyond basic graph patterns, SPARQL provides:

- **FILTER**: constrain solutions with expressions (`FILTER(?year > 2020)`), including regex (`REGEX`), arithmetic, and `EXISTS`/`NOT EXISTS` for nested patterns.
- **OPTIONAL**: left-outer-join semantics — bindings that fail the optional pattern are kept with unbound variables.
- **UNION**: disjunctive patterns.
- **Aggregates**: `COUNT`, `SUM`, `AVG`, `GROUP BY`/`HAVING` — making SPARQL Turing-complete.
- **Subqueries** and **property paths** (`ex:partOf*` for transitive closure; `*`, `+`, `?` path operators) — paths are evaluated without materializing transitive axioms.
- **CONSTRUCT/ASK/DESCRIBE**: the query forms beyond `SELECT` — `CONSTRUCT` materializes inferred triples into a new graph; `ASK` returns a boolean; `DESCRIBE` returns an RDF description of a resource.

Two important semantics details: SPARQL operates over **bag semantics** for solutions (duplicates possible) and uses three-valued logic for filters — `ERROR` in an expression filters out the solution. When used with an OWL reasoner, SPARQL queries are typically answered against the **inferred closure**: the reasoner materializes (or computes on the fly) all entailed triples so that `rdf:type` queries return implied types. OWL 2 QL profile pushes the reasoning into SQL: ontology axioms are compiled into query rewrites executed by an RDBMS, which is how very large datasets (billions of triples) can be queried without a dedicated triple store.

A typical hybrid architecture pairs a triple store (GraphDB, Virtuoso, Blazegraph, or cloud-managed endpoints) with an ontology loaded for reasoning, a mapping layer (R2RML/RML) linking relational or document data to ontology terms, and a query service. Linked Data principles add HTTP content negotiation and dereferenceable URIs so each resource's triples can be fetched directly — the basis of the "follow your nose" data integration pattern.

## Property graphs versus RDF stores

A persistent modeling debate is whether to store knowledge as RDF triples or as **property graphs** (nodes with key-value properties and labeled, directed edges — the model of Neo4j, Amazon Neptune's openCypher mode, and the openCypher/GQL query ecosystem). The trade-offs:

| Dimension | RDF triple store | Property graph |
|---|---|---|
| Identity | Global IRIs; Linked Data interop | Local node keys; weaker interop |
| Schema | Optional vocabulary (OWL/RDFS) | Usually schemaless or app-defined |
| Query | SPARQL (standardized) | Cypher/GQL (GQL now ISO-standardized, 2024) |
| Reasoning | Native OWL/DL inference | Rare; usually external or absent |
| Native metadata | Everything is a triple | Properties on nodes/edges |
| Maturity for AI | Strong in life sciences, government | Strong in fraud, recommendations, graph ML |

In practice the distinction blurs: RDF stores increasingly support property-graph-like features (named graphs, reification), and property-graph databases expose RDF ingestion (Neptune's RDF mode, Apache Jena). For AI pipelines the deciding factor is usually whether reasoning-grade semantics (OWL axioms) or high-throughput graph analytics (graph neural networks, path queries over billions of edges) dominate — and many systems run both and federate.

## Temporal and evolving knowledge graphs

Real-world facts are time-indexed, but classical RDF triples have no built-in time dimension. Approaches include:

- **Reification**: represent each statement's metadata (time, source, confidence) as a separate resource connected by `rdf:subject`, `rdf:predicate`, `rdf:object` — verbose but standard.
- **Named graphs**: attach statements to a graph identifier encoding time or provenance (`GRAPH <t/2024>`), giving quad semantics at modest cost.
- **RDF-star / SPARQL-star** (now RDF 1.2 working drafts): annotate individual triples directly, `(<<s p o>> :validFrom "2020")` — the practical successor to reification.
- **Time-indexed models** in the Datalog/CKG literature: four-dimensional fluents in description logic, or OWL-Time ontology for interval relations.

Temporal KGs matter for AI because retrieval systems must distinguish "was true" from "is true"; without this, RAG pipelines confidently cite outdated facts. Snapshot-based versioning (Wikidata's full history, YAGO's temporal annotations) is the current state of the art.

## Exercises (continued)

1. Write a SPARQL query using a property path that finds all courses reachable through transitive `hasPrerequisite` links from a given course.
2. Encode the university ontology from the worked example in OWL 2 EL and state which axioms must be dropped to remain in EL (hint: cardinality restrictions on object properties are restricted in EL).
3. Compare storing a company's supply-chain graph as RDF versus property graph; list two queries each representation answers more naturally.
4. Design a temporal annotation scheme for a KG of geopolitical events using named graphs; describe how to answer "what was true in 2020?"
5. Research one real-world KG (e.g., Wikidata, SNOMED CT, Google Knowledge Graph). Describe its scale, community model, and one known data-quality issue.

## Further reading

- Hogan et al. (2021), *Knowledge Graphs*, ACM Computing Surveys — the standard survey.
- Baader et al. (2017), *The Description Logic Handbook*, 2nd ed. — formal semantics of OWL profiles.
- W3C OWL 2 and SPARQL 1.1 specifications; ISO/IEC 39075 GQL standard for property-graph querying.
- Noy & McGuinness, "Ontology Development 101" — the canonical introductory methodology.
- Edge et al. (2024), *From Local to Global: A Graph RAG Approach to Query-Focused Summarization* — modern LLM+KG hybridization.

---
domain_id: AIIS-09-047
title: Ontologies and Semantic Web Languages
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div09-11
keywords: [ontology, description logic, OWL, RDFS, RDF Schema, upper ontology, domain ontology, ontology alignment, ontology engineering]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/09_KNOWLEDGE_REPRESENTATION_REASONING/CH047_ONTOLOGIES_SEMANTIC_WEB.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Ontologies and Semantic Web Languages

## Abstract

An ontology is a formal, explicit specification of a shared conceptualization: it defines the classes, properties, and constraints that give meaning to data in a domain. This chapter develops the theory and engineering of ontologies for knowledge representation. We cover the philosophical and computational foundations (what an ontology is, levels of ontological generality, the open- vs closed-world divide), the formal machinery of description logics (ALC through SROIQ) that underlies OWL, the W3C semantic web stack (RDF, RDFS, OWL 2, SPARQL), ontology engineering methodologies (upper/domain/application ontologies, competency questions, Methontology, NeOn), and the hard problems of ontology alignment, merging, validation, and evolution. We close with open problems — ontology learning, ontology-mediated querying, neuro-symbolic use of ontologies — and position ontologies within the broader knowledge representation architecture (CH046, CH048–CH050).

## Keywords

ontology, description logic, OWL, RDF Schema, semantic web, upper ontology, ontology engineering, alignment, open world assumption

## 1. Introduction

Ontologies are the most successful large-scale knowledge representation technology in deployed use. Schema.org annotates much of the web; Wikidata, DBpedia, and domain ontologies in biomedicine (SNOMED CT, Gene Ontology), geography, and manufacturing structure billions of facts [ESTABLISHED]. Unlike ad hoc graph schemas, ontologies carry formal semantics that license *inference* — the reason they belong to knowledge representation rather than mere data modeling (CH046).

An ontology answers: *what kinds of things exist in this domain, what properties can they have, and what constraints must hold?* It provides the intensional backbone (CH046, Section 2.2) against which instance data (ABox) is interpreted. This chapter covers the theory and languages; CH048 treats the graph data models (RDF, property graphs) that instantiate ontologies at scale.

## 2. What Is an Ontology?

### 2.1 Definitions and levels of generality

Gruber's canonical definition: "a specification of a conceptualization" [ESTABLISHED] — a formal account of the objects, concepts, and relations assumed by a community, plus constraints on their use. A *conceptualization* is an abstract view of the world; an ontology commits to it explicitly.

Ontologies stratify by generality [ESTABLISHED]:

- **Upper (top-level) ontologies**: domain-independent categories — e.g., BFO (Basic Formal Ontology), DOLCE, SUMO, Cyc. Provide shared foundations; criticized for being too abstract to drive practical modeling [CONTESTED].
- **Domain ontologies**: concepts of a field — Gene Ontology (molecular functions), SNOMED CT (clinical terms), FIBO (finance), PROV (provenance).
- **Application/ core ontologies**: task-specific modules composed of domain ontologies (e.g., a clinical-trial ontology combining SNOMED, RxNorm, and temporal modules).
- **Instance data (ABox)**: the individuals and assertions — technically not part of the ontology but inseparable in practice.

### 2.2 Ontology vs taxonomy vs thesaurus vs schema

These are often conflated [ESTABLISHED]:

- **Taxonomy**: hierarchical classification only (is-a trees).
- **Thesaurus**: controlled vocabulary with equivalence/associative relations, weak semantics (Division 15).
- **Schema** (database): structural constraints on records, usually closed-world.
- **Ontology**: formal semantics + logical axioms enabling inference; open-world capable.

The critical addition is *axiomatization*: ontologies don't just name categories, they state necessary conditions, disjointness, cardinality, and property characteristics that support reasoning.

## 3. Formal Foundations: Description Logics

### 3.1 The description logic family

Description logics (DLs) are decidable fragments of first-order logic designed for ontology languages. The core language ALC provides [ESTABLISHED]:

- **Concept names** $A, B$ and **role names** $R$.
- **Concept constructors**: negation $\neg C$, conjunction $C \sqcap D$, disjunction $C \sqcup D$, existential restriction $\exists R.C$, universal restriction $\forall R.C$, top $\top$, bottom $\bot$.
- **TBox** (terminological box): general axioms $C \sqsubseteq D$ (subsumption), equivalence $C \equiv D$, disjointness $C \sqcap D \sqsubseteq \bot$.
- **ABox** (assertional box): assertions $C(a)$, $R(a,b)$.

Standard DLs extend ALC: **SHOIN** (the basis of OWL DL) adds transitive roles, role hierarchies, inverse roles, number restrictions, nominals; **SROIQ** (OWL 2 DL) adds complex role inclusions, reflexivity, qualified number restrictions, and datatypes [ESTABLISHED].

### 3.2 Reasoning services and complexity

DL reasoners (HermiT, Pellet, FaCT++, Konclude) provide [ESTABLISHED]:

- **Subsumption**: is $C \sqsubseteq D$ entailed?
- **Classification**: compute the subsumption hierarchy.
- **Consistency**: is the TBox/ABox satisfiable?
- **Instance checking**: does $a$ belong to $C$?
- **Realization**: compute the most specific concepts of each individual.

Complexity: ALC subsumption is ExpTime-complete; SROIQ is NExpTime-complete — yet optimized reasoners handle large ontologies in practice, illustrating the gap between worst-case complexity and typical performance [ESTABLISHED].

### 3.3 Model-theoretic semantics and the open world assumption

DL semantics are Tarskian: concepts denote sets, roles denote binary relations on a domain; axioms constrain admissible interpretations [ESTABLISHED]. Crucially, DLs adopt the **open world assumption (OWA)**: an individual not known to belong to class $C$ is *not* assumed outside it — absence of evidence is not evidence of absence. This contrasts with databases' closed world assumption (CWA), where unstated facts are false. OWA is essential for web-scale integration (you can't assume you know everything) but routinely surprises practitioners who expect unique-name and closed-world database semantics [ESTABLISHED]. Under OWA, `differentFrom` axioms must be explicit, and "no value found" ≠ "no value exists."

The *unique name assumption* (UNA) — distinct names denote distinct individuals — is optional in DLs and typically off on the web, where the same entity may appear under multiple URIs. This is precisely the entity-resolution problem that knowledge graphs must solve (CH048) and that makes web-scale OWL reasoning harder than textbook examples suggest [ESTABLISHED].

### 3.4 Reasoning algorithms: tableaux and consequence-driven methods

DL reasoning is dominated by two algorithmic families [ESTABLISHED]:

- **Tableaux algorithms**: test satisfiability by constructing a model (a tree of individuals and role successors), detecting clashes (e.g., $A(a) \wedge \neg A(a)$), and applying expansion rules for constructors. Backtracking search makes them complete but potentially exponential.
- **Consequence-driven / hyperresolution-style methods**: precompute subsumption relationships bottom-up, used by tractable reasoners like ELK for OWL EL ontologies (e.g., SNOMED CT) where classification completes in seconds-to-minutes at hundreds of thousands of concepts.

Optimizations include absorption (rewriting axioms to reduce nondeterminism), lazy unfolding, and modular decomposition — extracting sub-ontologies to reason over independently. The practical lesson: *ontologies must be engineered for their reasoner*, not just for expressiveness [ESTABLISHED].

## 4. The Semantic Web Stack and W3C Standards

### 4.1 RDF: the data model

RDF (Resource Description Framework) represents knowledge as directed labeled graphs: *subject–predicate–object* triples $(s, p, o)$ where $s$ is a resource (URI), $p$ a property (URI), and $o$ a resource or literal [ESTABLISHED]. RDF 1.1 added named graphs (quads: triple + graph name) for provenance and context. RDF is deliberately minimal — it says nothing about what properties *mean*; semantics come from vocabularies/ontologies layered on top.

### 4.2 RDFS: lightweight vocabulary semantics

RDF Schema adds [ESTABLISHED]:

- `rdfs:subClassOf`, `rdfs:subPropertyOf` (transitive hierarchies)
- `rdfs:domain`, `rdfs:range` (property typing)
- `rdfs:Class`, `rdfs:Datatype`, `rdfs:Literal`
- Basic reasoning: class/property hierarchy closure, type inference from domain/range.

RDFS is decidable and cheap but weak: no disjointness, no cardinality, no complex class expressions. It suits annotation and light integration, not deep reasoning.

### 4.3 OWL 2: the ontology language

OWL 2 (Web Ontology Language) is the W3C standard for ontologies with DL semantics [ESTABLISHED]. Profiles trade expressivity for tractability:

| Profile | Expressivity | Complexity | Use case |
|---|---|---|---|
| OWL 2 EL | Existential, conjunction, range | PTIME | Large biomedical ontologies (SNOMED-scale) |
| OWL 2 QL | Limited, query-safe | AC0 in data | Ontology-mediated data access |
| OWL 2 RL | Rule-expressible | PTIME | Rule engines, scalable reasoning |
| OWL 2 DL | Full SROIQ | NExpTime | Maximum expressiveness |

OWL 2 DL is the flagship; the profiles exist because different applications need different complexity/expressivity points on the trade-off curve [ESTABLISHED].

### 4.4 SPARQL and the ecosystem

SPARQL is the query language for RDF graphs: graph pattern matching, filters, aggregation, federation, and (in SPARQL 1.1) updates and named graphs [ESTABLISHED]. Reasoning can be layered: materialization (precompute inferences into the graph), query rewriting (translate queries over the ontology into queries over data), or hybrid. The ecosystem includes triple stores (GraphDB, Virtuoso, Jena, RDF4J, Oxigraph), reasoners (HermiT, Pellet, ELK for OWL EL), and editors (Protégé, WebProtégé, TopBraid).

### 4.5 Ontology-mediated data access (OMDA)

A deployment pattern of growing importance: keep data in conventional databases (relational, NoSQL), define an ontology over it, and answer SPARQL queries by *rewriting* them into SQL/other queries that incorporate ontological inference [ESTABLISHED]. OWL 2 QL was specifically designed for this: its expressivity guarantees that query rewriting is tractable and data complexity is in AC0. OMDA gives organizations ontology semantics without migrating to triple stores — arguably the most successful commercial use of description logics.

### 4.6 Querying and integration patterns

Beyond OMDA, three reasoning deployment modes dominate [ESTABLISHED]: (a) **materialization** — run the reasoner offline, store inferred triples, query the enlarged graph fast (works when data is stable); (b) **query-time reasoning** — reasoner answers SPARQL with on-the-fly inference (flexible, slower); (c) **hybrid** — materialize cheap/tractable inferences, reason at query time for complex ones. Large deployments (e.g., clinical decision support) typically materialize TBox inferences and query-time-reason over ABox only.

### 4.7 Beyond the semantic web: property graphs and SHACL

Not all graph data is RDF. Property graphs (Labeled Property Graph model: nodes/edges with arbitrary key-value properties — Neo4j, Neptune, JanusGraph) offer schema flexibility and performant traversal but weaker formal semantics [ESTABLISHED]. SHACL (W3C Shapes Constraint Language) adds closed-world validation constraints to RDF — effectively allowing ontologies to specify what a *valid instance graph* looks like, bridging open-world semantics and database-style integrity [ESTABLISHED]. The RDF/property-graph distinction and convergence strategies are treated in CH048.

## 5. Ontology Engineering

### 5.1 Methodologies

Ontology engineering is a lifecycle discipline [ESTABLISHED]:

1. **Specification**: define scope, purpose, intended users, competency questions (questions the ontology must answer).
2. **Knowledge acquisition**: gather domain concepts (CH050).
3. **Conceptualization**: build the conceptual model — classes, relations, axioms.
4. **Formalization**: encode in a representation language (OWL, SKOS, custom).
5. **Implementation**: tool-supported editing, module organization.
6. **Evaluation**: against competency questions, gold standards, reasoner consistency.
7. **Documentation and evolution**: versioning, change management.

Methodologies include **Methontology** (specification→conceptualization→formalization→implementation→maintenance), **NeOn** (scenario-based, reuse-oriented), and **UPON** (ontology patterns); agile and test-driven approaches have grown alongside ontology learning [ESTABLISHED].

### 5.2 Design patterns and modularization

Ontology design patterns (ODPs) package reusable solutions — e.g., the "part-whole" pattern, "roles," "time indexing" — promoting interoperability [ESTABLISHED]. Large ontologies are modularized via imports, ontology design patterns, and (in OWL 2) imports with deprecation; the W3C **Ontology 101** and **NeOn methodology** documents provide practical guidance. Module alignment — ensuring imported modules' axioms don't conflict — is a known hard problem [CONTESTED].

### 5.3 Ontology vs knowledge graph: the boundary

An ontology specifies the *schema*; a knowledge graph instantiates it with data [ESTABLISHED]. In practice the distinction blurs: many "knowledge graphs" (Wikidata, DBpedia) are ontology-annotated graphs; many ontologies ship with instance data. The engineering question is which axioms belong in the TBox (universal, reusable, slowly changing) vs ABox (contingent, fast-changing) — a separation that mirrors schema vs data in databases but with logical semantics.

### 5.4 Competency questions as specifications

The most effective ontology engineering practice is *competency-question-driven development* [ESTABLISHED]: before modeling, enumerate the questions the ontology must support ("Which drugs interact with warfarin?"; "What sensors measure temperature?"). Each question becomes a test — formalized as a SPARQL query or DL axiom pattern — that the ontology must answer. This practice prevents the common failure of building ontologies that are formally elegant but operationally useless, and provides an objective evaluation criterion. It also forces early decisions about expressivity: a competency question requiring cardinality reasoning demands OWL DL, not just RDFS.

### 5.5 Ontology documentation and community governance

An ontology without documentation is unmaintainable. Best practice includes: annotation properties (`rdfs:label`, `rdfs:comment`, `skos:prefLabel`), provenance metadata (who asserted what, when, from which source — W3C PROV), version IRIs, and deprecation policies. Community governance — who can change axioms, how changes are reviewed, how breaking changes are signaled — is as important as technical design and is routinely neglected in academic ontologies that later fail in deployment [ESTABLISHED].

## 6. Ontology Alignment, Mapping, and Merging

Multiple ontologies describing overlapping domains must be integrated — the ontology alignment problem [ESTABLISHED]:

- **Ontology matching**: find correspondences between entities of two ontologies — equivalence ($=$), subsumption ($\sqsubseteq$), overlap. Techniques range from lexical (labels, WordNet) to structural (graph similarity) to semantic (reasoner-based, embedding-based) [ESTABLISHED].
- **Ontology mapping**: express correspondences as axioms bridging ontologies (e.g., `ex:Car ≡ veh:Automobile`).
- **Ontology merging**: produce a single coherent ontology — harder, requires resolving conflicts, and generally undecidable in full generality.
- **Ontology alignment evaluation**: OAEI (Ontology Alignment Evaluation Initiative) provides benchmarks; matching remains unsolved at scale — F1 scores on real ontologies are modest [ESTABLISHED].

Embedding-based matching (using graph neural network embeddings or sentence embeddings of labels/descriptions) is the modern direction, improving recall but risking semantic drift [EMERGING]. This connects to knowledge graph embeddings (CH048) and entity resolution (CH048, CH050).

### 6.1 Alignment vs integration

It is important to distinguish *alignment* (finding correspondences, keeping ontologies separate) from *integration* (merging into one ontology). Alignment is reversible and preserves provenance; integration is lossy and requires conflict resolution. Most real deployments use alignment — multiple ontologies coexist with mapping axioms — because integration's semantic conflicts (e.g., two ontologies disagreeing on whether a concept is a class or an individual) are often unresolvable automatically [ESTABLISHED]. This "federated ontology" pattern mirrors microservices architecture: independent modules, explicit contracts (alignments) between them.

## 7. Ontology Validation, Quality, and Evolution

### 7.1 Quality dimensions

Ontologies are evaluated on [ESTABLISHED]:

- **Structural**: syntax validity, no unsatisfiable classes, consistent TBox.
- **Semantic**: competency question coverage, intended inferences present.
- **Pragmatic**: usability, documentation, community adoption.
- **Legal/ethical**: licensing, provenance, bias in category definitions.

Tools: reasoners (consistency), OOPS! (pitfall detection), and competency-question-driven testing frameworks.

### 7.2 Evolution and versioning

Ontologies evolve; applications depend on them. Challenges [ESTABLISHED]: backward compatibility (axiom changes can silently alter inferred classifications), deprecation vs deletion, module versioning, and migration of instance data. The W3C recommends versioning via imports and deprecation annotations; in practice ontology governance is immature compared to software governance — an open problem relevant to AI governance (Division 22).

### 7.3 Ontology learning

Automated ontology construction from text, databases, and web data is an active area [EMERGING]: term extraction, taxonomy induction, relation extraction (Chapter 48 covers KG construction), and (newer) LLM-assisted ontology generation. Quality remains below hand-engineered ontologies for precision-critical domains; hybrid human-in-the-loop pipelines (CH050) dominate deployments.

### 7.4 Ontologies as constraints for neural systems

A promising modern direction treats ontologies not as data stores but as *constraints on neural computation* [EMERGING]: (a) **vocabulary grounding** — restricting LLM outputs to ontology-defined classes and relations, reducing hallucinated categories; (b) **type checking** — verifying that generated facts respect domain/range and disjointness axioms; (c) **structured decoding** — constraining generation to valid graph patterns; (d) **explanation scaffolding** — providing human-readable class hierarchies for explaining model outputs (CH050). Early systems show feasibility but face a mismatch: ontologies encode crisp logic while neural systems produce graded, uncertain output — the integration problem of CH049/CH050.

## 8. Ontologies in Practice: Case Patterns

- **Biomedicine**: SNOMED CT (~350k concepts), Gene Ontology, RxNorm — massive OWL EL ontologies powering clinical decision support and semantic search. SNOMED's OWL EL profile was chosen precisely because ELK can classify it efficiently — an example of ontology design driven by reasoning tractability.
- **Web annotation**: schema.org types (Article, Product, Event) annotate structured data across the web; consumed by search engines. Its design deliberately favors simplicity over DL expressivity — a pragmatic ontology for a world that won't tolerate reasoning overhead.
- **Enterprise**: FIBO (financial), PROV (provenance), DCAT (data catalogs) standardize data description. FIBO's modular, pattern-based design illustrates ontology engineering at industrial scale.
- **Government/linked data**: national data portals publish RDF datasets aligned to domain ontologies; the EU's data space initiatives and the NCI Thesaurus show ontology use in public infrastructure.
- **AI grounding**: ontologies increasingly serve as *scaffolds* for LLM grounding and neuro-symbolic reasoning — constraining generation to valid vocabulary, enabling verification of outputs against axioms, and providing provenance for generated claims [EMERGING]. Early systems combine LLM extraction with ontology validation loops (CH050).

### 8.1 Comparative case analysis

The contrast between SNOMED CT and schema.org is instructive [ESTABLISHED]. SNOMED commits to formal, reasoner-checkable semantics for clinical safety — every subsumption is logically entailed, enabling decision-support queries like "which drugs contraindicate this condition." Schema.org optimizes for adoption: loose semantics, optional annotation, no reasoning requirements — because web publishers won't run reasoners. Both are "ontologies" in the broad sense, but they occupy opposite points on the expressivity–adoption trade-off, a recurring theme in ontology deployment.

## 9. Limitations and Open Problems

- **Expressivity vs tractability**: the fundamental trade-off; full first-order semantics would be ideal but undecidable.
- **Ontology alignment at scale**: no method achieves reliable cross-ontology integration; semantic heterogeneity remains the barrier to a "web of data."
- **Commonsense ontologies**: no agreed upper ontology captures everyday knowledge; CYC's decades-long effort produced coverage but questionable maintainability.
- **Ontology learning quality**: automated construction still needs heavy human correction.
- **Open vs closed world tension**: OWA is semantically right for the web but practically confusing; bridging to closed-world applications requires careful engineering (SHACL, consistency checks).
- **Versioning and governance**: ontology change management is underdeveloped relative to its dependency footprint.

## 10. Conclusion / Synthesis

Ontologies occupy the middle layer of knowledge representation: above raw data (CH048 graphs), below reasoning engines (CH049) and domain applications. They provide the intensional semantics — what things *are* — that makes instance data interpretable and inference possible. The description-logic family gives them mathematical precision; W3C standards give them interoperability; ontology engineering gives them a lifecycle. Their central unsolved problems — alignment, learning, commonsense coverage, and governance — are where active research concentrates. For the AIIS corpus, ontologies are the bridge between information organization (Division 15) and machine reasoning (CH049).

## Cross-References

- Chapter 46 (Knowledge Representation Foundations; AIIS-09-046) — primitives (concepts, relations, constraints) that ontologies formalize
- Chapter 48 (Knowledge Graphs: RDF, Property Graphs, and Construction; AIIS-09-048) — graph data models instantiating ontologies
- Chapter 49 (Reasoning Methods; AIIS-09-049) — DL reasoning and inference services
- Chapter 50 (Uncertainty, Knowledge Acquisition, and Explainable Reasoning; AIIS-09-050) — ontology learning and explanation
- Division 15 (Information Organization and Knowledge Structures) — classification systems, controlled vocabularies, SKOS
- Division 16 (Information Retrieval and Search) — ontology-enhanced search and semantic retrieval
- Division 03 (Classical and Symbolic AI) — logic programming, rule engines, theorem proving

## References / Further Reading

- Gruber, T. R. (1993). "A Translation Approach to Portable Ontology Specifications." *Knowledge Acquisition*.
- Baader, F., et al. (eds.) (2003). *The Description Logic Handbook*. Cambridge University Press.
- Horrocks, I., et al. (2006). "The Even Older Description Logic Handbook." *J. Automated Reasoning*.
- W3C OWL 2 Web Ontology Language documents (w3.org/TR/owl2-*).
- W3C SPARQL 1.1 Recommendation (w3.org/TR/sparql11-*).
- Noy, N. F., & McGuinness, D. L. (2001). *Ontology Development 101*. Stanford KSL.
- Euzenat, J., & Shvaiko, P. (2013). *Ontology Matching* (2nd ed.). Springer.
- Gangemi, A., et al. (2009). "Modeling with Ontology Design Patterns." *CEUR Workshop*.
- Staab, S., & Studer, R. (eds.) (2009). *Handbook on Ontologies* (2nd ed.). Springer.
- schema.org vocabulary documentation; W3C SHACL Recommendation.

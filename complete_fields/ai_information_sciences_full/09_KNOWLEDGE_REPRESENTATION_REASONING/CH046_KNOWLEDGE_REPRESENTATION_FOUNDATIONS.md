---
domain_id: AIIS-09-046
title: Knowledge Representation Foundations and Formal Knowledge Models
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div09-11
keywords: [knowledge representation, symbols, referents, categories, relations, events, temporal representation, provenance, frames, semantic networks, scripts]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/09_KNOWLEDGE_REPRESENTATION_REASONING/CH046_KNOWLEDGE_REPRESENTATION_FOUNDATIONS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Knowledge Representation Foundations and Formal Knowledge Models

## Abstract

Knowledge representation (KR) is the discipline concerned with how information about the world is encoded so that machines can store, retrieve, combine, and reason over it. This chapter establishes the foundational layer of KR: the distinction between symbols and referents, the primitives of concepts, categories, properties, relations, attributes, constraints, entities, events, time, space, context, and provenance, and the canonical formal models that have organized the field — logical formalisms, semantic networks, frames, scripts, and modern typed graph and embedding-based representations. We formalize core notions (sign systems, intensional vs extensional meaning, identity and persistence, the frame problem), survey historical representation paradigms and their failure modes, and analyze how representation choices interact with reasoning tractability, scaling, and explainability. Finally, we identify open problems — commonsense coverage, compositional generalization, representation learning vs hand-engineering — that connect KR to machine learning, information science, and the knowledge graph chapters that follow (CH047–CH050).

## Keywords

knowledge representation, symbol systems, concepts, categories, relations, frames, scripts, events, time, provenance, semantics

## 1. Introduction

Every intelligent system must answer a prior question: *in what form is knowledge stored so that it can be used?* A photograph, a database row, a neural embedding, and a logical axiom are all representations, but they support radically different operations — pixel operations, joins, similarity search, and deductive inference respectively [ESTABLISHED]. Knowledge representation is the subfield of AI devoted to studying these choices systematically.

KR sits at the boundary of AI and information science: it prescribes how information is *organized and given semantics* (the information-science side) so that it can support *reasoning and decision-making* (the AI side) [ESTABLISHED]. This chapter covers the foundations of that discipline; subsequent chapters in this division treat ontologies and semantic web standards (CH047), graph data models (CH048), reasoning methods (CH049), and uncertainty, acquisition, and explanation (CH050).

The stakes are practical: medical expert systems failed partly because knowledge was represented in ways that could not express uncertainty or capture tacit expertise [HISTORICAL]; modern large language models implicitly represent knowledge in distributed neural form, which is powerful but poorly understood and difficult to audit [EMERGING]. A mature theory of representation is therefore a prerequisite for both.

KR differs from adjacent disciplines in emphasis [ESTABLISHED]: database theory optimizes storage and retrieval of extensional facts; logic optimizes deductive consequence; cognitive science studies human conceptual structure; information science studies organization and description of recorded information. KR's distinctive problem is the *interface*: choosing a representation that supports the inferences a task requires, at acceptable computational cost, with adequate coverage of the domain. This chapter builds that interface bottom-up; CH047–CH050 develop its major instantiations.

## 2. The Symbol System Hypothesis and Sign Systems

### 2.1 Symbols and referents

The classical view holds that intelligence operates over *symbol systems*: discrete tokens with compositional semantics that denote objects, properties, and relations in the world [ESTABLISHED]. Formally, a representation can be modeled as a tuple

$$\mathcal{R} = \langle \Sigma, \sigma, \mathcal{I}, \mathcal{M} \rangle$$

where $\Sigma$ is a vocabulary of symbols, $\sigma$ is a syntax (well-formed expressions over $\Sigma$), $\mathcal{I}$ is an interpretation mapping expressions to entities in a domain, and $\mathcal{M}$ is a model theory defining truth/entailment. A *symbol* is a sign whose meaning is conventional; a *referent* is the entity in the world (or possible world) the symbol denotes.

The symbol system hypothesis — that all intelligent processing can be reduced to formal symbol manipulation — was championed by Newell and Simon and underlies classical AI [ESTABLISHED]. It was challenged by connectionist and embodied accounts (see Division 01, theories of intelligence) [CONTESTED], but it remains the working assumption of knowledge engineering, ontologies, and logic-based AI.

### 2.2 Intension and extension

A crucial distinction: a concept has an *intension* (its defining properties, "what it is") and an *extension* (the set of individuals that satisfy it, "what it applies to") [ESTABLISHED]. The Fregean sense/reference distinction and the possible-worlds semantics of intensional logic make this precise: two expressions may have the same extension ("the morning star" = "the evening star") but different intensions. Representations must choose which to encode: taxonomies typically emphasize intension (defining criteria), while databases emphasize extension (membership lists). Failures to distinguish them cause classic errors — treating a category's definition as its members, or assuming coextensive categories are identical [ESTABLISHED].

### 2.3 Meaning, grounding, and the symbol grounding problem

A symbol is *grounded* if its interpretation is anchored to sensorimotor experience or observable states rather than only to other symbols [CONTESTED as a solved problem]. Harnad's symbol grounding problem notes that a purely formal system's symbols acquire meaning only relative to a model; whether grounding requires embodiment is debated. Modern neural representations sidestep explicit symbols but raise the inverse problem: distributed vectors encode similarity without transparent denotation [EMERGING].

### 2.4 Semantics: model theory and possible worlds

Formal KR grounds meaning in *models*. For a first-order language $\mathcal{L}$, a model $\mathcal{M} = \langle D, \mathcal{I} \rangle$ consists of a domain $D$ of individuals and an interpretation $\mathcal{I}$ mapping constants to elements and predicate symbols to relations on $D$. Satisfiability, validity, and entailment ($\Gamma \models \varphi$) are defined relative to the class of all models; Kripke-style possible-worlds semantics extends this to modal and intensional operators (necessity, belief, knowledge) [ESTABLISHED]. This semantic apparatus is what distinguishes a *representation* from a mere data structure: it specifies which inferences are licensed.

### 2.5 Notation and conceptual modeling traditions

Before AI formalized KR, information science developed parallel notations: entity–relationship models (Chen, 1976), UML class diagrams, IDEF, and ontological modeling languages. These converge on the same primitives (entities, relationships, constraints, inheritance) but differ in semantics: ER models are typically extensional and closed-world, while description logics are intensional and open-world — a difference with major practical consequences (unique name vs non-unique name assumptions, CH047/CH048) [ESTABLISHED].

## 3. Core Representational Primitives

### 3.1 Concepts and categories

A *concept* is a mental symbol or representation used to group entities by shared properties. Categories can be modeled as:

- **Classical (definitional)**: membership determined by necessary and sufficient conditions. Psychologically inadequate — most natural categories lack crisp definitions [CONTESTED as universal, ESTABLISHED as frequent].
- **Prototype**: membership graded by similarity to a central exemplar [ESTABLISHED].
- **Exemplar**: categories stored as sets of remembered instances [ESTABLISHED].
- **Theory-based / explanation-based**: categories organized by causal and explanatory structure (e.g., "robin" is a bird *because* it has feathers, lays eggs) [ESTABLISHED].

Formal KR typically uses the classical model (necessary/sufficient conditions, taxonomic hierarchies with inheritance), while cognitive science favors graded models — a productive tension addressed in CH047 (ontologies) and CH048 (knowledge graphs).

A useful operationalization: a *category* can be viewed as an intension $I_C$ (a set of defining conditions) paired with an extension $E_C = \{x \in D : \mathcal{M}, x \models I_C\}$. Inheritance-based taxonomies assume $E_{C'} \subseteq E_C$ whenever $C' \sqsubseteq C$, which is only sound when extensions are computed under *closed-world* assumptions; under open-world semantics (CH047) subsumption licenses inheritance of *properties*, not of instance membership — a distinction novice modelers routinely conflate [ESTABLISHED].

### 3.2 Properties, relations, and constraints

Properties are unary predicates $P(x)$; relations are $n$-ary predicates $R(x_1, \dots, x_n)$, with $n \ge 2$ [ESTABLISHED]. Key relation types:

- **Taxonomic/is-a**: subsumption ($\subseteq$), the backbone of ontologies.
- **Part-whole**: meronymy ($\text{partOf}$), with transitive and antisymmetric variants.
- **Causal**: $\text{causes}(a,b)$, often with temporal precedence constraints.
- **Spatial/topological**: RCC-8 relations ($\text{DC}, \text{EC}, \text{PO}, \text{TPP}, \dots$) formalize "disconnected," "externally connected," "partially overlapping," "tangential/ non-tangential proper part" [ESTABLISHED].
- **Temporal**: before/after/during/overlaps — formalized in Section 5.

*Constraints* restrict admissible states: cardinality constraints ($|\text{hasChild}(p)| \le 5$), type constraints (domain/range restrictions), and integrity constraints in databases. Constraint-based representation is the substrate of description logics (CH047) and constraint programming (Division 03).

### 3.3 Entities, identity, and persistence

An *entity* is an individuated object with identity conditions. The hard problems [ESTABLISHED]:

- **Identity over time**: Ship of Theseus, stages vs continuants (4D perdurantism vs 3D endurantism). KR typically uses *time-indexed* representations (fluents) to avoid the problem.
- **Coreference**: determining whether two descriptions denote the same entity — central to entity resolution in knowledge graphs (CH048).
- **Names vs descriptions**: rigid designators (proper names) vs definite descriptions; the "description theory" debate shows description-based identity fails in edge cases.
- **Granularity of individuation**: whether "the left hand" is an entity distinct from "John" depends on task — representation is task-relative, not absolute. This relativism is a feature (flexibility) and a bug (interoperability failures) simultaneously [ESTABLISHED].

### 3.4 Attributes, values, and datatypes

Attributes attach literal values (strings, numbers, dates) to entities. Distinction between *entities* (individuated, may have properties) and *values* (data types, typically not subject to relations) drives database and RDF design choices [ESTABLISHED]. Datatype reasoning — arithmetic, date arithmetic, units — is often delegated to constraint solvers or external services rather than the core KR engine.

### 3.5 Data, information, and knowledge

The information-science hierarchy applies directly: *data* are raw observations; *information* is organized, meaningful data; *knowledge* is information that has been internalized and can guide action and inference [ESTABLISHED]. A KR system transforms information (assertions in a graph) into knowledge only when it supports the right inferences — which is why two graphs with identical triples but different schemas support different reasoning. This distinction motivates treating knowledge graphs not as databases but as *inference-supporting structures* (CH048).

### 3.6 Knowledge, belief, and justification

Epistemic distinctions matter for representation: *knowledge* (justified true belief, on the classical analysis), *belief* (an agent's held proposition, possibly false), and *information* (a signal with semantic content) differ in their representational requirements. Belief requires an agent index ($\text{Believes}(a, \varphi)$); justification requires provenance links (Section 5.3); truth requires a model. Multi-agent and explainable systems (CH050, Division 10) must represent all three layers explicitly, since conflating them produces systems that "know" things they merely retrieved or generated [ESTABLISHED].

## 4. Events, Processes, and Actions

Static facts are insufficient: most knowledge concerns *change*. Event representation requires:

- **Event types vs event tokens**: types ("a birth") vs tokens ("John's birth on March 3").
- **Participants/roles**: agent, patient, instrument, location, time — formalized as thematic roles or as qualified existential restrictions.
- **Temporal structure**: events have duration, subevents, and precede/follow relations.
- **Causation**: represented as a relation between events or between event types, with variants (but-for, counterfactual, probabilistic) — see CH049.

Classical formalisms: **frames** (Minsky, 1974) package an event schema with default slots; **scripts** (Schank & Abelson, 1977) encode stereotyped event sequences (restaurant script) supporting inference about unstated actions — an early solution to the *frame problem* (deciding which facts change when an action occurs) [HISTORICAL]. Modern planning and action formalisms (STRIPS, PDDL; Division 03) inherit this lineage, representing actions as preconditions/effects.

### 4.1 The frame problem and ramification

When an action occurs, which facts change? Naive enumeration requires specifying non-effects for every fact — intractable. Solutions include circumscription (minimize changed fluents), successor-state axioms (STRIPS-style: a fluent changes iff some action's effect asserts it), and event calculus (actions initiate/terminate fluents) [ESTABLISHED]. Ramification — unmentioned consequences propagating through causal chains — remains a source of incompleteness in all these schemes [CONTESTED as fully solved].

### 4.2 Processes and continuous change

Processes (physical laws, biochemical pathways, economic dynamics) differ from discrete events: they involve continuous state evolution governed by differential equations or transition rules. Hybrid-systems representations mix discrete events with continuous dynamics — directly relevant to robotics simulation (CH060) and digital twins [ESTABLISHED]. Qualitative process theory (Forbus) represents processes as influences on quantities to support reasoning without numerical simulation [HISTORICAL].

## 5. Time, Space, and Context

### 5.1 Temporal representation

Options include [ESTABLISHED]:

- **Time points/intervals** on a timeline (linear, branching, or possible-worlds semantics).
- **Interval algebra** (Allen, 1983): 13 relations between intervals — before, meets, overlaps, during, starts, finishes, equals, and converses — forming a tractable qualitative calculus.
- **Fluents**: time-indexed predicates $\text{holds}(f, t)$ avoiding explicit event objects.
- **Temporal logics**: LTL, CTL, and their epistemic extensions specify properties over paths (used in verification, CH049/CH052).

### 5.2 Spatial representation

Qualitative spatial calculi (RCC for regions; cardinal direction calculi) trade metric precision for inference tractability and commonsense adequacy [ESTABLISHED]. Metric representations (coordinates, meshes) support robotics (Division 11) but are poor for qualitative reasoning ("the cup is on the table" entails support, not just coordinates).

### 5.3 Context and provenance

*Context* (McCarthy) indexes the validity of propositions: $p$ holds *in context* $c$. *Provenance* records where information came from — sources, derivations, timestamps — enabling trust assessment and reproducibility. RDF-star/quoted graphs and W3C PROV provide concrete encodings [ESTABLISHED]. Representing context and provenance is increasingly recognized as essential for trustworthy AI, since uncontextualized knowledge is a root cause of hallucination in LLM systems [EMERGING].

## 6. Canonical Formalisms: A Comparative Survey

| Formalism | Core idea | Strengths | Weaknesses |
|---|---|---|---|
| First-order logic | Quantified predicates | Precise semantics, theorem proving | Frame problem, no defaults, undecidable in general |
| Description logic | Decidable FOL fragments (ALC, SHOIN) | Tractable inference, ontologies (CH047) | Limited expressiveness |
| Semantic networks | Nodes + labeled edges | Intuitive, graph-native | Inherited semantics ad hoc, no formal model |
| Frames (Minsky) | Record-like schemas w/ defaults | Modularity, inheritance, scripts | No formal semantics until later work |
| Scripts | Event sequence templates | Commonsense inference | Brittleness, coverage |
| Production rules | IF-THEN rules | Modular reasoning (expert systems) | Ordering/conflict problems |
| Bayesian networks | Probabilistic graphical models | Uncertainty handling (CH050) | Structure learning hard |
| Neural embeddings | Distributed vectors | Learned, scalable similarity | Opaque, poor compositionality |

## 7. Symbolic vs Subsymbolic vs Neuro-Symbolic

Classical KR assumes hand-engineered symbols; machine learning derives representations from data [ESTABLISHED]. Trade-offs:

- **Symbolic**: interpretable, compositional, precise; brittle, labor-intensive, poor at perception-level knowledge.
- **Subsymbolic (embeddings)**: learned from data, smooth similarity; opaque, uninterpretable, compositionality contested.
- **Neuro-symbolic** (Division 03 hybrid approaches): combine learned representations with logical constraints and reasoning; early-stage but active [EMERGING].

The modern synthesis treats knowledge graphs as *symbolic scaffolding* augmented by learned embeddings (CH048), and LLM outputs as needing grounding in symbolic stores to reduce hallucination — a recurring theme across this division.

### 7.1 History of representation paradigms

KR's trajectory is instructive [HISTORICAL]: semantic networks (Quillian, 1966) introduced associative structure; frames (Minsky, 1974) added procedural attachment and defaults; scripts (Schank & Abelson, 1977) targeted narrative understanding; description logics and ontologies (1980s–90s) enabled the semantic web; semantic networks' descendants — RDF graphs — became the web-scale standard (CH048). Each paradigm solved prior brittleness while introducing new semantics gaps; none achieved commonsense-scale coverage, which is why the field never converged on a single representation.

## 8. Evaluation Criteria for Representations

A representation is judged on [ESTABLISHED]:

1. **Adequacy**: can it express the target domain? (Coverage of phenomena.)
2. **Inferential efficiency**: can required conclusions be derived cheaply? (Tractability.)
3. **Naturalness**: does it match human conceptual structure? (Psychological plausibility.)
4. **Learnability**: can representations be acquired automatically? (Knowledge acquisition, CH050.)
5. **Compositionality**: do representations of parts combine systematically?
6. **Robustness**: graceful degradation under missing/inconsistent information.

These criteria pull in different directions — e.g., full FOL is maximally adequate but intractable; frames are natural but semantically underspecified — a fundamental design tension [ESTABLISHED].

### 8.1 Worked contrast: representing "birds fly"

Consider the default rule "birds fly" with exceptions (penguins, ostriches, injured birds). Options [ESTABLISHED]: (a) FOL requires enumerating exceptions or adding abnormality predicates; (b) non-monotonic default logic admits defeasible rules; (c) frames attach defaults that can be overridden locally; (d) probabilistic representations attach a confidence; (e) embeddings encode typicality implicitly but cannot enumerate exceptions reliably. Each yields different behavior on novel cases — illustrating that representation choice *is* semantics choice. This example generalizes: most design decisions in KR reduce to choosing how defaults, exceptions, and typicality are encoded (CH049–CH050).

## 9. Limitations and Open Problems

- **Commonsense coverage**: no representation has captured the breadth of everyday knowledge; projects like Cyc (decades of manual encoding) illustrate the cost [HISTORICAL].
- **The knowledge acquisition bottleneck**: manual encoding is slow and error-prone (CH050).
- **Compositional generalization**: whether vector embeddings support systematic generalization remains contested [CONTESTED].
- **Identity and persistence**: open metaphysical questions with engineering consequences.
- **Representation learning theory**: what neural networks actually encode is an active research area (mechanistic interpretability, Division 05).

### 9.1 The granularity problem

Representations force a choice of granularity: atomic symbols lose internal structure; overly fine decompositions explode the vocabulary. This mirrors the "symbol anchoring" problem in reverse — how much of the world must be primitive? Modern answers trend toward *learned intermediate abstractions*: embeddings occupy a continuum between atomic tokens and explicit symbols, and neuro-symbolic systems seek the compositional benefits of both [EMERGING].

### 9.2 Multiple inheritance and conflicting structure

Real domains are multiply-inheriting and partially ordered; single-tree taxonomies (library classifications, Division 15) are too rigid. Faceted and graph-based representations handle this better, but introduce new problems: transitive reduction is non-unique, cycles must be detected, and path-based inference (e.g., "is-a" chains of arbitrary length) must be bounded for tractability [ESTABLISHED].

## 10. Conclusion / Synthesis

Knowledge representation is the interface between information and intelligence: it decides what can be said, what can be inferred, and what can be explained. The field has converged on a pragmatic pluralism — symbolic graphs for precise, auditable structure; embeddings for learned similarity; probabilistic extensions for uncertainty — with neuro-symbolic integration as the frontier. The foundational primitives surveyed here (symbols, concepts, relations, events, time, context, provenance) recur throughout CH047–CH050 and in Division 15 (information organization).

For practitioners, the chapter's central lesson is methodological: representation decisions should be driven by the *inference requirements* of the application, not by fidelity to any single paradigm. A medical diagnosis system needs probabilistic and temporal structure; a legal compliance engine needs precise, auditable, monotonic-plus-exception rules; a recommendation engine may need only similarity structure. Choosing the representation is choosing which questions can be asked — and which cannot.

## Cross-References

- Chapter 47 (Ontologies and Semantic Web Languages; AIIS-09-047) — formal theories of concepts and categories developed here
- Chapter 48 (Knowledge Graphs: RDF, Property Graphs, and Construction; AIIS-09-048) — graph-structured instantiations of these primitives
- Chapter 49 (Reasoning Methods: Deductive, Probabilistic, Temporal, and Non-Monotonic; AIIS-09-049) — inference over these representations
- Chapter 50 (Uncertainty, Knowledge Acquisition, and Explainable Reasoning; AIIS-09-050) — handling incomplete knowledge and explanations
- Chapter 52 (Planning, Execution, and Long-Horizon Task Management; AIIS-10-052) — action/event representations in planning
- Division 03 (Classical and Symbolic AI) — logic, rules, planning formalisms
- Division 15 (Information Organization and Knowledge Structures) — classification, metadata, KOS theory

## References / Further Reading

- Brachman, R. J., & Levesque, H. J. (2004). *Knowledge Representation and Reasoning*. Morgan Kaufmann.
- Sowa, J. F. (2000). *Knowledge Representation: Logical, Philosophical, and Computational Foundations*. Brooks/Cole.
- Minsky, M. (1974). "A Framework for Representing Knowledge." In *The Psychology of Computer Vision*.
- Schank, R. C., & Abelson, R. P. (1977). *Scripts, Plans, Goals, and Understanding*. Erlbaum.
- Allen, J. F. (1983). "Maintaining Knowledge about Temporal Intervals." *Communications of the ACM*.
- Harnad, S. (1990). "The Symbol Grounding Problem." *Physica D*.
- McCarthy, J. (1993). "Notes on Formalizing Context." *IJCAI*.
- Lenat, D. B., & Guha, R. V. (1990). *Building Large Knowledge-Based Systems*. Addison-Wesley.
- Davis, E., & Marcus, G. (2015). "Commonsense Reasoning and Commonsense Knowledge in Artificial Intelligence." *Communications of the ACM*.

---
id: se-11-04
title: "Software Architecture: Styles, Views, and the Structure of Complex Systems"
domain: "Software Engineering"
subdomain: "Software Architecture"
abstract: "A survey of software architecture as the structural foundation of complex systems: definitions and the architecture-vs-design distinction, architectural views (4+1, arc42), major architectural styles (layered, pipe-and-filter, client-server, microkernel/plugin, space-based, event-driven), distributed architecture patterns (broker, proxy, publish-subscribe, peer-to-peer), quality attribute analysis using scenarios and tactics, architecture evaluation methods (ATAM, SAAM), and the relationship between architecture decisions and long-term system evolvability."
keywords: [software architecture, architectural styles, 4+1 views, layered architecture, pipe-and-filter, client-server, microkernel, event-driven, ATAM, quality attributes, architecture evaluation]
agent: "agent_se_testing"
created: "2026-11-24"
version: "0.1"
sources:
  - "Bass, Clements & Kazman, 'Software Architecture in Practice', 4th ed., Addison-Wesley, 2021"
  - "Shaw & Garlan, 'Software Architecture: Perspectives on an Emerging Discipline', Prentice Hall, 1996"
  - "Clements et al., 'Documenting Software Architectures', Addison-Wesley, 2002"
  - "Garlan & Shaw, 'An Introduction to Software Architecture', IEEE S/W 1994"
  - "ISO/IEC/IEEE 42010, 'Systems and software engineering — Architecture description'"
evidence_class: "widely_accepted_practice"
related: ["se-11-05", "se-11-06", "se-11-07", "se-11-08"]
status: "IN PROGRESS"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/11_SOFTWARE_ENGINEERING/04_software_architecture.md
document_type: document
last_reviewed: 2026-11-24
---

# Software Architecture

## 1. What Architecture Is

Software architecture is the set of significant design decisions about a system's structure: the components it is decomposed into, their responsibilities, the relationships and interactions permitted between them, and the constraints governing their evolution. Bass, Clements, and Kazman define it functionally as "the structure of a system, comprising software elements, externally visible properties of those elements, and the relationships among them." Three qualifications matter: architecture concerns *significant* elements and decisions (not every class or variable); it is concerned with *externally visible* properties — what components promise to each other, not how they work internally; and it is fundamentally about *constraints* — the decisions that are expensive to reverse once implementation proceeds.

The distinction between architecture and design is one of granularity and reversibility, not kind. Architecture fixes the skeleton; detailed design fleshes out the organs. A decision is architectural if changing it after implementation would require reworking multiple components — choosing a relational database, splitting a monolith into services, adopting a message bus. Choosing a sorting algorithm is design. This boundary is fuzzy in practice but useful: it identifies which decisions deserve the most analysis because they carry the highest cost of change.

## 2. Architectural Views and Documentation

Because no single representation captures architecture adequately, the field adopted **multiple views**, each answering a different stakeholder question. The canonical framework is **4+1** (Kruchten):

- **Logical view**: functional components and their relationships — for analysts and end users.
- **Development view**: code organization, modules, packages, build structure — for developers.
- **Process view**: concurrency, threads, processes, synchronization — for integrators and performance engineers.
- **Physical view**: deployment — nodes, networks, hardware mapping — for operators.
- **Scenarios (+1)**: the use cases or quality-attribute scenarios that drive and validate the other views.

ISO/IEC/IEEE 42010 standardizes architecture description generically: an architecture description comprises *stakeholder concerns*, *viewpoints* (the conventions for a view), and *views* (actual models conforming to viewpoints). The arc42 template (12 sections covering introduction, constraints, context, solution strategy, building block view, runtime view, deployment view, crosscutting concepts, quality requirements, risks, glossary) has become the de facto documentation standard in European industry.

The critical principle: **views must be consistent**. An architecture documented only as boxes-and-arrows on a slide deck is not an architecture description — it is a picture. Consistency between views is what makes architecture actionable for the teams that must implement it.

## 3. Architectural Styles

An architectural style (or pattern at the system level) is a named, recurring structural organization with known properties. Major styles:

### 3.1 Layered Architecture

The system is organized into horizontal layers — typically presentation, application/business logic, and data access — where each layer may call only the layer below. Benefits: separation of concerns, substitutability of layers, familiarity. Pathologies: "layer leakage" (upper layers bypassing lower ones), anemic business logic (all logic pushed to controllers), and the sinkhole anti-pattern where layers merely pass calls through. Strict layering optimizes for change isolation but taxes every operation with boundary-crossing overhead.

### 3.2 Pipe-and-Filter

Data flows through a chain of independent processing stages (filters) connected by pipes (streams or queues). Each filter reads input, transforms it, writes output; filters are stateless with respect to each other and can be composed, parallelized, and tested independently. Exemplars: Unix command-line tools (`cat file | grep x | sort`), compiler front/middle/back ends, ETL pipelines, streaming media processing. Strengths: composability, parallelism, testability. Weaknesses: poor fit for interactive request-response systems, latency accumulation, and difficulty sharing state across stages.

### 3.3 Client-Server and N-Tier

Clients request services; servers provide them. The two-tier variant puts clients directly on user machines; three-tier inserts an application server between client and database. This is the dominant enterprise pattern — its variants include thick/thin clients, peer variants (client-server where roles are dynamic), and mobile-backend-as-a-service. The style's central trade-off is the network boundary: every interaction pays serialization, latency, and failure-mode costs, but gains independent scalability and deployment of tiers.

### 3.4 Microkernel / Plugin Architecture

A minimal core provides the essential mechanisms; features are added as plugins that communicate through the core's extension points. Exemplars: Eclipse IDE, VS Code, the Linux kernel's module system, browser extension architectures, Jenkins plugins. Benefits: extensibility without core modification, third-party ecosystems, product-line reuse. Risks: plugin API design is hard to get right (too narrow limits usefulness, too broad couples plugins to internals), versioning across plugin boundaries, and the "core creep" where the minimal core grows anyway.

### 3.5 Space-Based (Data-Grid) Architecture

For extreme scalability: processing units hold in-memory copies of data (or relevant partitions); a messaging grid routes requests to any unit; a data grid synchronizes state asynchronously. Exemplars: high-frequency trading platforms, massively multiplayer online games, some ad-serving systems. Solves database write-scaling bottlenecks at the cost of enormous complexity in consistency management — generally reserved for extreme scale requirements.

### 3.6 Event-Driven Architecture

Components communicate through events — published notifications rather than direct calls. Producers publish; a broker routes; consumers react. Variants include event notification (fire-and-forget), event-carried state transfer, and event sourcing (events as the authoritative record). Covered in depth in a companion treatise; architecturally it decouples producers from consumers in time and space, enabling integration of heterogeneous systems — at the cost of eventual consistency, debugging difficulty, and the operational complexity of the event infrastructure.

## 4. Distributed Architecture Patterns

Beyond styles, distributed systems rely on named patterns solving recurring problems:

- **Broker**: intermediate component mediating communication (message brokers, object request brokers, API gateways).
- **Proxy / Gateway**: intermediary that controls access — protection proxies (authentication), remote proxies (hide network), smart proxies (caching, routing).
- **Publish-Subscribe**: producers emit to topics; broker delivers to all subscribers — decoupling in space and time.
- **Peer-to-Peer**: no central server; nodes are equals (BitTorrent, some databases).
- **Shared-data / database-centric**: components communicate through a shared database rather than direct calls — simple but creates tight coupling through schema.
- **Master-slave / leader-follower**: one coordinator delegates work (Hadoop's JobTracker/ResourceManager, database replication primaries).
- **Map-Reduce and scatter-gather**: parallelize computation by decomposing, processing independently, and merging results.

## 5. Quality Attributes and Architectural Tactics

Architecture exists to satisfy **quality attributes** — the -ilities: performance, availability, security, modifiability, testability, usability, deployability, scalability. Bass et al.'s **tactics** are design decisions that affect a single quality attribute: e.g., for performance — resource demand reduction (lazy initialization, pooling), resource arbitration (scheduling, prioritization), and efficiency improvements (caching, compression). For modifiability — split module, deferral of binding, encapsulation, localize changes, maintain existing abstraction.

The methodological core of architecture is **scenario-based evaluation**: express quality requirements as concrete scenarios ("under normal load, 99.9% of requests complete within 200ms"; "a change to payment provider requires modification of at most 3 modules"), then evaluate architectural alternatives against them. This converts vague "make it scalable" into checkable, comparable properties.

## 6. Architecture Evaluation Methods

- **ATAM (Architecture Tradeoff Analysis Method)**: the most widely used rigorous method. Gathers stakeholders, elicits quality-attribute scenarios, identifies architectural approaches and risks/sensitivities/tradeoff points, analyzes whether scenarios are satisfied. Its key output is not a score but a map of **tradeoff points** — decisions where improving one quality degrades another.
- **SAAM**: predecessor focused on modifiability analysis — how well can the architecture absorb likely changes?
- **CBAM**: cost-benefit variant incorporating economic analysis.
- **ARCHEMEDES, FAIRY, ALMA**: domain-specific variants for dependability and real-time systems.

Evaluation methods matter because architecture is where **irreversibility concentrates**: code can be refactored, architecture rarely can. The cost of finding an architectural mistake in design is orders of magnitude lower than finding it in production.

## 7. Architecture and Evolvability

The deepest architectural question is not "what structure works now" but "what structure permits change later." Architectural mechanisms for evolvability include:

- **Information hiding / encapsulation**: Parnas's 1972 principle — modules should hide design decisions likely to change, exposing only stable interfaces.
- **Dependency direction control**: the Dependency Rule (Clean Architecture) — dependencies point inward toward stable policy, never outward toward volatile infrastructure. This inverts the natural tendency for business logic to depend on frameworks and databases.
- **Anti-corruption layers**: insulating internal models from external systems' models.
- **Conformance tests**: automated tests that verify implemented architecture conforms to intended structure (dependency rules, layer boundaries) — ArchUnit, dependency-cruiser, NetArchTest.
- **Fitness functions**: evolutionary architecture's concept — automated checks that guard architectural properties as the system evolves.

## 8. Common Architectural Pathologies

- **Big ball of mud**: no discernible architecture; structure emerged accidentally. The default outcome of ungoverned growth — architecture is what you get if you don't choose it.
- **Architecture astronautics**: over-engineered abstractions solving problems the system doesn't have.
- **Resume-driven development**: architectural choices made for engineer prestige rather than system fitness.
- **Accidental architecture**: decisions made implicitly by frameworks, libraries, and organizational habits rather than explicitly by architects.
- **Architecture erosion**: drift between intended and actual architecture as expedient changes accumulate — measured by "architectural technical debt."
- **Distributed monolith**: microservices deployed separately but coupled through shared databases and synchronous call chains — paying distributed-systems costs without distributed-systems benefits.

## 10. Architecture Decision Records: The Missing Artifact

Most architectural knowledge in organizations lives in two places: slide decks that nobody updates and the heads of the two or three senior engineers who remember why decisions were made. When those engineers leave, the "why" is lost — and teams re-litigate settled questions or, worse, unknowingly violate settled constraints. The **Architecture Decision Record (ADR)** is the lightweight remedy: a short document per significant decision capturing context, decision, consequences, and status.

A minimal ADR:

```markdown
# ADR-014: Adopt PostgreSQL as primary datastore

Status: Accepted (2024-03-11)

## Context
Need ACID transactions for payment ledger; team has deep
Postgres experience; managed offering available on our
existing cloud.

## Decision
Use PostgreSQL 16 for all relational data. MongoDB
rejected: no multi-document transactions at required
consistency level. Oracle rejected: licensing cost.

## Consequences
+ Team velocity on data modeling
+ Strong ecosystem (pgvector for embeddings)
- Vendor lock to SQL dialect; NoSQL analytics workloads
  require separate store (accepted: ClickHouse for
  analytics)
```

ADRs are cheap (30 minutes each), append-only (superseded, never deleted), and searchable. They convert architecture from a one-time ceremony into an auditable, evolving decision log. Tools range from plain Markdown in the repo to dedicated systems, but the discipline matters more than the tooling.

## 11. Architecture Fitness Functions in Practice

"Fitness functions" (Ford, Parsons, Kua, *Building Evolutionary Architectures*) are automated checks that verify an architecture's intended properties continue to hold as the system evolves. Examples:

- **Dependency rules**: ArchUnit (Java), dependency-cruiser (JS), import-linter (Python) enforce "domain layer must not import infrastructure."
- **Cycle detection**: no circular package dependencies — enforced in CI.
- **API surface stability**: breaking-change detection on public APIs (e.g., buf breaking for protobuf, OpenAPI diff tools).
- **Performance budgets**: CI benchmarks that fail if a route's p99 latency regresses beyond threshold.
- **Security invariants**: checks that no module outside `crypto/` imports raw crypto primitives.

The pattern: every architectural *decision* that would be expensive to reverse should have a corresponding *fitness function* — an executable guard that makes violation loud and immediate rather than silent and discovered years later. The goal is not comprehensive verification but **drift prevention**: architecture erodes one expedient commit at a time, and fitness functions convert erosion from invisible to impossible.

## 12. Worked Example: Evaluating Two Architectures with ATAM-Lite

A team must choose between (A) a modular monolith and (B) microservices for a new order-management system. A lightweight ATAM exercise:

**Quality scenarios elicited from stakeholders:**
- QS-1 (performance): 500 concurrent checkout users, p99 < 300ms.
- QS-2 (modifiability): payment-provider change touches ≤ 5 modules, ≤ 2 weeks.
- QS-3 (availability): single service failure degrades but does not halt checkout.
- QS-4 (deployability): independent deploy of pricing service daily.

**Analysis:**
- Option A (modular monolith): QS-1 trivially satisfied (in-process calls). QS-2 satisfied if module boundaries are real (dependency rules enforced). QS-3 fails — a crash anywhere halts all. QS-4 fails — monolith deploys atomically.
- Option B (microservices): QS-3, QS-4 satisfied by isolation. QS-1 at risk: 8–12 network hops per checkout could breach p99 unless carefully engineered (caching, async). QS-2 depends on contract discipline; risk of distributed monolith if boundaries leak.

**Tradeoff point identified:** availability/isolation vs. latency/operational simplicity. Decision: modular monolith now with enforced boundaries and extraction-ready seams; revisit microservices when a concrete scaling or team-autonomy driver appears. This is the honest architecture answer — the "best" architecture is the one whose tradeoffs match present constraints, with seams that preserve future options.

## 13. Exercises

1. **View consistency.** Take a real system's architecture. Draw its logical view and physical view. Identify three inconsistencies between them (e.g., a component shown as single in logical view but deployed as three instances in physical view). Determine which view is wrong or which abstraction is hiding a real deployment fact.

2. **ADR writing.** Write ADRs for three real decisions in a project you know: one technology choice, one structural decomposition, one process/organizational choice. For each, list the alternatives considered and the consequences that would surprise a newcomer.

3. **Fitness function design.** For a layered architecture, design four fitness functions that would catch the most likely erosions (layer skipping, circular deps, business logic in controllers, direct DB access from UI). Specify the tool and the CI integration for each.

4. **Style selection.** A startup builds a real-time collaborative document editor (think Google Docs). Recommend an architectural style combination and justify against the quality scenarios: concurrent-edit correctness, sub-100ms keystroke latency, horizontal scale to 1M users.

## 15. Architecture in the AI-Assisted Era

AI coding assistants change architecture's context but not its principles:

- **Generation speed**: AI can produce code faster than humans — but architectural decisions (boundaries, dependencies, quality attributes) still require human judgment. AI-generated code without architectural guidance produces fast spaghetti.
- **Architecture documentation**: AI can generate architecture diagrams and documentation from code — but the *decisions* and *rationale* still require human authorship (ADRs).
- **Conformance enforcement**: AI makes fitness functions more important — automated checks prevent AI-generated code from eroding architecture.
- **Review focus shifts**: with AI generating implementation, human review focuses on architecture, design intent, and quality attributes — not line-by-line correctness.

The architecture discipline survives: decisions about structure, dependencies, and quality attributes remain human responsibilities; AI accelerates the implementation of those decisions.

## 16. Architecture Metrics: Measuring Structural Health

Quantitative architecture metrics:

- **Dependency violations**: count of imports that violate declared rules — ArchUnit/dependency-cruiser violations.
- **Cohesion metrics**: LCOM (lack of cohesion of methods) — high LCOM indicates poorly cohesive classes.
- **Coupling metrics**: CBO (coupling between objects), afferent/efferent coupling — high coupling indicates fragile design.
- **Cycle detection**: circular dependencies between packages — architectural smell.
- **Layer violations**: calls skipping layers or going upward — layering discipline measure.
- **Instability metrics**: ratio of efferent to total coupling — Robert Martin's stability/abstractness metrics.

These metrics don't replace judgment but provide objective signals for architecture reviews and fitness functions.

## 17. Capstone Exercises

1. **Architecture evaluation.** For a real system, conduct an ATAM-lite evaluation: gather quality scenarios, identify architectural approaches, analyze tradeoffs, produce risk/tradeoff map.

2. **Fitness function implementation.** For a real codebase, implement 3 fitness functions: dependency rule check, cycle detection, performance budget. Integrate into CI.

3. **ADR retrospective.** For a real system, write ADRs for 3 major decisions that lack documentation. Interview team members to recover rationale.

4. **Architecture metrics baseline.** Measure your codebase's architectural metrics: dependency violations, cohesion, coupling, cycles. Establish baseline and set improvement targets.

## 19. Architecture and Team Dynamics

Architecture is shaped by and shapes teams:

- **Conway's Law in action**: system architecture mirrors team communication structure — designing teams is designing architecture.
- **Architectural decisions as social contracts**: ADRs aren't just technical documents — they're agreements between teams about boundaries and responsibilities.
- **Architecture reviews as knowledge sharing**: reviews transfer architectural understanding — junior engineers learn by participating.
- **Architecture erosion through expedience**: every shortcut erodes architecture — the "just this once" exception becomes the new normal.

The architectural leader's role: facilitate decisions, document rationale, enforce constraints, and evolve structure as the system grows.

## 20. Architecture in the Age of AI

AI changes architecture's context:

- **Generation speed**: AI produces code faster — architectural decisions matter more, not less, because bad structure scales faster.
- **Architecture documentation**: AI can generate diagrams from code — but decisions and rationale still require human authorship.
- **Conformance enforcement**: AI makes fitness functions critical — automated checks prevent AI-generated code from eroding architecture.
- **Review focus**: with AI generating implementation, human review focuses on architecture, design intent, quality attributes — not line-by-line correctness.

The architecture discipline survives: decisions about structure remain human; AI accelerates implementation.

## 21. Capstone Exercises

1. **Architecture review participation.** For a real architecture review, participate actively: ask clarifying questions, identify risks, propose alternatives. Document feedback and apply learnings.

2. **Fitness function implementation.** For a real codebase, implement 3 fitness functions: dependency rule check, cycle detection, performance budget. Integrate into CI.

3. **Architecture metrics baseline.** Measure your codebase's architectural health: dependency violations, cohesion, coupling, cycles. Establish baseline and set improvement targets.

4. **Architecture evolution plan.** For a real system, plan architecture evolution: current state assessment, target state definition, migration path, risk mitigation.

## 22. Summary

Software architecture is the discipline of making and governing the decisions that are expensive to reverse. Its tools — views, styles, tactics, evaluation methods — exist to make implicit structure explicit and to compare alternatives against quality requirements before implementation commits them. The field's core insight, articulated by Parnas and validated by decades of project data: architecture is the primary determinant of a system's capacity for change, and change is the only certainty in software.

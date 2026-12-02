---
id: se-11-05
title: "Component and Modular Architecture: Layers, Clean Architecture, Hexagonal, and the Dependency Rule"
domain: "Software Engineering"
subdomain: "Modular and Component Architecture"
abstract: "A deep treatment of modular architecture patterns that organize code by responsibility and control dependency direction: classic layered architecture and its variants, modular monoliths, hexagonal (ports and adapters) architecture, clean architecture's concentric dependency rule, and component-based design. Analyzes the dependency rule as the unifying principle, maps these patterns onto each other, discusses testing implications, and addresses the pragmatic question of when structural discipline pays versus when it becomes ceremony."
keywords: [layered architecture, clean architecture, hexagonal architecture, ports and adapters, dependency rule, modular monolith, component design, onion architecture, separation of concerns]
agent: "agent_se_testing"
created: "2026-11-24"
version: "0.1"
sources:
  - "Martin, 'Clean Architecture', Prentice Hall, 2017"
  - "Cockburn, 'Hexagonal Architecture', 2005 (alistair.cockburn.us)"
  - "Parnas, 'On the Criteria To Be Used in Decomposing Systems into Modules', CACM 1972"
  - "Fowler, 'Patterns of Enterprise Application Architecture', Addison-Wesley, 2002"
  - "Newman, 'Building Microservices', O'Reilly, 2021"
evidence_class: "widely_accepted_practice"
related: ["se-11-04", "se-11-06", "se-11-09", "se-11-19"]
status: "IN PROGRESS"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/11_SOFTWARE_ENGINEERING/05_layered_clean_hexagonal_architecture.md
document_type: document
last_reviewed: 2026-11-24
---

# Component and Modular Architecture



## 1. The Problem Modular Architecture Solves

Software systems grow beyond what any single mind can hold. Modular architecture is the discipline of decomposing a system into components with defined responsibilities and explicit interaction rules, so that each component can be understood, built, tested, and changed with bounded effort. The foundational insight is David Parnas's 1972 paper: decompose systems by **design decisions likely to change** (information hiding), not by the steps of processing data (functional decomposition). A system organized around change-points absorbs change; a system organized around data flow shatters when requirements shift.

This treatise examines the dominant modular patterns — layered, hexagonal/ports-and-adapters, clean/onion architecture, and component-based design — and shows they are variations on a single principle: **control the direction of dependencies so that volatile elements depend on stable ones, never the reverse.**

## 2. Classic Layered Architecture

The layered style partitions a system into horizontal strata — most commonly presentation, application/business logic, and data access — with the rule that each layer calls only the layer beneath it. Variants include:

- **Strict layering**: every call traverses every intermediate layer. Maximally isolating, maximally verbose — a UI action passing through three layers to reach data, then back.
- **Relaxed layering**: lower layers may be skipped; services in one layer may call services in any lower layer. More pragmatic; more leakage.
- **N-layer enterprise variants**: UI → business → data access → database, often with additional crosscutting layers (security, logging, transaction management).

Layered architecture's genuine strengths: familiar mental model, technology substitutability (swap the data layer without touching UI), and natural test seams. Its documented pathologies: **layer leakage** (a UI concern like pagination details penetrating to the database), **anemic domain model** (business logic smeared across controllers and services rather than concentrated in domain objects), **sinkhole anti-pattern** (layers that merely forward calls, adding cost without value), and **rigid horizontal slicing** that forces related functionality apart — all order-processing logic split across five layers is harder to understand than a cohesive order module.

## 3. Hexagonal Architecture (Ports and Adapters)

Alistair Cockburn's hexagonal architecture, introduced around 2005, inverts the dependency problem directly. The **application core** (domain logic) sits at the center and defines **ports** — interfaces describing what it needs from the outside world (a `UserRepository` port, a `PaymentGateway` port, a `Clock` port). **Adapters** implement those ports: a Postgres adapter implements `UserRepository` with SQL; a Stripe adapter implements `PaymentGateway` with HTTP. Driving adapters (controllers, CLI handlers, message consumers) translate external requests into calls on the core's exposed ports.

The architectural payoff is the dependency rule made physical: dependencies point **inward** — adapters depend on ports, ports are owned by the core, and nothing inside the core knows whether its users are HTTP controllers or batch jobs, or whether its data lives in Postgres or an in-memory fake. Testability follows directly: every port has a natural fake for unit tests, and the entire application can run with zero external infrastructure.

Hexagonal architecture's weakness is abstraction overhead: for CRUD-heavy systems, port/adapter ceremony can exceed its benefit. It earns its keep when business logic is complex and volatile or when multiple delivery mechanisms (API, CLI, events, batch) must share the same core.

## 4. Clean Architecture and the Dependency Rule

Robert C. Martin's Clean Architecture (2017) generalizes hexagonal architecture into concentric circles governed by one rule: **source code dependencies point inward only**. The circles:

- **Entities**: enterprise-wide business rules — the most stable, most abstract.
- **Use cases**: application-specific business rules — orchestration of entities to fulfill user goals.
- **Interface adapters**: controllers, presenters, gateways — translate between use-case formats and external formats.
- **Frameworks and drivers**: UI, database, web framework, devices — the most volatile, outermost ring.

The dependency rule says inner circles never know about outer ones: entities don't know about databases or web frameworks; use cases don't know about HTTP. Where an outer concern must reach inward (a database repository), the dependency is inverted through an interface owned by the inner circle — the same ports-and-adapters mechanism, now a universal structural law.

Clean Architecture's contribution over hexagonal architecture is primarily **conceptual unification and vocabulary**: it names the concentric structure, elevates the dependency rule to a first principle, and applies it at every level — between architectural layers and between individual classes/modules. Its critics note that the concentric model is hard to map onto real systems (where do shared utilities live? what about crosscutting concerns?) and that dogmatic application produces abstraction inflation — every function wrapped in four layers of indirection.

## 5. Component-Based and Product-Line Architecture

Component-based design decomposes systems into replaceable, versioned components with published interfaces — the software analogue of hardware components. Two scales matter:

- **Component libraries and frameworks**: reusable units (UI widget libraries, ORMs, DI containers) consumed as dependencies.
- **Product-line / platform architecture**: a shared platform (core framework, common services) supporting multiple products (variants built on the shared core — e.g., an automotive ECU platform supporting different car models, or a SaaS platform supporting tenant-specific customizations). Product lines exploit **commonality and variability** analysis: identify what is shared (the platform) and what varies (features, configurations), and design the platform's variation points deliberately.

The economics of reuse — treated in a companion treatise — govern when componentization pays: reuse requires stable interfaces, which requires anticipating variation, which is expensive. Premature componentization produces brittle abstractions; the sweet spot is extracting components where variation is demonstrably recurring.

## 6. The Dependency Rule as Unifying Principle

Stripped of branding, layered, hexagonal, clean, and onion architectures all implement variants of one principle: **stable abstractions must not depend on volatile details**. Expressed formally: for components A and B, if B is more volatile than A (frameworks more volatile than business rules, databases more volatile than domain logic, UIs more volatile than services), then A must not depend on B. The mechanisms differ — layers enforce ordering, ports/adapters invert dependencies through interfaces, concentric rings prohibit outward references — but the physics is identical.

This principle explains why these patterns cluster around domain-centric design: the business domain is the most stable element of a system (business rules change slowly relative to frameworks, databases, and UIs), so architecture should arrange itself around the domain and push volatility outward. It also explains their convergence with microservices: a service boundary is a dependency rule made physical — services depend on stable contracts, never on each other's internals.

## 7. Structural Testing and Conformance

Architectural patterns are only real if they constrain implementation. **Architecture conformance testing** enforces structural rules automatically:

- **Dependency analysis tools**: ArchUnit (Java), NetArchTest (.NET), dependency-cruiser (JavaScript), Import Linter (Python) verify that code dependencies respect declared rules — "domain must not depend on infrastructure," "no cycles between packages."
- **Module boundary enforcement**: package-private visibility, module systems (Java JPMS, .NET assemblies, Rust crates), and build-time checks prevent forbidden dependencies from compiling.
- **Fitness functions**: automated checks run in CI that verify architectural properties (performance budgets, dependency rules, banned API usage) — evolutionary architecture's mechanism for keeping structure intact during change.

Without conformance enforcement, architectural diagrams decay into fiction within months — the "architecture on paper vs. architecture in code" gap is one of the most reliably documented phenomena in software engineering.

## 8. When Structural Discipline Pays — and When It Doesn't

The evidence-based position: modular architecture pays when (a) the system has genuine complexity requiring decomposition, (b) requirements or technology will change, (c) multiple developers must work concurrently without conflict, or (d) the system must outlive its original team. It does not pay for throwaway prototypes, scripts, or genuinely simple CRUD systems where a flat structure is more honest than imposed layering. The failure mode to avoid is **architecture as aesthetic** — imposing hexagonal ceremony on a twenty-line script produces not cleanliness but noise. The pragmatic heuristic: start with the simplest structure that makes dependencies explicit; introduce ports/adapters or concentric layers at the points where volatility and complexity actually appear, not everywhere preemptively.

## 9. Mapping to Other Architectural Styles

- **Microservices** can be seen as hexagonal architecture at the service level: each service has a core with ports/adapters internally, and inter-service contracts play the port role externally. The dependency rule scales from classes to services.
- **Event-driven architectures** use the dependency rule temporally: producers depend on event contracts (stable) rather than consumers (volatile).
- **Layered architectures** are the simplest enforcement of one-directional dependency — a degenerate case where "inward" means "downward."

## 10. Code-Level Anatomy: The Same Feature, Three Structures

Consider a single feature — "apply a discount to an order" — expressed in three modular styles, to make the structural differences concrete.

**Anemic layered style:**

```java
// OrderController (presentation)
@PostMapping("/orders/{id}/discount")
public Order applyDiscount(@PathVariable Long id, @RequestBody DiscountDto dto) {
    OrderEntity e = orderRepository.findById(id);          // data access
    if (e.getStatus() != OrderStatus.CONFIRMED)            // business rule
        throw new IllegalStateException("not confirmable");
    BigDecimal disc = dto.percent().multiply(e.getTotal()); // business calc
    e.setDiscount(disc);                                    // mutation
    e.setTotal(e.getTotal().subtract(disc));
    return orderMapper.toDto(orderRepository.save(e));      // persistence
}
```

Every concern — HTTP, business rules, persistence, mapping — lives in one method. The "layers" exist only as packages; nothing enforces them.

**Hexagonal style:**

```java
// core: OrderService (application core, no framework imports)
public Order applyDiscount(OrderId id, Percent pct, Actor actor) {
    Order order = orders.findById(id);            // port
    policy.checkMayDiscount(actor, order);        // domain rule in core
    order.applyDiscount(pct);                     // domain behavior
    return orders.save(order);                    // port
}
// adapter: JPA OrderRepository implements Orders port
// adapter: Spring OrderController calls OrderService (driving adapter)
```

The controller knows only the port interface; business rules live in the core; swapping Postgres for a fake requires only a new adapter.

**Clean architecture style:** adds the concentric vocabulary — `applyDiscount` is a *use case* orchestrating *entities* (`Order`, `DiscountPolicy`), with the repository interface owned by the use-case layer and the JPA implementation in the outermost ring. Functionally identical to hexagonal; the difference is conceptual: Clean Architecture names *why* the dependency direction matters and applies it recursively to every module, not just the top-level system.

The pedagogical point: the three styles differ less in code shape than in **where the dependency rule is enforced** — convention (layered), interface inversion (hexagonal), and universal concentric law (clean). Enforcement strength predicts longevity.

## 11. Dependency Rule Violations: A Taxonomy

The dependency rule is easy to state, hard to keep. Common violation patterns:

- **The framework leak**: an entity annotated with `@Entity`, `@Table`, or framework-specific validation annotations — the domain now depends on the ORM. The fix: persistence annotations belong to the adapter's entity classes, mapped to domain objects at the boundary.
- **The DTO echo**: API request DTOs used directly as domain objects — HTTP shape becomes business shape; a field rename for the API breaks the domain. The fix: translate at the adapter boundary.
- **The static utility grab-bag**: `import static utils.DateHelper.*` inside domain logic — a hidden dependency on infrastructure that bypasses the port structure. Static access is the most common invisible dependency violation.
- **The shared kernel**: a `common/` package imported by all layers — becomes a dumping ground where every layer's concerns mix, and changes ripple everywhere. Shared kernels should be restricted to genuinely universal, stable abstractions.
- **The upward event**: domain code publishing directly to a message broker instead of returning events for the adapter to publish — domain now depends on infrastructure. The fix: domain returns domain events; the outer layer handles transport.

Each violation is individually small; collectively they produce the "architecture in the PowerPoint vs. architecture in the code" gap that conformance testing exists to close.

## 12. Exercises

1. **Refactoring drill.** Take a real controller or service handler containing mixed concerns (HTTP parsing, business rules, persistence). Refactor it into hexagonal form: extract a core service, define ports, move framework code to adapters. Time yourself — the exercise demonstrates that the *first* extraction is cheap and the *habit* is the hard part.

2. **Dependency audit.** In a real codebase, pick one package claimed to be "domain." List every import it makes. Classify each as: domain-internal (fine), another domain package (check direction), or infrastructure/framework (violation). Produce the violation list and propose fixes.

3. **Boundary design.** For a library-booking system, design the port interfaces (`BookRepository`, `NotificationSender`, `Clock`, `IdGenerator`) that the core would need. For each, specify the minimal method set — the discipline of "smallest sufficient interface" is the core skill of hexagonal design.

4. **Cost-benefit judgment.** Evaluate whether hexagonal architecture pays for: (a) a 500-line internal script, (b) a CRUD admin panel, (c) a payment-processing engine with complex rules, (d) a system needing API + batch + event-driven entry points. Defend each answer.

## 14. The Modular Monolith: Detailed Mechanics

A modular monolith enforces service-like boundaries within a single deployable:

**Module structure**: Each module is a package/namespace with defined public API (interface) and private implementation. Modules interact only through public APIs — enforced by package visibility, build tooling, or conformance tests.

**Data ownership**: Each module owns its tables/schema. Cross-module data access goes through the owning module's API — never direct database access. Shared database is acceptable if access is mediated by module APIs.

**Dependency enforcement**: Build tools enforce dependency rules — module A cannot depend on module B's internals, only its public API. ArchUnit, dependency-cruiser, import-linter verify at build time.

**Deployment**: Single artifact — one JAR, one container. All modules deploy together, scale together, fail together. Simpler operations than microservices.

**Extraction path**: When a module needs independent scaling or team autonomy, extract it to a service — the module's public API becomes the service contract; internal implementation becomes service internals. The extraction is mechanical because boundaries already exist.

## 15. When to Choose Which Structure

Decision framework for modular architecture:

- **Simple CRUD, small team, stable requirements**: flat structure or basic layering — don't over-engineer.
- **Complex business logic, multiple developers**: hexagonal or clean architecture — dependency rule pays for itself.
- **Multiple delivery mechanisms (API + batch + events)**: hexagonal architecture — ports/adapters support multiple entry points.
- **Long-lived system, evolving requirements**: clean architecture — dependency rule preserves evolvability.
- **Large organization, many teams**: modular monolith or microservices — module boundaries enable team autonomy.
- **Startup, uncertain product-market fit**: simplest structure that works — refactor to more structure when complexity demands it.

The meta-principle: structure should match complexity — simple systems need simple structure; complex systems need explicit structure. Imposing complexity on simple systems is as harmful as neglecting structure in complex ones.

## 16. Capstone Exercises

1. **Architecture selection.** For a system you're designing, choose an architecture style (layered, hexagonal, clean, modular monolith) and justify against: team size, domain complexity, expected lifespan, delivery mechanisms, evolution needs.

2. **Dependency rule enforcement.** For a real codebase, implement dependency rule enforcement: define architecture rules, configure ArchUnit/dependency-cruiser/import-linter, integrate into CI. Verify violations are caught.

3. **Modular monolith design.** Design a modular monolith for a domain you know: module boundaries, public APIs, data ownership, dependency rules, extraction path for future services.

4. **Refactoring to hexagonal.** Take a real anemic layered codebase. Refactor one module to hexagonal architecture: extract ports, move framework code to adapters, enforce dependency rule. Measure before/after testability.

## 18. The Dependency Rule in Practice: A Checklist

Verify dependency rule compliance:

- [ ] Domain/core code has no imports from frameworks (Spring, Django, Express)
- [ ] Domain/core code has no imports from infrastructure (database drivers, HTTP clients, message brokers)
- [ ] All external dependencies are behind interfaces (ports) owned by the core
- [ ] Adapters implement ports; they depend on core interfaces, not vice versa
- [ ] No static utility imports in domain code (hidden dependencies)
- [ ] No shared "common" packages that mix concerns
- [ ] Dependency rules enforced by automated checks (ArchUnit, dependency-cruiser)

Violations are individually small but collectively destroy architecture — enforcement is essential.

## 19. Architecture Evolution: From Simple to Structured

Architecture should evolve with complexity:

**Stage 1 — Prototype**: flat structure, no architecture — speed matters, structure doesn't.

**Stage 2 — Growing**: introduce basic separation (controllers/services/repositories) — enough structure to manage complexity.

**Stage 3 — Maturing**: extract domain logic, define boundaries, enforce dependency rules — architecture supports change.

**Stage 4 — Scaling**: modular monolith or microservices — architecture supports team autonomy and independent scaling.

The mistake is skipping stages — imposing Stage 4 architecture on a Stage 1 prototype produces ceremony without benefit. Let architecture emerge from demonstrated need.

## 20. Capstone Exercises

1. **Architecture evolution plan.** For a real project, assess current architecture stage and plan evolution: what structural changes are needed, what complexity justifies them, what order should they happen?

2. **Dependency rule audit.** For a real codebase, audit dependency rule compliance: identify violations, classify by severity, propose fixes. Implement automated checks.

3. **Hexagonal refactoring.** For a real anemic codebase, refactor one module to hexagonal: extract ports, move framework code to adapters, enforce dependency rule. Measure testability improvement.

4. **Architecture decision record.** Write ADRs for three architectural decisions in a real project: why this structure, what alternatives were considered, what consequences follow.

## 21. Summary

Component and modular architecture reduces to a single physical law: dependencies flow toward stability. Layered architecture implements it crudely, hexagonal architecture implements it through ports and adapters, clean architecture implements it universally through concentric rings and the dependency rule. All exist to keep business logic — the most stable and valuable part of a system — insulated from the volatile frameworks, databases, and interfaces that surround it. The patterns differ in ceremony; the principle does not.

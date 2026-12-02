---
id: se-11-08
title: "Design Principles and Design Patterns: SOLID, DRY, KISS, and the Pattern Literature"
domain: "Software Engineering"
subdomain: "Design Principles and Patterns"
abstract: "A survey of the intellectual foundations of software design: general principles (DRY, KISS, YAGNI, separation of concerns, information hiding, single responsibility), the SOLID principles (SRP, OCP, LSP, ISP, DIP) with their formal basis in substitutability and dependency inversion, creational/structural/behavioral design patterns from the Gang of Four canon, architectural patterns, anti-patterns, and critical assessment of when pattern application aids versus harms design. Includes the relationship between principles, patterns, and testability."
keywords: [SOLID, design principles, DRY, KISS, YAGNI, design patterns, Gang of Four, anti-patterns, separation of concerns, information hiding, Liskov substitution]
agent: "agent_se_testing"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Martin, 'Agile Software Development: Principles, Patterns, and Practices', Prentice Hall, 2002"
  - "Gamma, Helm, Johnson & Vlissides, 'Design Patterns', Addison-Wesley, 1994"
  - "Parnas, 'On the Criteria To Be Used in Decomposing Systems into Modules', CACM 1972"
  - "Liskov & Wing, 'A Behavioral Notion of Subtyping', ACM TOPLAS 1994"
  - "Fowler, 'Refactoring', Addison-Wesley, 1999"
evidence_class: "widely_accepted_practice"
related: ["se-11-05", "se-11-09", "se-11-10"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/11_SOFTWARE_ENGINEERING/08_design_principles_and_patterns.md
document_type: document
last_reviewed: 2026-11-25
---

# Design Principles and Design Patterns

## 1. The Purpose of Design Principles

Design principles are compressed engineering wisdom: statements about structural choices that empirically correlate with systems that are easier to understand, change, test, and maintain. They exist because software's defining property is **change** — systems that survive are those structured to absorb it cheaply. Principles are not laws; they are heuristics whose value must be weighed against context. This treatise surveys the major principles, their formal foundations, and the pattern literature that operationalizes them.

## 2. Foundational Principles

- **DRY (Don't Repeat Yourself)**: every piece of knowledge should have a single, unambiguous representation. Originating in The Pragmatic Programmer (Hunt & Thomas, 1999), DRY is deeper than code deduplication — it applies to knowledge representation: business rules expressed once, not scattered across validation, UI, and database layers. Violations produce the classic defect: a rule changed in three places, missed in the fourth.
- **KISS (Keep It Simple, Stupid)**: prefer the simplest design that meets requirements; complexity must be justified. The counterweight to over-engineering — but "simple" means simple *to change*, not merely short.
- **YAGNI (You Aren't Gonna Need It)**: don't build for speculative future requirements. Extreme Programming's principle; the economic rationale is that predicted requirements are usually wrong, and premature abstraction costs more than later refactoring.
- **Separation of Concerns**: divide a system into distinct sections, each addressing a separate concern — Dijkstra's 1974 formulation. The intellectual ancestor of modularity, layering, and the dependency rule.
- **Information Hiding**: Parnas's principle — modules should hide design decisions likely to change. The most empirically validated principle in software engineering; the basis for encapsulation and the dependency rule.
- **Single Responsibility / High Cohesion**: a module should have one reason to change; its elements should belong together. Cohesion and coupling are the twin axes of modularity: maximize cohesion within modules, minimize coupling between them.

## 3. SOLID Principles

SOLID — coined by Michael Feathers as a mnemonic for five principles Martin articulated — is the most influential design-principle canon:

- **S — Single Responsibility Principle**: "A class should have only one reason to change." Responsibilities, not functions: a class handling both persistence and business rules has two change-drivers. Test: if you can describe the class's job without "and," it may satisfy SRP.
- **O — Open/Closed Principle**: "Software entities should be open for extension but closed for modification." New behavior added without editing existing code — the goal of polymorphism, strategy, and plugin architectures. In practice it means designing extension points deliberately, not retrofitting them.
- **L — Liskov Substitution Principle**: objects of a supertype should be substitutable for the supertype without altering correctness. Formally (Liskov & Wing 1994): if S is a subtype of T, then objects of T may be replaced by objects of S without affecting program correctness. Violations appear as subtype methods that throw unexpected exceptions, weaken preconditions' guarantees, or behave differently under the same inputs — the classic example is `Square` extending `Rectangle` where `setWidth` must also change height.
- **I — Interface Segregation Principle**: clients shouldn't be forced to depend on methods they don't use. Fat interfaces force implementers to provide irrelevant stubs and couple unrelated clients; segregate interfaces by role.
- **D — Dependency Inversion Principle**: high-level modules shouldn't depend on low-level modules; both should depend on abstractions. Abstractions shouldn't depend on details; details should depend on abstractions. This is the dependency rule at class level — the mechanism that makes hexagonal architecture possible.

SOLID's critics correctly note that applied mechanically it produces abstraction inflation — interfaces for everything, indirection without payoff. Its value is diagnostic: violations signal likely change-pain, not mandatory restructuring.

## 4. Design Patterns: The Gang of Four Canon

The Design Patterns book (Gamma, Helm, Johnson, Vlissides, 1994) cataloged 23 recurring solutions organized into three categories. Patterns are not invented; they are *discovered* — named descriptions of structures that recur across domains:

- **Creational patterns** solve object-instantiation problems: **Singleton** (single instance — widely abused; prefer DI), **Factory Method** and **Abstract Factory** (defer instantiation to subclasses/factories), **Builder** (construct complex objects stepwise), **Prototype** (clone objects), **Object Pool** (reuse expensive-to-create objects).
- **Structural patterns** solve composition problems: **Adapter** (make incompatible interfaces compatible), **Bridge** (decouple abstraction from implementation), **Composite** (treat single objects and compositions uniformly — trees), **Decorator** (add responsibilities dynamically), **Facade** (simplified interface to a subsystem), **Flyweight** (share fine-grained objects for memory efficiency), **Proxy** (control access to an object — lazy loading, access control, remote).
- **Behavioral patterns** solve communication problems: **Observer** (publish-subscribe between objects), **Strategy** (interchangeable algorithms), **Command** (encapsulate requests as objects — enables undo/redo/queues), **Iterator**, **Template Method** (skeleton algorithm with overridable steps), **State** (behavior varies with internal state), **Chain of Responsibility**, **Mediator**, **Memento**, **Visitor**, **Interpreter**.

Each pattern trades immediate simplicity for future flexibility — they are *paid options* on change. The pattern literature's deep insight: the same small set of structural solutions recurs because software's problem space (instantiation, composition, communication) is small.

## 5. Architectural Patterns

Operating at system level, architectural patterns include the styles treated elsewhere (layered, microkernel, pipe-and-filter, client-server, event-driven) plus recurring solutions: **broker** (intermediary decoupling components), **MVC/MVVM** (separating model, view, controller for UI), **microservices decomposition by bounded context**, **strangler fig** (incrementally replace legacy systems by routing traffic to new implementations), **anti-corruption layer** (insulating internal models from external system semantics), **sidecar** (co-deployed helper handling crosscutting concerns), and **backend-for-frontend** (per-client API aggregation).

## 6. Anti-Patterns and Pattern Misuse

The pattern literature's negative space is equally valuable:

- **God object/class**: one class accumulating all responsibilities — the most common anti-pattern.
- **Spaghetti code**: tangled control flow with no discernible structure.
- **Golden hammer**: applying the same pattern everywhere ("when all you have is a hammer...").
- **Premature abstraction**: generalizing before the second use case appears — speculative generality.
- **Cargo cult patterns**: applying patterns because they're "best practice" rather than because they solve a present problem.
- **Pattern obsession**: contorting code to fit a named pattern when a simpler solution exists — patterns are tools, not goals.
- **Inner-platform effect**: building a generic framework inside the application that replicates what the platform already provides.

Fowler's refactoring canon catalogs the *smells* (long methods, feature envy, shotgun surgery, primitive obsession) that indicate design degradation and the mechanical transformations that fix them — design principles applied retroactively.

## 7. Principles, Patterns, and Testability

The deepest connection: good design is testable design. Dependency inversion enables mocking; single responsibility enables focused unit tests; information hiding enables testing through interfaces. Test-driven development operationalizes this — writing tests first forces the dependency structure that makes code testable, which is why TDD practitioners report that testability drives design quality more than any other practice. The converse holds too: untestable code is almost always badly designed, because the friction of testing exposes the coupling and hidden dependencies that principles warn against.

## 8. Critical Assessment

The design-principles literature has known limitations. Principles are context-free statements; their application requires judgment. SOLID applied dogmatically produces over-engineered systems; DRY applied obsessively produces premature abstraction; YAGNI applied rigidly produces short-sighted code. The mature position, articulated by practitioners like John Ousterhout (A Philosophy of Software Design): complexity is the enemy, and the goal is not maximal adherence to principles but **minimizing the complexity a reader must understand** — sometimes achieved by a straightforward 200-line function rather than five elegant abstractions. Principles are diagnostic instruments, not commandments; patterns are vocabulary for recurring solutions, not recipes to be followed.

## 10. SOLID in Code: Each Principle Violated and Fixed

Abstract principles become real through violations. Four brief case studies:

**SRP violation → fix.** A `UserService` class handling registration, authentication, profile updates, password reset, and email notifications has five change-drivers: auth rules change, profile fields change, notification templates change, password policy changes, registration flow changes. Any change risks breaking unrelated functionality. Fix: split into `RegistrationService`, `AuthenticationService`, `ProfileService`, `NotificationService` — each with one reason to change. The test: can you name the class's job in one phrase without "and"?

**OCP violation → fix.** A `ReportGenerator` with a switch statement: `if type == "PDF" ... else if type == "CSV" ... else if type == "Excel" ...`. Adding a new format requires editing the method — modification, not extension. Fix: define a `ReportFormatter` interface with `format(data): bytes`; each format is a separate class; a registry maps format names to formatters. New formats plug in without touching `ReportGenerator`.

**LSP violation → fix.** `Square extends Rectangle` — `setWidth(5)` on a square must also set height to 5, violating the parent's contract that width and height are independent. Any code written for `Rectangle` breaks when given a `Square`. Fix: don't inherit; use composition or a common interface (`Shape` with `area()`, `perimeter()`) that both implement independently.

**DIP violation → fix.** `OrderService` directly instantiates `new MySQLOrderRepository()` — the high-level service depends on the low-level database implementation. Fix: define `OrderRepository` interface in the service's package; `OrderService` depends on the interface; `MySQLOrderRepository` implements it; dependency injection wires them at runtime. The service is now testable with an in-memory fake and swappable to a different database.

## 11. Pattern Selection: A Decision Guide

Patterns solve recurring problems; the skill is recognizing which problem you actually have:

- **Need to vary behavior at runtime?** → Strategy (interchangeable algorithms) or State (behavior varies with internal state).
- **Need to add responsibilities without subclassing?** → Decorator (wrappers adding behavior) or Proxy (control access).
- **Need to construct complex objects?** → Builder (stepwise) or Factory Method (defer instantiation).
- **Need to decouple sender from receiver?** → Observer (one-to-many notification) or Command (encapsulate request as object — enables queues, undo).
- **Need to traverse a structure without exposing it?** → Visitor (operations on object structures) or Iterator.
- **Need a simplified interface to a complex subsystem?** → Facade.
- **Need to make incompatible interfaces work together?** → Adapter.

The failure mode is pattern-first thinking: "I need a Singleton" before asking "do I actually need a single instance, or am I solving a different problem?" Patterns are solutions to problems that have already been recognized — premature pattern application is speculative generality in disguise.

## 12. Exercises

1. **Principle audit.** Pick a class in a real codebase. For each SOLID principle, state whether it's satisfied or violated, cite the evidence, and propose a specific fix. Prioritize by which violation will cause the most pain at the next requirement change.

2. **Pattern recognition.** Find five code snippets in a real codebase. For each, identify whether it implements a named pattern (or should), and whether the pattern is helping or hurting readability.

3. **Refactoring practice.** Take a 50-line method with mixed concerns. Apply Extract Method, then Introduce Parameter Object, then Replace Conditional with Polymorphism — in that order, with tests passing after each step. Document the before/after complexity.

4. **Anti-pattern hunt.** Search a codebase for one anti-pattern (God class, shotgun surgery, speculative generality, inner-platform effect). Quantify its cost: how many files would a typical change touch? How long would a new developer take to understand it?

## 14. Design Principles Across Paradigms

SOLID and the Gang of Four patterns are object-oriented concepts, but their underlying principles generalize:

- **Functional programming**: immutability (value objects), pure functions (no side effects → testable), composition over inheritance (function composition), type-driven design (types as specifications).
- **Data-oriented design**: organize data for cache efficiency and parallelism — the opposite of object encapsulation when performance matters.
- **Microservices**: bounded contexts (DDD), API contracts (interface segregation at service level), independent deployability (single responsibility at system level).
- **Event-driven**: loose coupling (observer pattern at system level), eventual consistency (trade-off explicit), CQRS (separate read/write models).

The principles — hide what changes, depend on abstractions, keep responsibilities singular, prefer composition — are paradigm-independent. The patterns are paradigm-specific expressions.

## 15. The Design Review: A Practical Process

Design quality is improved through review, not just individual skill:

- **Architecture reviews**: evaluate structural decisions against quality attributes and constraints — ATAM-lite for smaller systems.
- **Code reviews**: evaluate implementation against design intent — SOLID violations, pattern misuse, testability gaps.
- **Design critiques**: present designs to peers for feedback before implementation — catch issues early when they're cheap.

The review culture matters more than the review process: blameless, learning-focused reviews improve design; punitive reviews drive defensiveness and conceal problems.

## 16. Capstone Exercises

1. **Principle-to-pattern mapping.** For each SOLID principle, identify three GoF patterns that implement it. Explain the mechanism: how does the pattern satisfy the principle?

2. **Design smell hunt.** In a real codebase, find five instances of design smells (from Fowler's catalog). For each: identify the smell, the underlying principle violated, and the refactoring that would address it.

3. **Pattern design exercise.** Design a plugin architecture for an application: define the plugin interface, implement two plugins, design the loading mechanism. Evaluate against OCP and ISP.

4. **Complexity comparison.** Take two implementations of the same feature: one straightforward, one over-engineered with patterns. Compare readability, testability, and change cost. Which is better and why?

## 18. Design Principles for Specific Domains

Design principles adapt to domain constraints:

- **Real-time systems**: predictability over elegance — deterministic algorithms, bounded latency, no garbage collection pauses.
- **Safety-critical systems**: simplicity over cleverness — verifiable code, formal methods, defensive programming.
- **High-scale systems**: scalability over elegance — horizontal scaling, stateless services, eventual consistency.
- **Rapid prototyping**: speed over perfection — throwaway code, minimal abstractions, fastest path to learning.
- **Long-lived systems**: maintainability over cleverness — clear code, documentation, gradual evolution.

The principles are universal; their application is contextual.

## 19. The Design Skill Development Path

Design skill develops through deliberate practice:

- **Study**: read design literature (GoF, Fowler, Martin) — build vocabulary.
- **Practice**: apply patterns and principles to real problems — learn by doing.
- **Review**: get designs reviewed — feedback accelerates learning.
- **Reflect**: analyze what worked and what didn't — extract lessons.
- **Teach**: explain designs to others — teaching reveals gaps in understanding.

Design is a skill, not a talent — it improves with practice and feedback.

## 20. Capstone Exercises

1. **Design pattern mastery.** For each GoF pattern, implement a real example: identify a problem it solves, write the code, explain when to use it and when not to.

2. **Design review participation.** For a real design review, participate actively: ask questions, identify issues, propose alternatives. Document feedback and apply learnings.

3. **Refactoring practice.** For a real codebase, perform a series of refactorings: extract method, introduce parameter object, replace conditional with polymorphism. Measure complexity reduction.

4. **Design smell elimination.** For a real codebase, identify and eliminate 5 design smells: long methods, feature envy, primitive obsession, shotgun surgery, speculative generality. Measure improvement.

## 21. Summary

Design principles distill the physics of change: hide what changes, depend on what is stable, keep responsibilities singular, prefer composition to inheritance, don't build what you don't need. SOLID formalizes five of these; the Gang of Four canon names 23 recurring solutions; anti-patterns name the recurring failures. Together they form a shared vocabulary that lets engineers discuss design quality with precision — while the judgment of when to apply them remains irreducibly human.

## 22. Formalizing the SOLID Criteria

The five principles can be stated with enough precision to serve as review checklists:

- **SRP.** A module should have exactly one reason to change. Operational test: name the stakeholders who might request a change; if there are two or more distinct actor groups, the module probably violates SRP.
- **OCP.** A module should be open for extension (new behavior via new code — subclasses, strategies, plugins) and closed for modification (existing code untouched). The test: adding a new variant should require adding a class, not editing a switch statement.
- **LSP.** For every subtype `S` of type `T` and every correct program `P` using `T`, substituting `S` for `T` must not change `P`'s observable behavior. The classic violation: `Rectangle`/`Square` where `Square.setWidth` also mutates height, breaking `Rectangle`'s contract. Behavioral subtyping (Liskov & Wing, 1994) formalizes this via pre/postconditions and invariants.
- **ISP.** No client should be forced to depend on methods it does not use. Fat interfaces force clients into "interface segregation" workarounds — split the interface so each client sees only its slice.
- **DIP.** High-level modules should not depend on low-level modules; both should depend on abstractions. Concretely: depend on interfaces owned by the *consumer*, not on concrete implementations owned by the provider — this inverts the usual dependency direction and keeps policy independent of mechanism.

## 23. Pattern Selection Heuristics

Patterns solve recurring design tensions; misapplied, they add indirection without payoff. A practical heuristic table:

| Design pressure | Candidate patterns | Avoid when |
|---|---|---|
| Many variants of an algorithm/strategy | Strategy, Template Method | Only one variant exists or ever will |
| Object creation is complex/varying | Factory, Abstract Factory, Builder | A constructor suffices |
| Adapt incompatible interfaces | Adapter | Interfaces can be unified at the source |
| Decouple senders from receivers | Observer, pub/sub | Tight coupling is actually desired (same team, same release) |
| Recursive tree-like structures | Composite, Visitor | The "tree" is actually a flat list |
| Control access to shared resources | Proxy, Decorator, Facade | Adds latency/complexity with no policy need |

The meta-rule: a pattern earns its place when it removes a *measured* pain — duplicated dispatch logic, scattered construction code, untestable dependencies. If the "pain" is hypothetical, YAGNI overrides pattern enthusiasm. Patterns are tools for managing change, not decorations for its own sake.

## 24. Exercises

1. **LSP audit.** Find a class hierarchy in a real codebase where substitutability fails (a subtype that throws `UnsupportedOperationException` for a parent method). Propose a redesign that restores behavioral substitutability.

2. **Principle tracing.** For a recent bug fix, identify which SOLID principle was violated by the buggy design and which would have prevented it. Write the argument in one paragraph suitable for a code review.

3. **Pattern retrofit.** Take a module with a long `switch` over types and refactor it to a polymorphic or Strategy-based design. Compare line counts, cyclomatic complexity, and extensibility before and after.

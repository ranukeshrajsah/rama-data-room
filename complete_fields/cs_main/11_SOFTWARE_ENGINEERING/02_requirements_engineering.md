---
id: se-11-02
title: "Requirements Engineering: Elicitation, Analysis, Specification, and Validation"
domain: "Software Engineering"
subdomain: "Requirements Engineering"
abstract: "A comprehensive treatment of requirements engineering as the foundational discipline of software engineering: stakeholder analysis, elicitation techniques (interviews, workshops, observation, prototyping, document analysis), requirements classification (functional, non-functional, constraints, domain rules), specification notations (natural language, use cases, user stories, formal methods), prioritization methods (MoSCoW, WSJF, Kano), requirements management and traceability, and validation/verification techniques. Discusses requirements volatility, the requirements-to-architecture gap, and empirical evidence on requirements defects."
keywords: [requirements engineering, elicitation, functional requirements, non-functional requirements, use cases, user stories, MoSCoW, WSJF, Kano model, requirements traceability, requirements validation]
agent: "agent_se_testing"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources:
  - "Wiegers & Beatty, 'Software Requirements', 3rd ed., Microsoft Press, 2013"
  - "Nuseibeh & Easterbrook, 'Requirements Engineering: A Roadmap', ICSE 2000"
  - "Sommerville, 'Requirements Engineering: A Good Practice Guide', Wiley, 1997"
  - "Cohn, 'User Stories Applied', Addison-Wesley, 2004"
  - "Glinz, 'A Staircase to Excellence: Combining ISO/IEC 25010, Common Criteria, and SQuaRE', IEEE Software 2007"
evidence_class: "widely_accepted_practice"
related: ["se-11-03", "se-11-04", "se-11-16"]
status: "IN PROGRESS"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/11_SOFTWARE_ENGINEERING/02_requirements_engineering.md
document_type: document
last_reviewed: 2026-11-24
---

# Requirements Engineering


## 1. The Centrality of Requirements

Requirements engineering (RE) is the systematic process of discovering, analyzing, documenting, validating, and managing the needs that a software system must satisfy. It is widely regarded as the most consequential and least mechanized phase of software development. The empirical literature consistently attributes a disproportionate share of project failure to requirements problems: the CHAOS studies and subsequent academic replications estimate that poor requirements understanding or management contributes to roughly half of failed or challenged projects. The classic formulation — "the most expensive defect is the one in the requirements" — exists because every downstream artifact (design, code, tests) inherits and amplifies requirements errors.

Yet RE remains stubbornly resistant to automation. Unlike compilation or testing, requirements engineering is an exercise in **social sense-making**: it requires negotiating between stakeholders with conflicting incentives, incomplete knowledge, and tacit expectations. This treatise surveys the discipline's methods, artifacts, and failure modes.

## 2. Requirements Classification

A mature RE practice distinguishes several categories that are often conflated:

- **Functional requirements** specify *what* the system must do: transformations of inputs to outputs, services provided, business rules enforced. "The system shall allow a user to reset their password within 24 hours of requesting it."
- **Non-functional requirements (NFRs)** specify *qualities*: performance, scalability, availability, security, usability, maintainability, portability. NFRs are notoriously harder to specify because they are measurable on continua rather than binary satisfiability. ISO/IEC 25010 provides a widely used quality-model taxonomy: functional suitability, performance efficiency, compatibility, usability, reliability, security, maintainability, and portability.
- **Constraints** are externally imposed limitations: technology mandates, budget ceilings, regulatory obligations, compatibility with legacy systems, staffing skill profiles.
- **Domain rules and invariants** encode business knowledge: tax calculation formulas, eligibility criteria, physical laws the system must respect.
- **Assumptions and dependencies** record what the requirements rely upon being true — hardware availability, third-party APIs, upstream data quality.

A critical insight from RE research: **conflicts are the norm, not the exception**. Non-functional requirements routinely conflict with each other (security vs. usability, performance vs. cost) and with functional requirements. RE's job is to surface and adjudicate these conflicts explicitly, not to hide them.

## 3. Stakeholder Analysis

Before elicitation begins, engineers must map the stakeholder ecosystem. Stakeholders include not only end users and paying customers but also operators, maintainers, auditors, regulators, integration partners, and — increasingly — data subjects affected by the system. A stakeholder map records each party's goals, influence, technical literacy, availability, and what they stand to lose. Common pathologies include over-weighting the loudest stakeholder (usually the sponsor), ignoring silent operational users, and treating end users as a homogeneous population when power users, novices, and administrators have divergent needs.

## 4. Elicitation Techniques

Elicitation is the discovery process; no single technique suffices, and triangulation across methods is standard.

- **Interviews and focus groups**: structured or semi-structured conversations. Strength: depth and rapport. Weakness: stakeholders often cannot articulate tacit knowledge, describe workarounds rather than needs, and are subject to interviewer bias.
- **Observation and contextual inquiry**: watching users perform real tasks in their environment. This is the gold standard for uncovering tacit workflow knowledge — users routinely cannot describe what they actually do. Costly but high-yield.
- **Workshops and JAD sessions**: facilitated group sessions where stakeholders converge on requirements in real time. Effective for surfacing conflicts early; requires skilled facilitation.
- **Document and artifact analysis**: existing forms, reports, regulations, competitor products, and legacy system documentation reveal embedded business rules and edge cases.
- **Prototyping**: throwaway or evolutionary prototypes elicit reactions that interviews cannot. Even a crude mockup surfaces disagreements about UX that would otherwise remain latent.
- **Surveys and analytics**: quantitative input at scale; useful for prioritization but poor for discovering unarticulated needs.
- **Domain immersion and apprenticeship**: engineers working alongside domain experts (e.g., in hospitals, trading floors, factories) build the contextual knowledge that makes requirements interpretation possible. This technique underpins safety-critical and deeply regulated domains.

## 5. Specification Notations

Once elicited, requirements must be expressed in a notation with sufficient precision to support design, estimation, and testing. The spectrum runs from informal to formal:

- **Natural language specifications**: most common, most error-prone. Best practice (per Wiegers & Beatty) is disciplined structured English: consistent terminology, one requirement per statement, explicit shall/must modal verbs, quantified conditions, and avoidance of ambiguous terms ("fast," "user-friendly," "etc.").
- **Use cases and user stories**: use cases describe actor–system interactions as sequences of steps with alternate and exception flows — effective for functional requirements and test derivation. User stories follow the "As a [role], I want [capability], so that [benefit]" form, deliberately deferring detail to acceptance criteria; they scale better than exhaustive specifications in agile contexts.
- **Data flow and entity-relationship diagrams, state machines**: model dynamic behavior and data structure. State machines are particularly valuable for specifying lifecycle behavior (order states, document states, device states) where invalid transitions must be impossible by construction.
- **Formal methods**: Z, B, Alloy, Event-B, TLA+ specify requirements mathematically and support machine-checked verification. Appropriate for small, critical kernels — e.g., cryptographic protocols, consensus algorithms, interlocking logic — but prohibitively expensive for general application development. A pragmatic middle path is **model-based specification** of critical components combined with conventional methods elsewhere.

## 6. Non-Functional Requirements in Depth

NFRs deserve special treatment because they determine architecture more than features do. A performance requirement ("95th-percentile response under 200ms at 500 concurrent users") constrains data models, caching, concurrency, and deployment topology. A security requirement ("all data encrypted at rest with AES-256 and in transit with TLS 1.3, keys rotated quarterly") constrains key management and infrastructure. Techniques for making NFRs testable include:

- **Quantification**: express NFRs as measurable targets with defined measurement conditions (load profile, measurement window, percentile). "Scalable" is untestable; "linear scaling to 10× load with <10% latency degradation" is testable.
- **Quality attribute scenarios**: the SEI's scenario-based method specifies stimulus, environment, response, and response measure for each NFR.
- **Utility trees**: hierarchical prioritization of quality attributes, ranking scenarios by business value and difficulty, to focus architectural effort where it pays.
- **Trade-off documentation**: record accepted NFR violations and their rationale; unexamined trade-offs are where systems silently fail.

## 7. Requirements Analysis and Conflict Resolution

Analysis transforms raw elicitation output into a coherent, consistent requirement set. Techniques include:

- **Classification and partitioning**: grouping requirements into coherent subsystems; requirements that straddle subsystem boundaries signal architectural seams or missing abstractions.
- **Consistency checking**: detecting contradictions ("system must respond in <50ms" vs. "system must perform full cryptographic verification synchronously") through manual review and, increasingly, automated checks on structured requirement sets.
- **Completeness checking**: coverage analysis against quality models (ISO 25010), edge-case checklists, and stakeholder sign-off.
- **Conflict negotiation**: formalized techniques include win-win negotiation frameworks, mediation by a requirements analyst acting as neutral party, and explicit trade-off matrices presented to decision-makers.
- **Risk assessment**: each requirement is evaluated for feasibility, volatility, and consequence of error; high-risk items get prototyping or formal analysis before commitment.

## 8. Prioritization

Agile development requires continuous prioritization because the backlog almost always exceeds capacity. Established methods:

- **MoSCoW**: Must/Should/Could/Won't categorization — simple, effective for fixed-scope releases, coarse-grained.
- **Kano model**: classifies features into basic (expected, dissatisfaction when absent), performance (linear satisfaction), and delighters (unexpected satisfaction). Useful for product strategy but requires user research to classify correctly.
- **WSJF (Weighted Shortest Job First)**: cost-of-delay divided by job duration — the economically principled prioritization used in SAFe. Encourages small, high-value increments.
- **Value-vs-effort matrices**: intuitive but frequently criticized for false precision.
- **Planning poker / affinity estimation**: collaborative estimation that surfaces hidden assumptions; estimates are relative, not absolute.

Priorities are inherently unstable: they must be revisited every iteration as market conditions, technical discoveries, and competitor moves shift the value landscape.

## 9. Requirements Management and Traceability

Requirements management encompasses version control of requirement artifacts, change control (who may alter a requirement, with what approval, and with what impact analysis), and **traceability** — the bidirectional links between requirements, design elements, code, and tests. Traceability enables impact analysis ("what breaks if this requirement changes?") and coverage verification ("is every requirement tested?"). In regulated domains traceability is mandatory; in commercial development it is often abandoned under schedule pressure, with predictable loss of change-impact visibility. Modern requirements tools (DOORS, Jama, Jira+ integrations) automate link maintenance but cannot automate the judgment of whether links are semantically correct.

**Requirements volatility** — the rate of change after baseline — is a measurable property. Empirical studies show typical post-release change rates of 1–4% per month for business systems, with spikes after first deployment as real usage contradicts assumptions. This volatility is the strongest empirical argument for iterative development and late-binding of detail.

## 10. Requirements Validation and Verification

Validation asks "are we building the right system?"; verification asks "are we building it right?" Requirements-level techniques:

- **Reviews and walkthroughs**: structured inspection of requirement documents; inspection is among the most cost-effective defect-detection techniques ever measured (Fagan inspections reported ~60–90% defect removal effectiveness).
- **Prototyping**: validates feasibility and user acceptance before commitment.
- **Scenario walkthroughs**: stakeholders walk through concrete usage scenarios end-to-end, exposing gaps in exception handling and cross-requirement interactions.
- **Acceptance test derivation**: writing acceptance tests directly from requirements validates both requirement clarity and testability — a requirement that cannot be tested is not yet a requirement.
- **Formal analysis**: model checking and theorem proving for critical requirement subsets.

## 11. Common Failure Modes and Anti-Patterns

Empirical and experience reports converge on recurring RE pathologies:

- **The gold-plating trap**: adding unrequested features because they seem valuable, inflating scope and cost.
- **Solution masquerading as requirement**: "The system must use a relational database" is a design constraint smuggled in as a requirement; distinguishing needs from solutions is a core RE skill.
- **Ambiguity by adjective**: "fast," "intuitive," "robust," "secure" without quantification.
- **The wandering stakeholder**: requirements changing without change control, destroying estimates and invalidating completed work.
- **Specification by accumulation**: bolting exceptions onto exceptions until the specification is unreviewable; a signal that the requirements need restructuring, not more prose.
- **Ignoring the operational context**: requirements that assume idealized users, networks, and data while production presents messy reality.

## 12. Requirements Engineering in the Age of AI-Assisted Development

Large language models now generate requirements drafts, user stories, and acceptance criteria from high-level descriptions. This accelerates drafting but does not automate the judgment: stakeholder negotiation, conflict adjudication, prioritization, and accountability for correctness remain human responsibilities. The risk is that fluent AI-generated requirements create an illusion of completeness — plausible-sounding specifications that were never validated against reality. Mature practice treats AI output as an elicitation aid and review target, never as an approved specification.

## 13. A Worked Requirements Specification Excerpt

To make the abstract methods concrete, consider a fragment of a requirements specification for a hypothetical clinic appointment system, written to Wiegers & Beatty disciplined-English standards:

```
FR-114: When a patient requests an appointment slot that is already
booked, the system shall display the three nearest available slots
for the same clinician and date within 500 ms of the request.

FR-115: The system shall prevent double-booking under concurrent
requests: at most one patient shall hold a confirmed booking for a
given clinician-time slot.

NFR-07: Under a load of 200 concurrent users performing appointment
searches, 95% of slot-availability queries shall complete within
500 ms measured at the application server.

NFR-12: All patient personally identifiable information shall be
encrypted at rest using AES-256 and transmitted using TLS 1.3.

CON-03: The system shall integrate with the clinic's existing
scheduling export format (CSV v2, documented in Appendix D).

ASM-02: Assumes the clinic network provides ≥10 Mbps sustained
bandwidth to the application server during clinic hours.
```

Note what disciplined specification buys: FR-114 is testable (a test can measure response time and count returned slots), FR-115 states an invariant under concurrency (testable with parallel requests), NFR-07 quantifies load, percentile, and measurement point, and CON-03/ASM-02 make external dependencies explicit — each assumption is a future defect if wrong. Contrast with the undisciplined alternative: "The system should be fast and prevent booking conflicts" — which admits dozens of interpretations and zero tests.

## 14. Elicitation in Practice: A Mini Case Study

A mid-size logistics company wants a dispatch-optimization tool. A naive RE process interviews the dispatch manager and documents her described workflow. Six months into construction, the tool fails user acceptance — because observation (had it been performed) would have revealed that dispatchers actually work around the official system: they maintain a personal spreadsheet of carrier preferences, text drivers directly to confirm availability, and override the system's recommendations roughly 40% of the time. The "requirements" captured the *stated* process; the *real* process was invisible to interviews.

The corrected process combined contextual inquiry (engineers shadowed dispatchers for three shifts), artifact analysis (the shadow spreadsheets contained the actual optimization heuristics), and a facilitated workshop where dispatchers, drivers, and IT negotiated the conflict between the official system's rules and the shadow practices. The resulting requirements included explicit support for override-with-logging — a requirement nobody would have articulated in an interview because it violated the official policy they were supposed to follow.

The generalizable lessons: (1) stated requirements and enacted requirements diverge systematically — observation beats interview for discovering enacted practice; (2) workarounds are requirements — every workaround encodes a need the formal system failed to meet; (3) shadow artifacts (spreadsheets, notebooks, scripts) are the highest-density source of real requirements in any organization; (4) conflict between policy and practice is a requirement to surface, not a problem to suppress.

## 15. Prioritization Worked Example

Consider a backlog of twelve candidate features for a project-management SaaS. Applying WSJF: cost-of-delay (user value + time criticality + risk reduction + opportunity enablement, each scored 1–20) divided by job size (story points). A "duplicate-project" feature scoring CD=16, size=2 yields WSJF=8 — highest priority despite modest absolute value, because it is nearly free. An "AI meeting summarizer" scoring CD=18, size=13 yields WSJF≈1.4 — deferred despite high value, because its cost-of-delay does not justify blocking three smaller features. MoSCoW would have classified both as "Should" and left the ordering ambiguous; WSJF forces the economic comparison. Kano analysis runs in parallel: survey data reveals that "duplicate-project" is a performance attribute (more is better) while "SSO login" is a basic attribute — its absence causes churn but its presence earns no praise. Basic attributes get scheduled early regardless of WSJF because their cost-of-delay is asymmetric: absence is catastrophic, presence is invisible.

## 16. Exercises

1. **Ambiguity hunt.** Take any real requirements document you have access to (or write a paragraph describing an app). Circle every adjective without a number, every "etc."/"and/or," every unstated assumption. Rewrite each as a testable statement with quantified conditions.

2. **Stakeholder map.** For a hospital patient-portal project, enumerate at least eight distinct stakeholder classes and for each record: primary goal, influence level, availability for elicitation, and one requirement class they alone would surface. Identify which stakeholders are typically ignored and what requirements they would contribute.

3. **Specification critique.** Write three requirements for a library book-renewal feature — one excellent, one ambiguous, one that is secretly a design constraint masquerading as a requirement. Exchange with a partner and try to find the flaws in each other's "excellent" version; the exercise demonstrates how hard self-review of specifications is.

4. **Traceability design.** Design a traceability scheme for a 500-requirement embedded system: what links to maintain, in what tool, at what granularity, and what review cadence keeps links semantically correct rather than ceremonially present.

## 18. Requirements in Regulated Domains

Regulated industries impose requirements-engineering disciplines that commercial software rarely needs:

- **FDA (medical devices)**: design controls require documented requirements, verification, and traceability — every requirement must be verified before release.
- **DO-178C (avionics)**: software levels A–E determine rigor; Level A (catastrophic failure) requires formal methods and 100% structural coverage.
- **IEC 62304**: medical device software lifecycle — risk management, verification, and documentation requirements.
- **GDPR/privacy**: data protection requirements — consent, right to erasure, data portability, breach notification.
- **SOX (financial)**: internal controls over financial reporting — audit trails, segregation of duties, change control.

The common thread: requirements must be explicit, traceable, and verifiable — "we thought about it" is not acceptable evidence. The cost is higher; the justification is regulatory compliance and patient/user safety.

## 19. Requirements Metrics: Measuring RE Quality

Quantitative RE metrics:

- **Requirements volatility**: change rate after baseline — rising volatility signals unstable requirements or inadequate elicitation.
- **Defect escape rate**: % of requirements defects found after requirements phase — measures RE effectiveness.
- **Traceability coverage**: % of requirements with links to design/tests — measures management discipline.
- **Ambiguity index**: count of ambiguous terms ("fast," "user-friendly," "etc.") per requirement — proxy for specification quality.
- **Stakeholder satisfaction**: surveys rating requirements clarity and completeness — subjective but valuable.

Metrics should guide improvement, not blame — high volatility might indicate a volatile domain (acceptable) or poor elicitation (fixable).

## 20. Capstone Exercises

1. **Requirements workshop.** Run a requirements elicitation workshop for a real project: stakeholder interviews, observation, document analysis, prototyping. Produce a requirements specification with traceability.

2. **NFR specification.** For a system you know, specify three non-functional requirements: performance (latency/throughput), security (encryption/access control), availability (uptime/MTTR). Quantify each with measurable targets.

3. **Prioritization exercise.** For a real backlog of 20+ items, apply three prioritization methods (MoSCoW, WSJF, Kano). Compare results — where do they agree, where do they diverge, and why?

4. **Traceability implementation.** For a real project, implement requirements traceability: link requirements to design elements, code, and tests. Verify coverage and update process.

## 22. Requirements in the AI Era

AI is transforming requirements engineering:

- **Generation**: LLMs can draft requirements, user stories, acceptance criteria from high-level descriptions — accelerates drafting but doesn't replace judgment.
- **Analysis**: AI can detect inconsistencies, ambiguities, and conflicts in requirement sets — automated quality checks.
- **Prioritization**: AI can suggest priorities based on historical data — but business context still requires human judgment.
- **Risk**: AI-generated requirements can be fluent but wrong — plausible-sounding specifications never validated against reality.

The discipline: AI assists elicitation and drafting; humans own validation, prioritization, and accountability.

## 23. Requirements Metrics Dashboard

A mature RE practice tracks:

- **Volatility**: change rate after baseline — rising volatility signals instability.
- **Escape rate**: % of requirements defects found after requirements phase — measures RE effectiveness.
- **Traceability coverage**: % of requirements linked to design/tests — measures management discipline.
- **Stakeholder satisfaction**: surveys rating clarity, completeness, responsiveness.
- **Time-to-agreement**: elapsed time from elicitation to approved baseline — measures process efficiency.

## 24. Capstone Exercises

1. **Requirements elicitation project.** For a real project, conduct comprehensive elicitation: stakeholder interviews, observation, document analysis, prototyping. Produce a requirements specification with traceability.

2. **NFR quantification exercise.** For a real system, quantify three NFRs: performance (latency/throughput), security (encryption/access control), availability (uptime/MTTR). Verify each is testable.

3. **Prioritization framework implementation.** For a real backlog, implement WSJF prioritization: calculate cost-of-delay ÷ job size for each item, reorder backlog, compare to current order.

4. **Requirements traceability system.** For a real project, implement requirements traceability: link requirements to design elements, code, and tests. Verify coverage and update process.

## 25. Summary

Requirements engineering is the discipline of converting human intention into verifiable system obligations. Its methods — elicitation, specification, analysis, prioritization, management, validation — are mature, but its execution remains irreducibly human and context-dependent. The treatise's central claims: requirements are emergent and volatile; non-functional requirements deserve engineering rigor equal to functional ones; traceability pays for itself in change-heavy environments; and every requirement should be testable, or it is not yet a requirement.

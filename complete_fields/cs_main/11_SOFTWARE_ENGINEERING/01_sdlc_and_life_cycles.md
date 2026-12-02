---
id: se-11-01
title: "The Software Development Life Cycle: Models, Phases, and Selection Criteria"
domain: "Software Engineering"
subdomain: "Software Process and Life Cycle Models"
abstract: "A systematic survey of software development life cycle (SDLC) models — waterfall, V-model, iterative, incremental, spiral, agile (Scrum/Kanban), and DevOps-oriented lifecycles — covering phase definitions, feedback structure, risk handling, cost-of-change economics, and criteria for choosing among them. Emphasizes that the SDLC is a socio-technical contract between engineering practice and organizational context, not a universal best practice."
keywords: [SDLC, waterfall, V-model, iterative development, incremental delivery, spiral model, agile, DevOps lifecycle, cost of change, process selection]
agent: "agent_se_testing"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources:
  - "Boehm, B. 'A Spiral Model of Software Development and Enhancement', IEEE Computer, 1988"
  - "Royce, W. 'Managing the Development of Large Software Systems', IEEE WESCON, 1970"
  - "Beck et al., 'Manifesto for Agile Software Development', 2001"
  - "Boehm & Turner, 'Balancing Agility and Discipline', Addison-Wesley, 2003"
  - "Sommerville, 'Software Engineering', Pearson, 10th ed., 2015"
evidence_class: "widely_accepted_practice"
related: ["se-11-14", "se-11-16", "se-11-06"]
status: "IN PROGRESS"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/11_SOFTWARE_ENGINEERING/01_sdlc_and_life_cycles.md
document_type: document
last_reviewed: 2026-11-24
---

# The Software Development Life Cycle

## 1. What the SDLC Is (and Is Not)

The software development life cycle (SDLC) is a structured framework that organizes the activities required to take software from conception to retirement. It names the phases — requirements, design, implementation, verification, validation, deployment, maintenance — and prescribes, at least loosely, their order, their entry and exit criteria, and the artifacts that flow between them. Critically, the SDLC is not merely a technical pipeline. It is a socio-technical arrangement: it determines who makes decisions, when feedback is collected, how risk is surfaced, and where cost-of-change is lowest. Two teams can follow the "same" lifecycle and produce radically different outcomes because the lifecycle interacts with team size, domain criticality, regulatory constraints, and the volatility of requirements.

This treatise surveys the major lifecycle families, explains their phase structure and feedback topology, derives selection criteria from first principles of change cost and risk, and situates modern DevOps practice as an evolutionary continuation rather than a replacement of the classical SDLC.

## 2. Phase Anatomy Common to All Models

Despite surface differences, nearly every SDLC variant decomposes into recognizably similar activities:

1. **Feasibility and requirements** — establish whether the system should be built and what it must do. Produces requirements specifications, use cases, or user stories.
2. **Design** — decide *how*: architecture, data models, interfaces, algorithms. Produces design documents, UML diagrams, API contracts, schema definitions.
3. **Implementation (coding)** — produce source code, unit tests, build scripts. Produces the software product itself plus developer documentation.
4. **Verification (testing)** — establish that the product conforms to its specification. Produces test plans, test cases, defect reports.
5. **Validation (acceptance)** — establish that the specification satisfies stakeholder needs. Produces acceptance test results, sign-off records.
6. **Deployment** — install, configure, and release into the production environment.
7. **Maintenance and evolution** — correct defects, adapt to environmental change, and enhance functionality across the remaining useful life of the system.

The differences between lifecycle models lie not in the existence of these activities but in their **ordering**, **granularity**, **iteration count**, **feedback latency**, and **allocation of authority** between stakeholders and engineers.

## 3. The Waterfall Model

The waterfall model — named by Winston Royce in 1970 though he explicitly cautioned against its naive interpretation — arranges the phases in strict sequence: requirements → design → implementation → verification → maintenance, with each phase's output feeding the next and no return to earlier phases. Royce's original paper actually described feedback between adjacent stages and stressed iterative prototyping; the rigid, no-return version that dominates industry folklore is better attributed to later textbook simplifications.

**Strengths.** Predictable planning: since requirements are fixed up front, estimates, staffing, and milestones can be committed early. Documentation is naturally thorough because each phase must produce a complete artifact before the next begins. Regulatory contexts (aerospace DO-178C, medical device IEC 62304, defense) sometimes require phase-gated evidence that resembles waterfall.

**Weaknesses.** The core defect is assumption of certainty: that requirements can be fully known before design begins and that design can be fully settled before coding. Empirical software engineering has repeatedly shown requirements to be emergent — stakeholders cannot reliably articulate needs until they see working software. Waterfall also delays integration and testing to late in the project, so defects that originate in requirements are discovered at maximum cost. Boehm's cost-of-change research estimated that defects introduced in requirements and discovered in system test or operations cost 10–100× more to fix than those caught in requirements review.

**When appropriate.** Short projects with extremely stable, well-understood requirements; embedded or safety-critical systems with mandated phase documentation; fixed-price contracts where change is contractually impossible. The honest modern verdict: waterfall survives as a *documentation and governance overlay* on iterative development rather than as a pure sequential build model.

## 4. The V-Model

The V-model is waterfall with an explicit symmetry: each development phase on the left side of the "V" (requirements, system design, detailed design) is paired with a verification phase on the right (acceptance testing, system testing, integration/unit testing), connected by traceability links. A requirement at the top of the left arm maps to acceptance tests at the top of the right arm; detailed design maps to unit tests at the bottom.

The V-model's contribution is **traceability discipline**: every design decision must trace upward to a requirement and downward to a test. This makes it standard in regulated domains where auditors must demonstrate that every requirement is verified. Its weakness is the same as waterfall's — it presumes complete, correct requirements and design before implementation, and its heavyweight ceremony is disproportionate for small teams.

## 5. Iterative and Incremental Models

**Incremental development** delivers the system in slices — each increment adds a coherent set of functionality, and after every increment the system is deployable and usable. **Iterative development** refines a complete-but-partial system through repeated cycles: each iteration revisits requirements, design, and code across the whole product.

In practice the two combine: the system is built as a sequence of increments, and within each increment the same activities iterate until the increment meets its quality bar. The key economic insight is that delivering *something working early* converts abstract requirements risk into concrete feedback. Stakeholders react to real behavior, which is far more informative than reacting to documents. Barry Boehm's spiral model (1988) formalized this insight by wrapping iterative development in explicit risk-analysis cycles — each loop begins by identifying the highest-risk unknowns (requirements, performance, technology, staffing) and chooses the next activity to retire the greatest risk.

## 6. The Spiral Model

Boehm's spiral model is best understood not as a competing lifecycle but as a **risk-driven meta-model** that can wrap any inner lifecycle. Each cycle has four quadrants: (1) objectives and constraints, (2) risk analysis and prototyping, (3) development and verification, (4) plan the next cycle. The model explicitly accommodates prototyping, simulation, and throwaway code as legitimate risk-reduction activities — anathema to strict waterfall but standard in modern practice.

The spiral model's enduring contributions are the principles that risk drives iteration order, that the customer evaluates artifacts at each cycle boundary, and that development proceeds "as if" for the next cycle even when the current one might be abandoned. Most modern agile practice is, structurally, a spiral with short cycles and a low-risk bias.

## 7. Agile Lifecycles

The Agile Manifesto (2001) and subsequent frameworks (Scrum, Kanban, Extreme Programming, SAFe) represent a family of lifecycles sharing four values and twelve principles rather than a single process. Common structural features:

- **Time-boxed iterations** (typically 1–4 weeks) producing a potentially releasable increment.
- **Prioritized backlogs** managed by a product owner; the team pulls work by business value.
- **Continuous feedback** through demos, retrospectives, and embedded customers.
- **Engineering discipline made explicit**: XP mandates test-first development, pair programming, continuous integration, and refactoring as non-negotiable practices rather than optional extras.
- **Emergent architecture**: design decisions are made as late as responsibly possible, guided by the current increment's needs.

**Scrum** provides roles (Product Owner, Scrum Master, Developers), events (Sprint, Planning, Daily Scrum, Review, Retrospective), and artifacts (Product Backlog, Sprint Backlog, Increment). **Kanban** removes time boxes entirely, visualizing flow on a board with work-in-progress limits; it optimizes for flow efficiency and is appropriate for maintenance and operations work with unpredictable arrival rates. **SAFe and related scaled frameworks** attempt to coordinate multiple agile teams; their adoption is widespread but empirically contested — coordination overhead can erase the benefits of team-level agility at scale.

## 8. DevOps-Oriented Lifecycles

DevOps reframes the lifecycle as a continuous loop rather than a sequence: **plan → code → build → test → release → deploy → operate → monitor → (feedback to plan)**. The decisive change is organizational: development and operations share responsibility for the production system, and deployment is automated and frequent rather than a discrete phase. The "two-pizza team" ownership model — a team owns a service end-to-end including its on-call rotation — collapses the historical wall between "builders" and "operators."

This treatise covers DevOps mechanics in depth elsewhere; for SDLC purposes the relevant point is that modern lifecycles have shifted the feedback boundary from *release* to *production telemetry*. Monitoring data now feeds requirements and design directly, closing a loop that classical SDLCs left open.

## 9. Lifecycle Selection: A Decision Framework

Selection should be driven by quantifiable context factors rather than fashion:

- **Requirements volatility.** High uncertainty → iterative/agile. Stable contractual requirements → waterfall or V-model with change control.
- **Cost of late defect discovery.** Safety-critical domains (avionics, medical, nuclear) where a defect costs lives → V-model discipline layered on iterative development, with formal verification where feasible.
- **System criticality and deployment model.** Continuously deployed consumer software tolerates frequent small releases; packaged enterprise software and embedded firmware require staged releases and longer verification.
- **Team size and distribution.** Small co-located teams thrive on Scrum/Kanban; large organizations need coordination mechanisms (SAFe, architecture review boards) or face integration chaos.
- **Regulatory environment.** FDA, DO-178C, ISO 26262, SOC 2 impose documentation and process-evidence requirements that constrain the lifecycle's freedom.
- **Risk profile.** Novel technology, unclear feasibility → spiral-style risk-front-loaded prototyping before committing to full construction.

The empirical literature (e.g., Boehm & Turner's "Balance" work) supports the conclusion that **hybrid** lifecycles dominate: disciplined engineering practices (version control, automated testing, design review) combined with iterative delivery and risk-driven sequencing. No serious modern practice is "pure" anything.

## 10. The Economics of Lifecycle Choice

Two frameworks explain why iteration matters economically:

- **Cost of change curve.** Classical wisdom (Boehm, IBM Systems Sciences Institute data) holds that defect correction cost grows roughly exponentially with the phase in which the defect is discovered — requirements-phase fixes are orders of magnitude cheaper than production fixes. Modern continuous delivery and strong automated testing partially flatten this curve, but it has not eliminated the advantage of early feedback.
- **Real options reasoning.** Iterative development preserves option value: each increment is a checkpoint that can redirect investment. Waterfall commits the full budget to one interpretation of requirements; iterative development commits incrementally and can stop or pivot when marginal value turns negative.

## 11. Common Failure Modes

Lifecycle models fail less often from wrong choice than from **cargo-cult adoption**: teams performing agile ceremonies (stand-ups, sprints) while retaining waterfall economics (requirements frozen, testing deferred, integration at sprint end). Other recurring failure modes include: documentation produced for its own sake rather than as a communication medium; estimates treated as commitments rather than probabilistic forecasts; feedback collected but not acted upon; and metrics (velocity, burndown) optimized as ends rather than means.

## 12. Worked Case Studies in Lifecycle Selection

Abstract selection criteria become concrete only through cases. Consider four contrasting projects and trace the reasoning a competent engineering organization would apply.

**Case A — avionics flight-control software.** Requirements derive from certification standards (DO-178C) that mandate documented requirements, design, and verification evidence at each level of criticality. Failure cost is measured in lives; the system cannot be "patched" in flight. The lifecycle is a V-model with formal verification at the kernel: requirements are baselined and change-controlled, design is reviewed against requirements, and every requirement carries a traceable test. Iteration happens *within* phases (multiple design reviews, prototype iterations on non-critical parts) but the phase gates are non-negotiable. The lesson: regulation can mandate a lifecycle shape, and attempting to substitute "agile" ceremonies for required evidence produces audit failure, not speed.

**Case B — a consumer mobile banking app.** Requirements volatility is extreme: fraud patterns evolve weekly, competitors ship features monthly, and the regulatory surface (PCI DSS, PSD2, local banking laws) changes quarterly. The lifecycle is continuous delivery: trunk-based development, feature flags for incomplete work, canary releases, and production telemetry feeding the backlog. The "increment" is a deploy, not a sprint boundary. What remains of classical SDLC is the phase *concepts* — plan, build, verify, release, operate — but they execute continuously and in parallel rather than sequentially.

**Case C — an internal ERP replacement at a mid-size manufacturer.** Requirements are moderately stable (accounting rules change slowly) but the user base is large, heterogeneous, and politically complex — thirty department heads each believe their workflow is unique. The chosen lifecycle is a phased waterfall/agile hybrid: a fixed-price discovery and design phase producing a signed requirements baseline (contractually necessary for budget approval), followed by iterative construction in department-priority order with quarterly acceptance milestones. This is waterfall economics wrapped around incremental delivery — a legitimate hybrid when procurement demands fixed scope but users cannot articulate needs until they see software.

**Case D — a research prototype for a novel ML inference accelerator.** Feasibility is the dominant risk: nobody knows whether the hardware meets latency targets or whether the model fits in memory. The lifecycle is spiral at full strength: each cycle is dominated by a prototype or simulation whose explicit purpose is to retire the highest-risk unknown. Documentation is deliberately thin until feasibility is proven; "throwaway" code is expected. If the prototype succeeds, the lifecycle transitions — often painfully — toward a more disciplined model as the system approaches production.

These cases illustrate the framework of Section 9: the same "software development" activity demands radically different lifecycle topology depending on requirement volatility, failure cost, regulatory environment, and the dominant risk. Teams that import a lifecycle without performing this analysis are performing cargo-cult process selection — the failure mode catalogued in Section 11.

## 13. The SDLC as an Organizational Contract

A deeper way to understand lifecycle models is as contracts between organizational roles. Waterfall's contract is explicit and hierarchical: analysts own requirements, architects own design, developers own code, QA owns verification, operations owns deployment. Each role hands off a completed artifact and is accountable for its quality. This contract is efficient when the artifact transfer is cheap and the receiving role can verify quality locally — it fails catastrophically when defects originate upstream, because the feedback path from production back to requirements passes through every intermediate role's incentive structure ("not my problem" at each boundary).

Agile lifecycles rewrite the contract: the team owns the increment end-to-end, the product owner owns prioritization but not specification detail, and "done" means "deployed and observable in production" rather than "code complete." The contract is thinner but the feedback loop is shorter. DevOps collapses the contract further: there is no handoff at all — the same people who write code operate it, so the boundary between "my work" and "your problem" disappears. The DORA research program's consistent finding is that this organizational contraction — not any specific tool — is what predicts delivery performance.

This framing explains several empirical puzzles. Why do "agile transformations" fail? Because organizations adopt agile ceremonies (sprints, standups, burndowns) while keeping the waterfall contract — analysts still write frozen requirements, developers still "throw code over the wall" to QA, and operations still receives finished artifacts. The ceremonies are visible; the contract is not, so the contract silently persists. Why does waterfall persist in regulated domains? Because its artifact-based contract generates exactly the evidence auditors require — phase-gated documents are a feature, not a bug, when the auditor is the real customer. Lifecycle selection, done well, is really the question: *what organizational contract best matches this system's risk, volatility, and accountability structure?*

## 14. Quantitative Signals for Lifecycle Health

Regardless of chosen model, mature organizations instrument the lifecycle itself. Useful signals include:

- **Requirements defect escape rate**: fraction of requirements defects discovered after the requirements phase. Rising escape rates predict downstream cost explosion; they are the earliest warning of lifecycle breakdown.
- **Feedback latency**: elapsed time from a stakeholder's first contact with a change to their confirmation it works. Waterfall's latency is measured in months; continuous delivery's in hours. This single metric correlates strongly with requirements quality because short loops prevent wrong assumptions from compounding.
- **Change failure rate**: fraction of deployments causing degraded service or rollback (one of the four DORA metrics). High values indicate the verification portion of the lifecycle is under-resourced relative to the deployment portion.
- **Cost of delay**: the economic loss per unit time a feature or fix is delayed — the input to WSJF prioritization and the honest way to compare lifecycle alternatives. A team delivering in two-week increments with high cost-of-delay should move to continuous delivery; one with near-zero cost-of-delay (internal tools, batch systems) may rationally prefer longer cycles.
- **Rework ratio**: effort spent fixing vs. building new capability. Classic waterfall projects routinely show 40%+ rework; healthy iterative projects target <20%.

These metrics convert lifecycle philosophy into management information. The meta-lesson of this treatise is that the SDLC is not a diagram to be adopted but a feedback system to be tuned: measure the latency and defect flows, identify where assumptions go untested longest, and shorten the loop that carries the highest risk.

## 15. Exercises

1. **Lifecycle selection exercise.** For each of: (a) a pacemaker firmware update mechanism, (b) a viral consumer photo-filter app, (c) a tax-filing SaaS product, (d) a university course-scheduling system — specify the dominant risk, requirements volatility class, regulatory constraints, and recommend a lifecycle with justification. Compare your answer to a colleague's; disagreements reveal which context factors you weighted differently.

2. **Feedback-latency audit.** Pick a real project you know. Trace one requirement from first stakeholder conversation to production use. Count the handoffs, estimate elapsed time at each, and identify the single longest feedback loop. Propose one change that would shorten it and estimate the defect-detection benefit using the cost-of-change curve.

3. **Contract analysis.** Write the implicit organizational contract for your team's current lifecycle: who owns requirements, who verifies them, what "done" means, and who is paged when production breaks. Mark every place where responsibility is ambiguous — each ambiguity is a future defect or conflict.

4. **Hybrid design.** Design a lifecycle for a fintech payments platform that must satisfy PCI DSS audit requirements while competing with consumer-grade release velocity. Specify which phases are gated, which are continuous, and what evidence each gate produces.

## 16. Summary

The SDLC is the skeleton on which all other software engineering practices hang. Its historical arc — from Royce's staged waterfall through Boehm's risk-driven spiral to the agile family and DevOps loops — reflects a deepening understanding that software is *learned about*, not merely *specified*. The modern lifecycle is continuous, feedback-saturated, and risk-aware; its selection remains a context-dependent engineering decision, not a dogma.

---
title: "Economics × Operations Research & Management Science — Method Transfer Notes"
corpus_id: economics
corpus_path: complete_fields/economics_master_corpus/38_INTERDISCIPLINARY_STUDIES/econ_and_operations_research.md
document_type: document
last_reviewed: 2026-11-30
scope: "OR/MS techniques — optimization, queueing, inventory, scheduling — applied to economic problems, and the limits of importing optimization frameworks into strategic economic contexts."
---
# Economics × Operations Research & Management Science — Method Transfer Notes

**Scope:** OR/MS techniques — optimization, queueing, inventory, scheduling — applied to economic problems, and the limits of importing optimization frameworks into strategic economic contexts.

## Productive Connections

**Linear and nonlinear programming.** LP for production planning, transportation problems, portfolio optimization; nonlinear programming for consumer/producer optimization; integer programming for discrete choice and matching problems.

**Queueing theory.** Erlang models for service systems, call centers, hospital waiting times, traffic congestion; Little's law; queueing networks for supply chains and computer systems.

**Inventory theory.** EOQ (economic order quantity), newsvendor models, safety stock, just-in-time; inventory management in retail, manufacturing, and healthcare.

**Scheduling and resource allocation.** Project scheduling (CPM/PERT), machine scheduling, workforce scheduling; resource allocation in healthcare, transportation, and project management.

**Network optimization.** Shortest path, max flow, min cost flow for logistics, supply chains, and infrastructure; transportation and assignment problems.

**Game theory origins in OR.** von Neumann's minimax theorem and the early development of game theory were motivated by OR problems (zero-sum games, military applications); mechanism design shares mathematical foundations.

**Stochastic optimization.** Robust optimization, stochastic programming, and scenario analysis for decision-making under uncertainty — directly applicable to economic planning and policy.

**Simulation and Monte Carlo.** Discrete-event simulation for complex systems; Monte Carlo methods for risk analysis and option pricing.

## Limits of Method Transfer

**Optimization assumes known objectives and constraints.** OR optimizes given objective functions; economics questions how objectives form, change, and conflict. The objective function itself is a political and economic question.

**Deterministic vs. strategic.** OR models often treat agents as passive or cooperative; economic agents strategize, deceive, and adapt — changing the problem being optimized.

**Institutional messiness.** OR assumes away institutional context — enforcement, politics, culture — that determines whether optimal solutions are implementable.

**Optimization vs. satisficing.** OR seeks optimal solutions; economic agents satisfice due to bounded rationality and computational limits.

**Static vs. dynamic.** Many OR models are static; economic systems are dynamic with learning, adaptation, and path dependence.

## Guidance for Interdisciplinary Work

- For operations management, combine OR optimization with organizational and incentive considerations — optimal solutions may not be implementable.
- For policy design, use OR methods for resource allocation but account for strategic responses and distributional effects.
- For supply chains and logistics, model strategic behavior (hold-up, double marginalization) alongside optimization.
- For healthcare and public services, balance efficiency optimization with equity and access.

## Deeper Examples & Case Studies

**Linear programming in production planning.** LP optimizes production mixes, transportation, and resource allocation — the workhorse of operations management. But LP assumes known demand, costs, and constraints; real systems face uncertainty, strategic behavior, and changing objectives.

**Queueing theory in service systems.** Erlang's models for telephone networks, applied to call centers, hospital waiting times, and traffic congestion. Little's law (L = λW) relates queue length, arrival rate, and waiting time — a fundamental result used everywhere from healthcare to computer systems.

**Inventory theory and just-in-time.** EOQ (economic order quantity) balances ordering costs vs. holding costs; newsvendor models handle perishable inventory; just-in-time minimizes inventory but proved fragile in supply chain disruptions (2011 earthquake, COVID-19).

**Scheduling and resource allocation.** CPM/PERT for project scheduling; machine scheduling for manufacturing; workforce scheduling for hospitals and call centers. These optimize known systems but assume away strategic behavior and institutional constraints.

**Game theory's OR origins.** von Neumann's minimax theorem and early game theory were motivated by OR problems (zero-sum games, military applications). Mechanism design shares mathematical foundations — both optimize over strategic agents.

## The Objective Function Problem

- OR optimizes given objectives; economics questions how objectives form and conflict.
- Strategic agents change the problem — optimizing assuming passive agents fails when agents strategize.
- Institutional context (enforcement, politics, culture) determines whether optimal solutions are implementable.
- Satisficing vs. optimizing — economic agents often can't or won't optimize fully.

## Synthesis & Key Takeaways

OR/MS contributes **optimization rigor** — linear programming, queueing theory, inventory models, scheduling, network optimization, stochastic optimization, and simulation. These tools are workhorses of operations management, logistics, and resource allocation.

The critical limit is the objective function problem: OR optimizes given objectives; economics questions how objectives form and conflict. Strategic agents change the problem; institutional context determines implementability; and economic agents often satisfice rather than optimize.

The productive posture: use OR methods for **resource allocation and operations optimization** — but account for strategic behavior, uncertainty, and institutional constraints. For supply chains, model hold-up and double marginalization alongside optimization; for policy, balance efficiency with distributional effects.

## Cross-References

See `econ_and_engineering.md` (systems engineering), `econ_and_management_science.md` (organizational context), `econ_and_statistics.md` (stochastic optimization). Survey: `interdisciplinary_integration.md` §16, §21.

---
domain_id: AIIS-10-052
title: Planning, Execution, and Long-Horizon Task Management
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div09-11
keywords: [planning, execution, task decomposition, hierarchical planning, HTN, execution monitoring, plan repair, long-horizon tasks, scheduling]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/10_AUTONOMOUS_AGENTS_MULTI_AGENT/CH052_PLANNING_EXECUTION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Planning, Execution, and Long-Horizon Task Management

## Abstract

Planning is the process of finding action sequences that achieve goals, and execution is the process of carrying them out in a dynamic environment. This chapter covers the planning-execution lifecycle comprehensively. We formalize planning problems (state spaces, goals, actions with preconditions/effects), survey classical planning algorithms (forward/backward search, partial-order, HTN, temporal, probabilistic), and analyze execution-time challenges — monitoring, replanning, failure recovery, and commitment management. We then address long-horizon task management: task decomposition, hierarchical planning, scheduling, resource constraints, and the integration of planning with learning (RL, LLM-based planning). The chapter emphasizes the gap between plan generation and robust execution — most planning research assumes static environments, while real agents face dynamic, uncertain, partially observable worlds. We identify open problems in scalable planning, plan explanation, and lifelong planning.

## Keywords

planning, execution, task decomposition, hierarchical planning, HTN, plan monitoring, replanning, long-horizon tasks, scheduling, PDDL

## 1. Introduction

Planning answers: *what sequence of actions will achieve my goal?* Execution answers: *how do I carry out that sequence robustly in a changing world?* Together they form the deliberative core of agent architectures (CH051) — the "think" in sense-think-act [ESTABLISHED].

Planning is one of AI's oldest problems (GPS, Newell & Simon, 1959) and remains central: from robot task planning to software workflow automation to LLM agent orchestration. The challenge has evolved from finding *any* plan to finding *good* plans (optimal, robust, explainable) at scale in uncertain, dynamic environments [ESTABLISHED].

This chapter surveys planning formalisms and algorithms, then focuses on the under-studied execution side — where most real-world planning failures occur.

## 2. Formal Foundations

### 2.1 Planning problems

A classical planning problem is a tuple $\Pi = \langle S, s_0, G, A \rangle$ [ESTABLISHED]:

- $S$: set of states (world configurations).
- $s_0 \in S$: initial state.
- $G \subseteq S$: goal states (or goal conditions).
- $A$: set of actions, each with preconditions (required state properties) and effects (state changes).

A *plan* is a sequence $\pi = \langle a_1, \dots, a_n \rangle$ such that executing actions from $s_0$ reaches a goal state. Planning is search in state space — PSPACE-complete in general, NP-hard for many practical fragments [ESTABLISHED].

### 2.2 Action representations

- **STRIPS**: actions defined by precondition list and add/delete lists — simple but limited (no conditional effects, no negative preconditions without extension).
- **PDDL** (Planning Domain Definition Language): the standard for classical planning competitions — supports typing, conditional effects, numeric fluents, temporal constraints, and more [ESTABLISHED].
- **Hierarchical Task Networks (HTN)**: decompose high-level tasks into subtask networks — plans are task decompositions, not just action sequences.
- **Numeric planning**: state variables include continuous quantities (time, fuel, distance) with linear constraints.
- **Temporal planning**: actions have durations, deadlines, and temporal constraints (before, during, overlaps).

### 2.3 Plan quality metrics

Beyond feasibility, plans are evaluated on [ESTABLISHED]: length (number of actions), cost (time, resources, risk), robustness (tolerance to perturbations), explainability (human-understandability), and optimality (provably minimal cost). Multi-objective planning trades these off — a key research area.

## 3. Classical Planning Algorithms

### 3.1 State-space search

- **Forward search (progression)**: from initial state, apply actions, check goal — A*, greedy best-first, weighted A*.
- **Backward search (regression)**: from goal, apply inverse actions to initial state — often more efficient when goals are specific.
- **Bidirectional search**: meet in middle — effective for some domains.

Heuristics are critical: domain-independent heuristics (delete relaxation, additive heuristics, LM-cut) estimate cost-to-go without search [ESTABLISHED]. The delete relaxation heuristic assumes actions' delete effects don't apply — admissible but potentially weak; LM-cut improves by computing landmarks (facts that must be achieved). Modern planners (Fast Downward, FF, LAMA) combine multiple heuristics and search strategies, solving IPC benchmark problems with hundreds of actions [ESTABLISHED].

### 3.2 Means-ends analysis and GPS

The General Problem Solver (GPS, Newell & Simon, 1959) introduced means-ends analysis: compare current state to goal, find an operator reducing the difference, apply recursively [HISTORICAL]. This recursive subgoal structure influenced HTN planning and means-ends reasoning in modern agents. GPS demonstrated both the power and brittleness of early planning — it solved toy problems (blocks world) but failed on real domains due to the frame problem and combinatorial explosion.

### 3.3 Partial-order planning

Partial-order planners (POCL, PSP) represent plans as partially ordered action sets — actions have precedence constraints but no total order [ESTABLISHED]. Advantages: flexibility (multiple valid orderings), efficiency (avoid committing to unnecessary ordering), natural handling of concurrent actions. Used in scheduling and multi-agent planning.

### 3.4 Hierarchical Task Network planning

HTN planning decomposes abstract tasks into primitive actions via *methods* — each method specifies subtasks and ordering constraints [ESTABLISHED]. Example: "make-coffee" decomposes into "grind-beans → boil-water → brew → serve." HTN is intuitive for human-designed plans, supports domain knowledge, and produces explainable plans (the decomposition tree). Limitations: requires methods to be predefined, can loop on recursive tasks, less flexible than state-space search for novel problems.

### 3.5 Temporal and numeric planning

- **Temporal planning**: actions have durations; plans satisfy temporal constraints — uses temporal networks (Simple Temporal Problems, STPs) for consistency checking.
- **Numeric planning**: state includes continuous variables; constraints are linear — uses SMT solvers or specialized propagators.
- **PDDL+**: adds continuous dynamics (differential equations) for hybrid systems — connects to robotics (Division 11).

### 3.6 Planning algorithm comparison

| Algorithm | Representation | Strengths | Weaknesses | Complexity |
|---|---|---|---|---|
| Forward search | State space | Simple, complete | Goal-agnostic heuristics | PSPACE |
| Backward search | State space | Goal-directed | Many applicable actions | PSPACE |
| Partial-order | Plan space | Flexible ordering | Complex search | NP–PSPACE |
| HTN | Task hierarchy | Exploitable structure | Needs methods | Varies |
| Temporal | Temporal nets | Handles durations | Complex constraints | NP–EXPTIME |
| Probabilistic | MDP/POMDP | Handles uncertainty | Curse of dimensionality | PSPACE+ |
| Learning-based | Neural/RL | Scales, adapts | Opaque, sample-hungry | Varies |

### 3.7 Probabilistic and contingent planning

When actions have uncertain outcomes, planning becomes probabilistic [ESTABLISHED]:

- **MDP planning**: states have transition probabilities; policies maximize expected reward (Division 04).
- **POMDP planning**: partial observability adds belief states — computationally hard.
- **Contingent planning**: plans include contingencies for possible outcomes — tree-structured plans.
- **Replanning**: generate plan, execute, observe outcome, replan — the standard approach for uncertainty.

## 4. Execution: From Plan to Action

### 4.1 The execution problem

Plans assume a static, fully observable world; reality is dynamic, partially observable, and uncertain [ESTABLISHED]. Execution must:

- **Monitor**: track plan progress — which actions completed, current state.
- **Detect failures**: recognize when reality diverges from plan assumptions.
- **Recover**: repair plans, replan, or adapt actions.
- **Manage commitments**: decide when to stick with plan vs reconsider (practical reasoning, CH051).

### 4.2 Execution monitoring

Monitoring compares expected vs actual state after each action [ESTABLISHED]:

- **State-based**: check if current state matches plan expectation.
- **Goal-based**: check if goal is achieved regardless of path.
- **Progress-based**: track which plan steps completed.
- **Anomaly detection**: identify unexpected observations (sensor failures, external interference).

### 4.3 Plan repair and replanning

When execution fails, options include [ESTABLISHED]:

- **Replan from scratch**: discard plan, generate new one — simple but wasteful.
- **Plan repair**: modify existing plan minimally — preserve completed actions, adjust remaining.
- **Local repair**: fix only affected portion — efficient for localized failures.
- **Execution-time reasoning**: BDI-style practical reasoning — reconsider intentions when circumstances change.

Modern approaches use learning: RL for execution policies, LLMs for plan adaptation, learned heuristics for faster replanning [EMERGING].

### 4.4 Commitment management

Agents must balance plan commitment (efficiency) vs flexibility (adaptability) [ESTABLISHED]. BDI theory provides principles: agents maintain intentions unless new information makes them impossible or less desirable. Commitment strategies: blind commitment (never replan), single-minded commitment (replan only if plan fails), open-minded commitment (reconsider whenever better options appear) — trade-offs between stability and optimality [ESTABLISHED].

### 4.5 Execution architectures

Execution can be organized in several ways [ESTABLISHED]:

- **Script-based**: fixed action sequences — simple but inflexible.
- **Plan interpreter**: executes plan steps, monitors preconditions — standard classical approach.
- **Behavior-based**: reactive execution of plan steps as behaviors — more robust to perturbations.
- **Skill-based**: plans invoke learned skills (motor primitives, API calls) rather than primitive actions — abstraction enables scalability.

The choice depends on environment dynamics, action reliability, and the level of abstraction at which plans operate.

## 5. Long-Horizon Task Management

### 5.1 The long-horizon problem

Long-horizon tasks (hours to days: household chores, software development, scientific research) challenge planning: state spaces explode, goals are abstract, subgoals interact, and environments change [ESTABLISHED]. Standard planning algorithms don't scale; new approaches needed.

### 5.2 Task decomposition

Decomposing complex tasks into subtasks is essential [ESTABLISHED]:

- **Hierarchical decomposition**: break goal into subgoals recursively (HTN-style).
- **Temporal decomposition**: sequence subtasks over time.
- **Functional decomposition**: divide by function/role (perception, reasoning, action).
- **Resource decomposition**: allocate resources (time, compute, personnel) across subtasks.

LLM agents excel at task decomposition — generating natural language subtask lists — but struggle with maintaining consistency across long horizons [EMERGING].

### 5.3 Scheduling and resource constraints

Real tasks have temporal constraints (deadlines, durations) and resource constraints (limited tools, personnel, compute) [ESTABLISHED]. Scheduling algorithms: constraint programming, SMT solving, metaheuristics (genetic algorithms, simulated annealing), and dedicated solvers (CP Optimizer, Google OR-Tools). Multi-agent scheduling adds coordination complexity (CH054).

### 5.4 Lifelong planning

Agents operating over extended periods must handle: plan library accumulation (learn reusable plans), plan generalization (abstract specific plans), continual learning (improve from experience), and knowledge revision (update beliefs, goals, plans) [EMERGING]. This connects to lifelong learning (Division 04) and cognitive architectures (CH051).

### 5.5 Long-horizon planning approaches

Several research directions address long-horizon planning [EMERGING]:

- **Hierarchical reinforcement learning**: learn policies at multiple time scales — options framework, feudal RL.
- **LLM-based hierarchical planning**: LLM generates high-level plans, decomposes to subtasks, delegates to specialized agents — e.g., AutoGPT, BabyAGI, MetaGPT patterns.
- **Programmatic planning**: generate executable code as plans — more robust than natural language plans (verification, debugging).
- **Curriculum learning**: train on progressively harder tasks — build capability incrementally.
- **World models**: learn predictive models of environment dynamics — plan through learned models (Dreamer, MuZero).

## 6. Planning with Learning

### 6.1 Learning-augmented planning

Modern planning integrates learning [EMERGING]:

- **Learned heuristics**: neural networks estimate cost-to-go — dramatically speed up search (e.g., in Go, where AlphaZero's value network guides MCTS).
- **Learned action models**: neural networks predict action effects — enable planning in domains without hand-coded models.
- **RL policies**: learn policies directly, bypassing explicit planning — sample-inefficient but handles high-dimensional state.
- **LLM planning**: LLMs generate plans in natural language — flexible but unreliable (hallucination, inconsistency).

### 6.2 The planning-learning spectrum

Pure planning (symbolic search) vs pure learning (RL) vs hybrids [ESTABLISHED]: planning is sample-efficient and explainable but brittle; learning is flexible but sample-inefficient and opaque. Modern systems combine: learned components for perception/prediction, symbolic planning for reasoning, RL for execution policies — the neuro-symbolic approach (Division 03).

### 6.3 LLM-based planning

LLMs have emerged as general-purpose planners [EMERGING]: given a goal and context, they generate action sequences in natural language or code. Patterns:

- **Direct planning**: single LLM call generates complete plan — fast but error-prone for complex tasks.
- **Iterative replanning**: LLM plans step-by-step, observes results, replans — more robust (ReAct pattern).
- **Hierarchical**: high-level LLM plans, sub-LLMs or tools execute subtasks — scales to complex tasks.
- **Program-of-thought**: LLM generates executable code as plan — verifiable, debuggable.

Limitations [EMERGING]: hallucinated actions (inventing nonexistent tools), inconsistent long-horizon plans, poor spatial/temporal reasoning, and inability to verify plan correctness without execution. LLM planning is promising for open-ended tasks where classical planning lacks models, but unreliable for safety-critical applications.

## 7. Applications

Planning and execution underpin diverse applications [ESTABLISHED]:

- **Robotics**: task and motion planning (TAMP) — high-level task planning + low-level motion planning (Division 11).
- **Software agents**: workflow automation, DevOps pipelines, code generation with verification.
- **Game AI**: strategy planning, opponent modeling, real-time tactical decisions.
- **Manufacturing**: production scheduling, supply chain optimization.
- **Healthcare**: treatment planning, clinical pathway optimization.
- **Personal assistants**: calendar management, travel planning, task coordination.

## 8. Limitations and Open Problems

- **Scalability**: classical planning doesn't scale to large, complex domains; approximate methods sacrifice guarantees.
- **Uncertainty**: real environments are stochastic and partially observable; planning under uncertainty is hard.
- **Execution gap**: plans assume ideal conditions; real execution faces sensor noise, actuator errors, dynamic environments.
- **Explainability**: plans are explainable, but execution failures and replanning decisions are harder to explain.
- **Long-horizon coherence**: maintaining consistent goals and plans over extended periods.
- **Integration with learning**: combining symbolic planning with neural learning remains challenging.

## 9. Worked Example: Planning a Household Chore End to End

To make the abstractions concrete, consider a mobile manipulator asked to *"put the dirty cup in the dishwasher and start it."* We trace the full lifecycle: problem formalization, plan generation, execution, failure, and repair.

### 9.1 Problem formalization

A minimal STRIPS-style domain captures the essential structure [ESTABLISHED]:

```
(:action pickup
  :parameters (?r - robot ?o - object)
  :precondition (and (at ?r ?o) (gripper-empty ?r) (reachable ?r ?o))
  :effect (and (holding ?r ?o) (not (gripper-empty ?r))))

(:action place
  :parameters (?r - robot ?o - object ?loc - location)
  :precondition (and (holding ?r ?o) (at ?r ?loc) (clear ?loc))
  :effect (and (at ?o ?loc) (not (holding ?r ?o)) (gripper-empty ?r)))

(:action run-dishwasher
  :parameters (?r - robot ?d - appliance)
  :precondition (and (at ?r ?d) (loaded ?d) (door-closed ?d))
  :effect (and (running ?d)))
```

The state includes robot pose, object poses, gripper status, and appliance state. The goal is a conjunction: $(\text{at cup dishwasher}) \wedge (\text{running dishwasher})$ [ESTABLISHED]. Notice what the formalization forces the designer to make explicit: `reachable` hides a motion-planning subproblem (CH056 §6); `loaded` is itself a derived predicate over the contents of the dishwasher; `door-closed` couples a physical action (closing the door) to the high-level goal. Every abstraction in the schema is a potential execution-time failure point — this is the formal version of the "execution gap" noted in §4.

### 9.2 Plan generation

A forward-search planner (A* with the delete-relaxation heuristic of §3.1) produces a plan of roughly eleven actions: navigate to cup, grasp, navigate to dishwasher, open door, place cup, close door, press start [ESTABLISHED]. The planner's output is a *linearization* — a total order of actions — even though the partial-order representation (§3.3) would permit several valid orderings. In practice the chosen order matters: placing the cup before navigating to the dishwasher would be invalid, and the heuristic should price this in.

An HTN planner would produce a more explainable artifact: the task `tidy-kitchen` decomposes via methods into `clear-table`, `load-dishwasher`, `run-appliance` subtasks, each further decomposed to primitive actions (§3.4). The decomposition tree doubles as an explanation — a property valued in human-robot collaboration (CH057 §7) — but only because a human wrote the methods; HTN cannot invent the decomposition for a novel appliance [ESTABLISHED].

### 9.3 Execution and failure

Suppose mid-execution the robot's camera reports the cup has moved — a child bumped the table. A state-based monitor (§4.2) compares expected versus observed state and detects divergence at the `pickup` precondition: the cup is no longer where the plan assumed. Three recovery options illustrate the commitment trade-off of §4.4:

- **Blind commitment**: continue executing; `pickup` fails its precondition check and aborts. Safe but useless.
- **Single-minded commitment**: keep the goal, discard the affected suffix, and replan from the current state. The planner produces a short repair: navigate to cup's new pose, re-grasp, resume. Cost: one replanning call plus the lost prefix — acceptable.
- **Open-minded commitment**: reconsider the whole task — perhaps the dishwasher is now occupied by other dishes, changing the goal's feasibility. More robust to surprise, more expensive.

The standard engineering answer is hierarchical: monitor locally, replan minimally, escalate to goal reconsideration only when local repair fails repeatedly (§4.3). Learned replanning heuristics (RL for plan repair, §6) are emerging but rarely deployed in safety-relevant settings [EMERGING].

### 9.4 What the example teaches

Three lessons generalize. First, *formalization is where the difficulty hides*: predicates like `reachable` and `loaded` conceal subproblems whose solvers fail independently of the high-level planner — real systems use TAMP-style interleaving (CH056 §6.5) precisely because this example's clean separation rarely holds. Second, *failure is normal, not exceptional*: execution monitoring and repair are first-class components, not error handlers; planning research historically underweighted them relative to plan optimality (§8). Third, *explanation and efficiency pull in opposite directions*: the linearized action sequence is cheapest to execute but hardest to justify; the HTN tree is auditable but constrained to known decompositions — an instance of the multi-objective trade-offs in §2.3. At scale, the same pattern recurs: LLM-based planners (ReAct-style, §6.3) generate the "plan" as natural language, tool calls supply the "actions" (CH053), and monitoring is left to the model's own context — which is why long-horizon coherence remains an open problem (§8).

### 9.5 Failure-mode analysis

The worked example exhibits each failure family from §4.1 and §7.2 in miniature [ESTABLISHED]:

| Failure | Detection signal | Repair cost | Prevention |
|---|---|---|---|
| World state diverges (cup moved) | Monitor predicate check | Low (local replan) | Frequent re-perception |
| Action physically fails (grasp slips) | Torque/vision anomaly | Medium (retry + adapt grasp) | Compliant control, tactile feedback (CH056 §3.4) |
| Subproblem solver fails (`reachable`) | Motion planner timeout | High (may require task change) | Interleaved TAMP search |
| Goal becomes infeasible (dishwasher occupied) | Goal check during repair | Highest (goal reconsideration) | Open-minded commitment policy |
| Stale knowledge (door already open) | Belief revision conflict | Low | Perception refresh before acting |

Two patterns stand out. First, failures *cluster at abstraction boundaries*: the high-level planner assumed `reachable`, `loaded`, and `clear` were decidable predicates, but each hides a geometric or physical solver whose assumptions (static environment, known object poses) are exactly what real execution violates. Second, detection quality bounds recovery quality — a monitor that only checks goal predicates will not notice a cup moved *after* being placed, while progress-based monitoring catches it immediately but generates more interrupts. Modern systems therefore layer monitors: fast local checks at every action, slower consistency checks across plan segments, and periodic global re-validation — a direct analogue of the real-time hierarchy in CH056 §7.1, where deliberative loops run slower than reactive ones.

### 9.6 Benchmark context

How does this example scale to evaluated systems? IPC planning benchmarks (e.g., the deterministic track of the International Planning Competition) test exactly the formalization-to-plan half of the pipeline on domains like logistics, rover navigation, and blocks worlds — but with static, fully observable worlds where the execution problems of §4 never arise [ESTABLISHED]. The planning-with-execution gap shows up in robotics benchmarks instead: ALFRED and TEACh evaluate household instruction following where perception noise, object displacement, and partial observability make monitoring and replanning mandatory rather than optional [ESTABLISHED]. LLM-agent benchmarks (WebArena, τ-bench — CH053 §5.3) push further into open-ended tool-mediated tasks where plans must be regenerated every few steps. The trajectory of the field is clear: evaluation is migrating from "did it find a plan" to "did it complete the task under realistic disturbance" — and the worked example above is a minimal instance of the latter.

### 9.7 Second domain: plan explanation under audit

Now suppose the household robot's plan must be *defensible*: a user asks why the robot chose to run the dishwasher before loading it, or an insurer asks whether the plan minimized hazard. The linear action sequence cannot answer — it encodes *what*, not *why*. The HTN decomposition (§3.4) can: "run-dishwasher was scheduled after load-dishwasher because method M3 orders subtask execution by appliance dependency" [ESTABLISHED]. This is the explanation asymmetry noted in §2.3, and it has measurable consequences: plan-explanation quality is an active evaluation axis in human-robot interaction (CH057 §7.5), where users who can inspect decompositions calibrate trust better than users shown opaque action lists [EMERGING].

The deeper open problem is *counterfactual explanation*: "why not plan B?" requires either re-running the planner with constraints (expensive but exact) or learning a surrogate explanation model (fast but approximate) [EMERGING]. Neither is standard; most deployed systems offer trace logging rather than genuine explanation — a gap between what planning research can produce and what deployment requires.

### 9.8 Scaling the example: when search fails

The household example is deliberately small — tens of objects, dozens of actions. Scaling to a real home (hundreds of objects, open vocabulary, human agents moving things) breaks every assumption: the state space explodes beyond enumeration (§8 scalability); goals become underspecified ("tidy up" is not a conjunction of predicates); and other agents invalidate plans continuously. This is precisely why §5.5's learning-based approaches exist — but each trades a guarantee for scale: learned heuristics lose admissibility, RL policies lose interpretability, LLM planners lose verifiability [EMERGING]. The field's trajectory suggests hybrid architectures will dominate: symbolic planning for the safety-critical skeleton, learned components for perception and local decisions, and explicit monitors for the execution gap — a division of labor that mirrors the layered architecture of CH056 §7.

## 10. Conclusion / Synthesis

Planning and execution form the deliberative core of intelligent agents — transforming goals into action sequences and carrying them out robustly. The field has evolved from classical search-based planning through HTN and temporal planning to modern learning-augmented and LLM-based approaches. The central challenge remains the gap between plan generation (which assumes ideal conditions) and execution (which faces messy reality) — solved through monitoring, repair, and commitment management. For the AIIS corpus, planning is the bridge between agent architectures (CH051) and autonomous action (CH053–CH055).

## Cross-References

- Chapter 51 (Agent Architectures; AIIS-10-051) — deliberative architectures using planning
- Chapter 53 (Tool-Using Agents; AIIS-10-053) — planning with tools
- Chapter 54 (Multi-Agent Systems; AIIS-10-054) — multi-agent planning, scheduling
- Chapter 55 (Agent Memory, State, and Governance; AIIS-10-055) — long-horizon memory
- Division 03 (Classical AI) — STRIPS, PDDL, HTN, planning algorithms
- Division 04 (Machine Learning) — RL planning, learned heuristics
- Division 11 (Robotics) — task and motion planning

## References / Further Reading

- Ghallab, M., et al. (2004). *Automated Planning: Theory and Practice*. Elsevier.
- McDermott, D., et al. (1998). "PDDL — The Planning Domain Definition Language." *Yale TR*.
- Sacerdoti, E. D. (1974). "Planning in a Hierarchy of Abstraction Spaces." *Artificial Intelligence*.
- Tate, A. (1977). "Generating Project Networks." *IJCAI*.
- Weld, D. S. (1999). "Recent Advances in AI Planning." *AI Magazine*.
- Hoffmann, J., & Nebel, B. (2001). "The FF Planning System." *JAIR*.
- Helmert, M. (2006). "The Fast Downward Planning System." *JAIR*.
- Bacchus, F., & Kabanza, F. (2000). "Planning for Temporally Extended Goals." *Annals of Mathematics and AI*.
- Fox, M., & Long, D. (2003). "PDDL2.1: An Extension to PDDL for Expressing Temporal Planning Domains." *JAIR*.
- Camacho, A., et al. (2019). "Integrated Task and Motion Planning." *Annual Review of Control*.
- Silver, D., et al. (2017). "Mastering the Game of Go without Human Knowledge." *Nature*.
- Yao, S., et al. (2023). "ReAct: Synergizing Reasoning and Acting in Language Models." *ICLR*.
- Huang, W., et al. (2024). "Understanding the planning of LLM agents: A survey." *arXiv*.

---
id: ai-planning
title: "Automated Planning: From Classical to Learning-Based Approaches"
domain: artificial_intelligence
subdomain: planning
abstract: "A survey of automated planning: classical planning formalisms (STRIPS, PDDL), heuristic search planners, planning under uncertainty, hierarchical and temporal planning, and the emerging intersection of planning and learning."
keywords: ["planning", "PDDL", "STRIPS", "FF", "hierarchical planning", "planning under uncertainty"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Ghallab, M., Nau, D., & Traverso, P. (2004). Automated Planning: Theory and Practice. Morgan Kaufmann."
  - "Fox, M. & Long, D. (2003). PDDL2.1: An Extension to PDDL for Expressing Temporal Planning Domains. JAIR, 20, 61–124."
  - "Hoffmann, J. & Nebel, B. (2001). The FF Planning System. JAIR, 14, 253–302."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/25_ARTIFICIAL_INTELLIGENCE/08_ai_planning.md
document_type: document
last_reviewed: 2026-11-25
---

# Automated Planning

## Classical planning

**Classical planning** assumes a fully observable, deterministic environment with known dynamics. A planning problem consists of:

- An **initial state** (conjunction of atoms).
- A **goal state** (conjunction of atoms).
- A set of **actions**, each defined by preconditions (what must hold) and effects (what becomes true/false).

**STRIPS** (Fikes & Nilsson, 1971) introduced this model; its frame axiom — unchanged fluents persist — resolved the frame problem for deterministic domains. **PDDL** (Planning Domain Definition Language, McDermott et al., 1998) standardized planning problem specifications; PDDL2.1 (Fox & Long, 2003) added time, durations, deadlines, and numeric fluents, enabling temporal and numeric planning. PDDL remains the competition standard (International Planning Competition, IPC).

## Search-based planning

Planning is a search problem with state space given by world states. Early planners used regression (working backward from the goal) — STRIPS's theorem prover approach. The **FF planner** (Hoffmann & Nebel, 2001) introduced **relaxed planning**: ignore delete effects (a delete-relaxation), compute a heuristic `h(s)` = length of a relaxed plan. The relaxed problem is polynomially solvable (by a planning-graph / h_max approach), and the relaxed-plan length is admissible. FF's `h_ff` heuristic — counting actions in a relaxed plan extracted by helpful actions — proved remarkably effective and is still used in modern planners.

Successor planners include:

- **Fast Downward** (Helmert 2006): heuristic search planner framework with LM-cut heuristics, dominant in sequential satisficing planning.
- **LAMA** (Richter & Westphal 2010): portfolio planner combining multiple heuristics, won IPCs.
- **Fast Downward + portfolios**: modern IPC winners typically run many configurations in parallel.
- **SAT/CP-based planning**: bounded-length plans encoded as SAT instances solved by CDCL solvers; strong on some domains but weak on numeric/temporal.
- **Optimal planning**: A*-like search with admissible heuristics (h_max, LM-cut) for optimal plan cost.

## Planning under uncertainty

Real environments are stochastic and partially observable. Formulations include:

- **Conditional planning / conformant planning**: plan that works for all contingencies without sensing.
- **Partially observable planning (POMDP)**: belief-state planning; exact methods scale poorly; approximate solvers (SARSOP, point-based methods) handle moderate sizes.
- **Probabilistic planning (PPDDL/PPDDL extensions)**: actions have probabilistic effects; planners like PROST and PR2 extend classical methods.
- **Replanning and execution**: interleave planning and execution (e.g., FF-Replan, planning with execution feedback); robust to model error at cost of online computation.

## Hierarchical and temporal planning

- **HTN planning** (hierarchical task networks): decompose tasks into subtasks via methods; natural for procedural knowledge and robotics (SHOP, SHOP2). Competes/complements classical planning; used in game AI and workflow automation.
- **Temporal planning**: PDDL2.1+ adds continuous time, durations, deadlines; planners handle scheduling-like constraints (e.g., rover domain in IPC).
- **Numeric fluents**: resource consumption, fuel, money; constraints over real/integer variables via linear arithmetic.

## Learning-based planning

Modern approaches blend learning and planning:

- **Learning heuristics**: neural networks predicting `h(s)` from states (e.g., Deep Learning for heuristic search; LSTM/transformer-based heuristics trained on planner traces). Speeds up search but sacrifices admissibility unless carefully bounded.
- **Learning domain models**: inverse RL and model learning (e.g., learning PDDL operators from demonstrations — "How to Learn PDDL Domains" work by Silver et al.); LLMs increasingly synthesize PDDL domains and plans from natural language.
- **Neural planners**: transformer models trained to output plans directly (e.g., fine-tuned LLMs on PDDL tasks); brittle on out-of-distribution domains but improving.
- **MuZero and learned-model planning**: learn dynamics model + MCTS for planning without known rules — bridges game playing and planning.

## Applications

- **Robotics**: task-and-motion planning (TAMP), manipulation, navigation (ROSPlan, PDDL-based systems).
- **Manufacturing/logistics**: scheduling, job-shop, warehouse automation.
- **Game AI**: GOAP (Goal-Oriented Action Planning) in titles like F.E.A.R.; HTN for behavior trees in AAA games.
- **Software engineering**: automated program repair planning, CI/CD pipeline planning.
- **Scientific workflows**: experiment planning, lab automation.

## Open problems

- Scalability to large, long-horizon problems remains the core bottleneck.
- Learning generalizable heuristics/domain models that transfer across domains is unsolved.
- Explainability and verification of learned plans are active concerns.
- Integrating LLM knowledge with sound planning (using LLMs for decomposition, solvers for commitment) is a current frontier.

## Planning as search and inference

Planning can be viewed as searching through a space of states and actions to reach a goal. The state space may be explicit, as in grid worlds, or implicit, as in continuous robot configurations. Actions may be deterministic, stochastic, or durative. Goals may be simple reachability conditions or complex temporal constraints.

Classical planning assumes a fully observable, deterministic environment with known action models. The planner searches for a sequence of actions that transforms the initial state into a goal state. Algorithms include forward search, backward search, and bidirectional search. Heuristics can guide the search by estimating distance to goal or by solving a relaxed problem.

## Formal planning representations

STRIPS (Stanford Research Institute Problem Solver) represents actions with preconditions and add/delete effects. An action is applicable if its preconditions are satisfied; applying it adds the `add` list and removes the `delete` list. STRIPS is simple and efficient but cannot express conditional effects, disjunction, or numeric constraints.

PDDL (Planning Domain Definition Language) extends STRIPS with more expressive features: types, predicates, numeric fluents, conditional effects, and temporal constructs. PDDL is the standard for planning competitions and supports a wide range of domains. However, more expressive languages can make planning harder.

Hierarchical Task Networks (HTNs) decompose tasks into subtasks. A task can be accomplished by different methods, each with its own preconditions and subtasks. HTNs are useful for complex, structured domains but require careful design to avoid excessive branching.

## Planning algorithms

Forward state-space search expands states by applying actions. It is simple and works well for small domains. Backward search starts from the goal and reasons about which actions could achieve it. Bidirectional search meets in the middle. Heuristic search such as A* can be applied if a good heuristic is available.

Planning graphs provide a relaxed model for heuristic computation. A planning graph ignores delete lists and mutual exclusions, making it admissible but possibly weak. It can estimate the minimum number of actions needed to achieve each fact. This heuristic is often effective for STRIPS domains.

Partial-order planning represents plans as sets of actions with precedence constraints rather than sequences. This allows more flexibility and can be more efficient than total-order planning. However, it can be complex to implement and may produce plans with unnecessary constraints.

## Temporal and continuous planning

Temporal planning extends classical planning with time. Actions may have durations, deadlines, and temporal constraints. PDDL+ represents continuous change using processes and events. This is essential for robotics, scheduling, and manufacturing.

Continuous planning deals with continuous state and action spaces. Configuration spaces, joint angles, and velocities are continuous. Sampling-based planners such as RRT and PRM explore these spaces probabilistically. Optimization-based planners formulate planning as a constrained optimization problem and solve it with numerical methods.

## Learning-based planning

Learning can improve planning by learning heuristics, policies, or action models. A learned heuristic can estimate distance to goal more accurately than a hand-crafted one. A learned policy can directly propose actions, as in deep reinforcement learning. Learning action models can discover transition dynamics from data.

However, learning introduces challenges. The learned model may be inaccurate, leading to poor plans. The policy may not generalize to new situations. Learning requires data, which may be expensive or unavailable. Hybrid approaches combine learning with symbolic planning for robustness.

## Worked example: blocks world

In the blocks world, blocks can be stacked on a table or on other blocks. The goal is to rearrange blocks into a target configuration. A simple planner might use backward search: to achieve `On(A, B)`, it must first clear `A` and `B`, then move `A` onto `B`. This generates a sequence of actions.

A more sophisticated planner might use hierarchical task networks: decompose `On(A, B)` into subtasks `Clear(A)`, `Clear(B)`, and `Move(A, B)`. Each subtask can be further decomposed. This mirrors human reasoning and can be more efficient.

## Comparison of planning approaches

| Approach | Expressiveness | Efficiency | Best use |
|---|---|---|---|
| Forward search | Low-medium | Medium | Small domains |
| Backward search | Low-medium | Medium | Goal-directed planning |
| Partial-order | Medium | High | Flexible plans |
| HTN | High | Medium | Complex domains |
| Temporal | High | Low-medium | Scheduling, robotics |
| Learning-based | Medium-high | Medium | Large state spaces |

## Applications

Planning is used in robotics, scheduling, manufacturing, logistics, and game AI. Robots use planning to manipulate objects and navigate environments. Factories use planning to schedule production. Logistics systems use planning to route vehicles. Game AI uses planning for strategy and tactics.

## Exercises

1. Encode a simple planning problem in STRIPS and solve it with a forward-search planner.
2. Compare forward and backward search for a goal with many possible preconditions.
3. Design a hierarchical task network for a cooking domain.
4. Explain how learning can improve planning heuristics.
5. Discuss the trade-offs between temporal and continuous planning.

## Practical recommendations

Choose the simplest planning representation that meets requirements. Use heuristics to guide search. Consider hierarchical decomposition for complex domains. Integrate learning where it provides measurable benefits. Test for completeness, optimality, and robustness. Document assumptions and limitations. Finally, integrate planning with other AI components rather than treating it as isolated.

## Planning under uncertainty

Classical planning assumes a deterministic, fully observable environment. Real-world planning often involves uncertainty: actions may fail, observations may be noisy, and the environment may change. Probabilistic planning models uncertainty using probability distributions over states and outcomes.

Partially observable Markov decision processes (POMDPs) extend planning to uncertain observations. The agent maintains a belief state—a probability distribution over possible states—and chooses actions to maximize expected utility. POMDPs are powerful but computationally expensive. Approximate methods such as point-based value iteration and Monte Carlo planning are used for large domains.

Robust planning considers worst-case outcomes rather than expected outcomes. This is useful for safety-critical applications where failures are unacceptable. Robust planners seek plans that satisfy constraints under all possible outcomes. However, this can be overly conservative and may fail to find feasible plans.

## Planning with resources and time

Many planning problems involve resources such as time, energy, money, or equipment. Temporal planning models time explicitly: actions have durations, deadlines, and temporal constraints. Resource planning ensures that actions do not exceed available resources.

For example, a manufacturing planner must schedule production tasks on machines with limited capacity. Each task has a duration, a deadline, and a resource requirement. The planner must find a schedule that satisfies all constraints. This is a constraint satisfaction problem combined with planning.

Temporal planning languages such as PDDL+ support continuous change and events. This is essential for robotics and process control. However, temporal reasoning is complex and can be computationally expensive.

## Planning and learning

Learning can improve planning in several ways. It can learn heuristics that estimate distance to goal more accurately than hand-crafted ones. It can learn policies that directly propose actions, as in deep reinforcement learning. It can learn action models from data, discovering transition dynamics.

However, learning introduces challenges. The learned model may be inaccurate, leading to poor plans. The policy may not generalize to new situations. Learning requires data, which may be expensive or unavailable. Hybrid approaches combine learning with symbolic planning for robustness.

## Case studies

In robotics, planning is used for manipulation, navigation, and task planning. A robot may use hierarchical planning to decompose a task into subtasks, such as "pick up object" and "place object." Each subtask may be further decomposed into primitive actions. Learning can improve motion planning by learning from experience.

In manufacturing, planning is used for production scheduling, resource allocation, and supply chain optimization. A planner may schedule production tasks on machines with limited capacity, considering deadlines, material availability, and maintenance windows. This is a complex optimization problem.

In game AI, planning is used for strategy and tactics. A game agent may use hierarchical planning to decompose a strategy into subtasks, such as "build economy" and "attack enemy." Each subtask may be further decomposed into primitive actions. Learning can improve planning by learning from self-play.

## Exercises: advanced planning problems

1. Design a probabilistic planner for a robot that may fail to grasp an object.
2. Compare robust and expected-utility planning for a safety-critical application.
3. Implement a temporal planner for a simple scheduling problem.
4. Explain how learning can improve planning heuristics and policies.
5. Discuss the trade-offs between classical, temporal, and continuous planning.

## Practical recommendations

Choose the simplest planning representation that meets requirements. Use heuristics to guide search. Consider hierarchical decomposition for complex domains. Integrate learning where it provides measurable benefits. Test for completeness, optimality, and robustness. Document assumptions and limitations. Finally, integrate planning with other AI components rather than treating it as isolated.

A useful test is to ask whether the planner can handle uncertainty and change. If it cannot, consider probabilistic or robust methods. If it cannot scale, consider hierarchical decomposition or learning. If it cannot explain failures, improve logging and validation. Planning is ultimately about building systems that are not only accurate but also reliable and maintainable.

## References within the treatise



Ghallab, Nau & Traverso (2004); Fox & Long (2003); Hoffmann & Nebel (2001); Helmert (2006); Richter & Westphal (2010); Bacchus & Kautz (2010) for planning as SAT.

## Formal semantics: why the frame problem mattered

In the situation calculus (McCarthy & Hayes, 1969), the state after action `a` is `do(a, s)`, and fluents change only through `Result`. Naively, specifying that a fluent is unchanged after an action requires a universal axiom per fluent per action — the **frame problem**: O(actions × fluents) axioms. STRIPS resolved this representationally by making persistence the *default*: an action's `add` and `delete` lists are the *complete* specification of change; every fluent not mentioned persists. This closed-world persistence assumption is what makes STRIPS planning problems finite-state and searchable — but it is also why STRIPS cannot express "this action might or might not break the glass" or "moving may fail." The theoretical price is completeness only within the deterministic, fully observable fragment; probabilistic and conformant extensions (PPDDL, conformant planning) reintroduce the frame problem and solve it with disjunctive state representations or belief states.

The delete-relaxation deserves a precise statement. Given a planning problem `Π = ⟨I, G, A⟩`, the **relaxed problem** `Π⁺` removes all `del` effects from every operator. Any plan for `Π` is also a plan for `Π⁺` (relaxation is monotone: fewer constraints), so `h_max(s) =` optimal relaxed-plan length is an **admissible** heuristic for optimal planning. Relaxed plans are found efficiently by computing a **planning graph**: layers of propositions and actions where mutual exclusion and deletes are ignored; the level at which a proposition first appears bounds its earliest achievement. The catch: relaxed plans can be *wildly* optimistic (a relaxed plan may "stack" blocks without ever clearing them), so `h_ff` trades admissibility for guidance — it extracts the count of actions in a *relaxed plan*, not the optimal relaxed length, and in satisficing search that is fine.

## Search algorithms in detail

Best-first search over states with `f(s) = g(s) + h(s)` dominates modern satisficing planning. Fast Downward (Helmert, 2006) introduced the now-standard architecture: translate PDDL to a finite-domain SAS+ representation, compute heuristics like **LM-cut** (a landmark-cut-based admissible heuristic — Landmarks & Cut, Helmert & Domshlak 2009) and **merge-and-shrink**, then run greedy best-first or weighted A*. LM-cut identifies *landmarks* — facts that must be true in every plan to the goal — and computes admissible costs by solving a hitting-set/linear-programming relaxation over landmark achievers. It substantially outperformed `h_ff` on optimal planning benchmarks while remaining fast enough for IPC domains.

Partial-order planning (POP; e.g., UCPOP, SNLP) plans at the level of action *orderings* rather than sequences: actions become plan steps linked by causal and precedence links, allowing least-commitment decisions to be postponed. POP often finds shorter plans than state-space search on domains with commutative actions (e.g., blocks world, logistics), at the cost of complex plan-space search bookkeeping. Modern planners hybridize: some extract a sequential plan from a partial-order plan, others interleave both.

Portfolio planning is the empirical winner: the International Planning Competition is won not by a single algorithm but by systems that run dozens of configurations (different heuristics, search strategies, time slices) in parallel and return the first solution. This "portfolio effect" is robust because no heuristic dominates across all domain topologies — a result documented repeatedly in IPC results since the mid-2000s.

## PDDL worked example

Consider a minimal logistics domain in PDDL:

```lisp
(:action load-truck
  :parameters (?t - truck ?p - package ?l - location)
  :precondition (and (at ?t ?l) (at ?p ?l))
  :effect (and (not (at ?p ?l)) (in ?p ?t)))
(:action drive
  :parameters (?t - truck ?from ?to - location)
  :precondition (at ?t ?from)
  :effect (and (not (at ?t ?from)) (at ?t ?to)))
```

A goal `G = (and (at package1 locB))` triggers backward heuristic computation: to achieve `(at package1 locB)`, some action must add it — `unload-truck` — whose preconditions (`(in package1 ?t)`, `(at ?t locB)`) become new subgoals. Chaining these subgoal regressions yields the relaxed plan: `load → drive → drive → unload`, length 4. A real planner then searches states applying grounded actions whose preconditions hold, pruning via `h_ff ≈ 4` at the root. The example also shows a subtlety: actions are *lifted* (schema-level, with variables) and only grounded during search — lifting is what makes PDDL models compact, but it means the effective branching factor can be large (every truck × package × location combination).

## Exercises (continued)

1. For the logistics example above, write the PDDL for `unload-truck` and state its delete list; explain why the delete list is essential for correctness (what false goal could a planner satisfy without it?).
2. Prove that the delete-relaxation heuristic `h_max` is admissible but not necessarily consistent; give a small domain where `h_max` decreases along a path.
3. Compare chronological best-first with greedy best-first on a domain where `h` is informative but `g` matters (e.g., cost-optimal vs. satisficing). When does weighted A* (`f = g + w·h`) risk unbounded suboptimality?
4. Describe how LM-cut differs from `h_ff` in (a) admissibility, (b) computation cost, and (c) typical informedness on IPC sequential-optimal domains.
5. Sketch a hybrid planner that uses an LLM to propose a PDDL domain from natural language and Fast Downward to solve it; identify the failure modes (wrong predicates, missing types) and how validation could catch them.

## Further reading

- Ghallab, Nau & Traverso (2004), *Automated Planning: Theory and Practice* — the definitive textbook.
- Helmert (2006), "The Fast Downward Planning System"; Helmert & Domshlak (2009), "Landmarks, Critical Paths and Abstractions" (JAIR).
- Fox & Long (2003) for PDDL2.1 temporal extensions; Haslum et al., *Introduction to the Planning Domain Definition Language* (ICAPS text).
- Bacchus & Kautz (2010) for planning-as-SAT encoding; Sanner (2011) for PPDDL probabilistic planning.

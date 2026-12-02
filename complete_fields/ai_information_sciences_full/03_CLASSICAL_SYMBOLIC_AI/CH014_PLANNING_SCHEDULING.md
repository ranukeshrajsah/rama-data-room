---
domain_id: AIIS-03-014
title: Planning and Scheduling — Classical, Hierarchical, Temporal, and Probabilistic Approaches
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div01-03
keywords: [planning, STRIPS, partial-order planning, HTN, temporal planning, resource-constrained scheduling, probabilistic planning, PDDL, plan execution]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/03_CLASSICAL_SYMBOLIC_AI/CH014_PLANNING_SCHEDULING.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Planning and Scheduling

## Abstract

Planning is goal-directed reasoning about action sequences: given a current state and desired goals, find a sequence of actions achieving them. This chapter covers classical planning (STRIPS and its descendants), the search-based vs. logic-based approaches, hierarchical task network (HTN) planning, partial-order and temporal planning, resource-constrained scheduling, and probabilistic planning under uncertainty. We formalize the planning problem, analyze its computational complexity (PSPACE-complete for optimal planning), and survey modern approaches — including the integration of learned models and LLM-based planners — while maintaining the symbolic foundations that provide guarantees classical statistical methods lack.

## Keywords

planning, STRIPS, PDDL, partial-order planning, HTN planning, temporal planning, resource-constrained scheduling, probabilistic planning, plan execution, hierarchical planning

## 1. The Planning Problem [ESTABLISHED]

**Classical planning** assumes: fully observable deterministic environment, known initial state, known action effects, explicit goal conditions.

**Formal definition**: a planning problem is a tuple Σ = ⟨S, s_0, A, G⟩ where:

- S = set of states (typically factored: sets of atomic facts).
- s_0 ∈ S = initial state.
- A = set of grounded actions, each with preconditions (facts required) and effects (facts added/deleted).
- G ⊆ S or set of goal facts.

A **plan** is a sequence π = ⟨a_1,…,a_n⟩ such that executing actions in order from s_0 reaches a state satisfying G.

**Factored representation**: states are sets of facts (e.g., `at(robot, kitchen)`, `has(robot, key)`); actions modify facts — enabling compact representation of huge state spaces.

## 2. STRIPS: The Foundational Formalism [ESTABLISHED]

**STRIPS** (Stanford Research Institute Problem Solver, Fikes & Nilsson, 1971): the first practical planning language.

**Action schema**: `ActionName(preconditions, add-effects, delete-effects)` — e.g.,

```
Pickup(x):
  pre: At(x) ∧ GripperEmpty ∧ ¬Holding(x)
  add: Holding(x)
  del: GripperEmpty
```

**Semantics**: an action is applicable if preconditions hold; applying it adds add-effects and deletes delete-effects.

**Progression vs. regression**: forward search applies actions from s_0 (progression); backward search works from goals (regression) — the basis of means-ends analysis and Graphplan.

## 3. Planning as Search: Approaches and Complexity

[ESTABLISHED] Classical planning is **PSPACE-complete** (Sussman, 1973; Bylander, 1994) — significantly harder than NP-complete problems; optimal planning is EXPTIME-hard in some formulations. This explains why general-purpose planners struggle at scale and why domain-specific or approximate methods dominate practice.

**Search-based approaches**:

- **Progression search**: forward state-space search (BFS/A*) — suffers state-space explosion.
- **Regression search**: backward from goals — focuses on relevant actions; basis of STRIPS-based planners like Graphplan.
- **Plan-space search**: search over partial plans rather than states — avoids committing to action order prematurely.

**Graphplan** (Blum & Furst, 1997): builds a planning graph level-by-level (facts and actions alternating), extracting plans via backward search — polynomial graph construction but exponential extraction; handles delete-relaxation (ignoring deletions) for efficient heuristics.

**Heuristics for planning**: delete-relaxation heuristics (ignore delete effects → admissible h+), pattern databases, learned heuristics — the planning analogue of A*'s informed search (Chapter 11).

## 4. Hierarchical Task Network (HTN) Planning [ESTABLISHED]

[ESTABLISHED] HTN planning decomposes high-level tasks into subtasks via **methods** — recipes encoding how to accomplish abstract goals.

**Structure**:

- **Tasks**: high-level goals ("make dinner") or primitive actions.
- **Methods**: task → subtasks with ordering and preconditions — e.g., "make dinner" → [gather ingredients, cook, serve].
- **Operators**: primitive actions at the leaves.

**Planning process**: decompose tasks top-down until primitive actions remain; handle failures by backtracking or alternative methods.

**Advantages**: leverages domain knowledge hierarchically; produces plans at appropriate abstraction levels; scales better than flat planning for complex domains. **Limitations**: requires method library construction (knowledge acquisition again); less flexible than generative planners for novel situations.

**Systems**: SHOP, UMCP, NOAH (the original 1970s HTN planner).

## 5. Partial-Order and Temporal Planning [ESTABLISHED]

**Partial-order planning**: instead of totally ordering actions, maintain a partial order (precedence constraints) — allows more flexibility and avoids premature commitment.

- **SNLP** (Systematic Nonlinear Planning): adds steps and ordering constraints incrementally.
- **UCPOP**: least-commitment planning — delay decisions until necessary.

**Temporal planning**: actions have **durations**, **temporal constraints** (before, during, after), and **continuous effects** — required for real-world scheduling where actions take time.

- **PDDL+** / **Temporal PDDL**: extensions of PDDL with durative actions, timed initial literals, continuous numeric fluents.
- **Timeline-based planning**: state variables evolve over timelines with constraints — alternative to action-centered view (SpaceX/NASA use cases).
- **Numeric planning**: PDDL-levels with numeric fluents (fuel, temperature) — required for resource-aware planning.

## 6. Resource-Constrained Scheduling [ESTABLISHED]

[ESTABLISHED] Real planning involves **resources**: machines, personnel, time windows, materials. Scheduling allocates tasks to resources over time.

**Problem classes**:

- **Job-shop scheduling**: jobs with operation sequences on machines — NP-hard.
- **Flow-shop**: fixed operation order across machines.
- **RCPSP** (Resource-Constrained Project Scheduling): tasks with durations, precedences, renewable resources — NP-hard.
- **Vehicle routing**: assign routes to vehicles under capacity/time constraints — NP-hard.

**Approaches**: constraint programming (Chapter 15 territory), mixed-integer programming, metaheuristics (genetic algorithms, simulated annealing, large neighborhood search), and specialized solvers (CP Optimizer, Gurobi). Optimal scheduling is generally intractlicable; practical systems use approximation and anytime algorithms.

## 7. Probabilistic and Contingent Planning [ESTABLISHED]

**Problem**: classical planning assumes deterministic outcomes; real actions have **uncertainty** — stochastic effects, partial observability, exogenous events.

**Formalisms**:

- **MDPs** (Chapter 8): fully observable stochastic domains — solved by dynamic programming, RL.
- **POMDPs** (Chapter 2): partially observable — belief-state planning.
- **PPDL** (probabilistic PDDL): actions have probabilistic effects; planning maximizes success probability or expected reward.
- **Contingent planning**: plans include **contingencies** (if-then branches) for observable uncertainty — e.g., "if package is fragile, use extra padding."
- **Probabilistic STRIPS**: actions have probabilistic add/delete effects.

[ESTABLISHED] Probabilistic planning is computationally harder than classical (EXPTIME-complete for POMDPs); practical systems use approximations, sampling, and point-based methods.

## 8. Plan Execution and Replanning [ESTABLISHED]

**Execution**: plans must be executed in uncertain environments where reality deviates from the model.

- **Plan monitoring**: track which plan steps are applicable/completed; detect failures.
- **Replanning**: when execution fails or the world changes, replan from current state — the "plan-execute-monitor" loop.
- **Continual planning**: integrate planning and execution temporally — plan while executing, replan as needed (used in robotics).
- **Execution as policy**: compile plans into reactive policies for robustness — trading optimality for reliability.

[ESTABLISHED] The plan-execute-replan cycle is the standard architecture for autonomous agents (agents division develops this).

## 9. Modern Approaches: Learning and LLMs [EMERGING]

**Learned planning components**:

- **Learned heuristics**: neural networks predicting plan distance or action relevance — accelerating classical search.
- **Neural planners**: sequence models generating plans directly — fast but lack guarantees.
- **World models**: learned dynamics models enabling model-predictive control (MPC) — plan by simulating learned model.

**LLM-based planning** [EMERGING]:

- LLMs generate plans in natural language or PDDL; translate to executable form.
- Chain-of-thought prompting as implicit planning; tree-of-thoughts explores alternatives.
- LLMs + classical planners: LLM proposes high-level plan, classical planner refines — hybrid neuro-symbolic (Chapter 15).
- Tool-use agents interleave planning and execution — the modern synthesis of classical planning with learned reasoning.

[EMERGING] Whether LLM "planning" constitutes genuine planning (explicit search over action sequences) or sophisticated pattern completion remains contested (philosophy division; frontiers division).

## 10. PDDL and the International Planning Competition [ESTABLISHED]

**PDDL** (Planning Domain Definition Language, 1998): the standard language for specifying planning problems — separates domain (action schemas, predicates) from problem (initial state, goals).

**IPC** (International Planning Competition): biennial competition since 1998 benchmarking domain-independent planners — drove major advances: FF, Fast Downward, LPG, LAMA, FF-X.

**PDDL levels**: STRIPS → ADL (conditional effects, disjunctive preconditions, quantified goals) → PDDL2.1 (numeric fluents, durative actions) → PDDL+ (continuous dynamics, exogenous events) — increasingly expressive formalisms.

[ESTABLISHED] IPC results showed: domain-independent planners can solve diverse problems but struggle with scale; domain-specific knowledge (control rules, heuristics) dramatically improves performance — foreshadowing the neuro-symbolic lesson that pure generality has limits.

## 11. Plan Quality and Optimization [ESTABLISHED]

Planning isn't just finding *a* plan — it's finding a *good* plan:

- **Plan length**: number of actions — primary metric in IPC.
- **Makespan**: total time including durations.
- **Cost**: numeric action costs (fuel, energy, money).
- **Robustness**: probability of success under uncertainty.
- **Plan quality vs. planning time**: anytime algorithms trade off — find good-enough plans quickly.

**Optimal planning** is much harder than satisficing planning (EXPTIME vs. PSPACE-complete); practical systems are mostly satisficing with quality heuristics.

## 12. Multi-Agent and Distributed Planning [ESTABLISHED]

**Cooperative planning**: multiple agents plan jointly — distributed task allocation, coalition formation. Approaches: centralized planning with distributed execution, decentralized planning with coordination protocols.

**Adversarial planning**: agents with conflicting goals — game-theoretic planning (Chapter 11's adversarial search; multi-agent systems division).

**Challenges**: communication constraints, partial observability of other agents' plans, scalability with agent count — active research area.

## 13. Domain-Independent vs. Domain-Specific Planning [ESTABLISHED]

[ESTABLISHED] The planning field oscillates between two poles:

- **Domain-independent planners**: general-purpose algorithms (FF, Fast Downward, LPG) solving any PDDL problem — flexible but struggle with scale and domain quirks.
- **Domain-specific planners**: customized for particular domains (manufacturing scheduling, spacecraft operations, game AI) — fast and effective but require expertise per domain.

The practical answer is **hybrid**: domain-independent core + domain-specific control knowledge (control rules, heuristics, macro-operators). This mirrors the expert-systems lesson (Chapter 13): pure generality hits walls; pure specificity doesn't transfer.

## 14. Planning Under Partial Observability [ESTABLISHED/EMERGING]

**POMDP planning** (Chapter 2 formalizes): agent doesn't observe full state — must maintain belief state and plan under uncertainty. Algorithms: point-based value iteration, Monte Carlo tree search over belief space, online POMDP solving.

**Contingent planning**: plans include observation branches — "if sensor shows X, do A; else do B." More tractable than full POMDP but assumes observations suffice for decisions.

[EMERGING] Deep RL approaches learn policies for POMDPs implicitly (recurrent networks as belief approximators) — often outperforming classical POMDP solvers on complex domains but without guarantees.

## 15. Planning Domains and Benchmark Problems [ESTABLISHED]

Classic planning benchmarks that drove research:

- **Blocksworld**: stack blocks — the "hello world" of planning; simple but exposes combinatorial explosion.
- **Logistics/Transport**: move packages between locations — tests hierarchical decomposition.
- **Satellite/rovers**: space mission planning — real-world inspiration (NASA missions used automated planners).
- **Depots, Driverlog, Zenotravel**: IPC standard domains — increasingly complex versions of logistics.
- **Floor-tile, No-mystery**: puzzle-like domains testing specific reasoning.

**Real-world deployments**: NASA's Remote Agent (Deep Space 1, 1999) — first autonomous spacecraft planner; Mars rovers use planning; manufacturing scheduling; video game AI (F.E.A.R., Halo used HTN planning).

## 16. Plan Representation and Plan Space [ESTABLISHED]

Plans can be represented at multiple levels:

- **Sequential plans**: totally ordered action lists — simplest, most restrictive.
- **Partial-order plans**: actions with precedence constraints — more flexible, enable least-commitment planning.
- **Hierarchical plans**: task decompositions with abstract tasks — compact, human-readable.
- **Contingent plans**: include observation branches — handle uncertainty.
- **Policy graphs**: finite-state controllers — compact representation of contingent behavior.

The choice affects search space size, expressiveness, and execution flexibility — a key design decision in planning systems.

## 17. Planning vs. Scheduling vs. Control: Distinctions [ESTABLISHED]

Related but distinct problems:

- **Planning**: find action sequence achieving goals — high-level reasoning about what to do.
- **Scheduling**: allocate tasks/resources over time — temporal optimization with constraints.
- **Control**: real-time feedback to maintain desired state — low-level execution (PID controllers, MPC).

[ESTABLISHED] The hierarchy: planning decides *what* to do, scheduling decides *when/where* with resources, control executes *how* precisely. Real systems integrate all three — task planning generates goals, scheduling allocates resources, control executes motions.

## 18. Planning in Robotics and Autonomous Systems [ESTABLISHED/EMERGING]

[ESTABLISHED] Robot planning stacks:

- **Task planning**: high-level goals → action sequences (PDDL planners).
- **Motion planning**: geometric path finding — RRT, PRM, trajectory optimization.
- **Manipulation planning**: grasp selection, arm trajectories — sampling-based + optimization.
- **Task and motion planning (TAMP)**: integrate task and motion levels — the current research frontier.

[EMERGING] Learning-based planning: neural networks for grasping, manipulation, navigation — end-to-end learned policies vs. classical planners; often faster but less reliable; hybrid approaches combine both.

## 19. Planning Algorithms: Detailed Comparison [ESTABLISHED]

Key planning algorithms and their characteristics:

| Algorithm | Approach | Strengths | Weaknesses |
|-----------|----------|-----------|------------|
| Graphplan | Planning graph + extraction | Polynomial graph, good heuristics | Exponential extraction |
| FF | Relaxed-plan heuristic + helpful actions | Fast, robust | Incomplete for some domains |
| Fast Downward | Heuristic search (A*) | Optimal, well-engineered | Memory intensive |
| LPG | Enforced hill-climbing + plan-space | Good plan quality | Complex implementation |
| LAMA | Portfolio of heuristics | Strong IPC performance | Heuristic tuning needed |
| HTN (SHOP) | Hierarchical decomposition | Domain knowledge, abstraction | Requires method library |
| SAT-based | Encode as SAT | Leverages SAT solvers | Scaling limits |

[ESTABLISHED] No single planner dominates; portfolio approaches (LAMA) combine multiple strategies — the same lesson as ensemble methods in ML.

## 20. Planning Under Uncertainty: Detailed Approaches [ESTABLISHED]

- **MDP planning**: full observability, stochastic outcomes — value iteration, policy iteration; solved optimally but state space explodes.
- **POMDP planning**: partial observability — belief-state MDP; point-based methods, SARSOP, DESPOT.
- **Contingent planning**: observation-based contingencies — conformant/conditional planning; more tractable than POMDP.
- **Probabilistic planning**: maximize success probability or expected reward — PPDDL, probabilistic STRIPS.
- **Robust planning**: plans valid under worst-case uncertainty — minimax approaches.

[ESTABLISHED] Uncertainty multiplies complexity: classical planning is PSPACE-complete; POMDP planning is undecidable in general (for infinite horizons with arbitrary precision) — approximation is essential.

## 21. Planning in Specific Domains [ESTABLISHED]

Real-world planning applications:

- **Space missions**: NASA's Remote Agent (Deep Space 1, 1999) — first autonomous spacecraft planner; Mars rovers use planning for daily operations.
- **Manufacturing**: production scheduling, job-shop optimization — CP and metaheuristics dominate.
- **Logistics**: vehicle routing, warehouse management — large-scale optimization.
- **Video games**: F.E.A.R., Halo, strategy games — HTN and behavior trees for NPC planning.
- **Robotics**: task and motion planning — manipulation, navigation, human-robot interaction.
- **Personal assistants**: calendar scheduling, travel planning — LLM-based planning emerging.

[ESTABLISHED] Planning is one of AI's most mature subfields — decades of research have produced robust, deployable systems for structured domains.

## 22. The Planning-Execution Gap [ESTABLISHED/CONTESTED]

[ESTABLISHED] The gap between planned and executed behavior:

- **Model mismatch**: plans assume perfect models; reality deviates — execution failures.
- **Partial observability**: plans assume full knowledge; reality is uncertain — replanning needed.
- **Resource constraints**: plans assume unlimited resources; reality is bounded — dynamic replanning.
- **Adversarial environments**: plans assume cooperation; reality may be adversarial — robust planning needed.

[ESTABLISHED] The plan-execute-replan loop handles this — but the frequency of replanning reveals plan quality; better plans need less replanning.

## 23. Planning Representations and Languages [ESTABLISHED]

How plans are represented:

- **Sequential plans**: totally ordered action lists — simple, most restrictive; easy to execute but brittle to perturbations.
- **Partial-order plans**: actions with precedence constraints — flexible, enable least-commitment planning; better for execution with contingencies.
- **Hierarchical plans**: task decompositions with abstract tasks — compact, human-readable; enable domain knowledge incorporation.
- **Contingent plans**: include observation branches — handle uncertainty; more expressive but harder to construct.
- **Policy graphs**: finite-state controllers — compact representation of contingent behavior; used in POMDP planning.

[ESTABLISHED] The choice affects search space size, expressiveness, execution flexibility, and human interpretability — a key design decision in planning systems.

## 24. Planning Complexity: A Detailed Analysis [ESTABLISHED]

Computational complexity of planning variants:

- **Classical (STRIPS) planning**: PSPACE-complete — significantly harder than NP-complete.
- **Optimal planning**: EXPTIME-hard in some formulations — finding the best plan is harder than finding any plan.
- **Partial-order planning**: similar complexity but different constants — flexibility vs. commitment tradeoff.
- **Temporal planning**: adds continuous time — often undecidable for arbitrary durations.
- **Probabilistic planning**: EXPTIME-complete for POMDPs — uncertainty multiplies complexity.
- **Hierarchical planning**: depends on method library — can be tractable with good decomposition.

[ESTABLISHED] These bounds explain why general-purpose planners struggle at scale — domain-specific knowledge and approximation are essential for practical systems.

## 25. Conclusion / Synthesis

Planning formalizes goal-directed action: classical planning (STRIPS) provides the foundation; search-based and regression approaches navigate the state space; HTN adds hierarchy; temporal and numeric extensions handle real-world constraints; probabilistic planning addresses uncertainty; execution handles the plan-reality gap. The field's central tension is expressiveness vs. tractability: rich formalisms (PDDL+, probabilistic, contingent) are computationally hard; practical systems approximate, specialize, or learn. Modern planning increasingly hybridizes: classical guarantees where possible, learned components where necessary, LLMs for high-level decomposition — the neuro-symbolic synthesis of Chapter 15 applied to action.

## Cross-References

- Chapter 11 (Problem Solving and Search; AIIS-03-011) — planning as informed search; heuristic design.
- Chapter 12 (Logic-Based AI; AIIS-03-012) — situation calculus, PDDL as applied logic.
- Chapter 13 (Rule-Based Systems; AIIS-03-013) — rule-based planning and expert-system planners.
- Chapter 15 (Hybrid Neuro-Symbolic AI; AIIS-03-015) — learned planners, LLM-augmented planning.
- Autonomous agents division — plan-execute-monitor architectures; multi-agent planning.
- Robotics division — motion planning, task planning, MPC.

## References / Further Reading

- Russell, S., & Norvig, P. (2021). *AIMA* (4th ed.), Ch. 11–12.
- Fikes, R. E., & Nilsson, N. J. (1971). "STRIPS: A new approach to the application of theorem proving to problem solving." *Artificial Intelligence*, 2(3–4), 189–208.
- Ghallab, M., Nau, D., & Traverso, P. (2004). *Automated Planning: Theory and Practice*. Elsevier.
- Weld, D. S. (1999). "Recent advances in AI planning." *AI Magazine*, 20(2), 93–113.
- Blum, A. L., & Furst, M. L. (1997). "Fast planning through planning graph analysis." *Artificial Intelligence*, 90(1–2), 281–300.
- Bacchus, F., & Kabanza, F. (2000). "Planning for temporally extended goals." *Annals of Mathematics and AI*, 30, 85–134.
- Hoffmann, J., & Nebel, B. (2001). "The FF planning system." *AI Magazine*, 22(3), 57–62.
- Haslum, P., et al. (2019). *An Introduction to the Planning Domain Definition Language*. Morgan & Claypool.
- Kambhampati, S. (2007). "Model-lite planning for the web age masses." *AAAI*.
- Silver, D., et al. (2022). "Mastering the game of Go with deep neural networks and tree search" — AlphaGo planning components.

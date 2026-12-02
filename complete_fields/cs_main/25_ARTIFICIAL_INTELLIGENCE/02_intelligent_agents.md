---
id: intelligent-agents
title: "Intelligent Agents: Architectures, Environments, and Autonomy"
domain: artificial_intelligence
subdomain: agents
abstract: "A treatise on intelligent agents as the central abstraction of AI: agent architectures (reactive, deliberative, hybrid), agent environments, rationality, utility, communication, and multi-agent systems."
keywords: ["agents", "reactive architectures", "BDI", "rationality", "multi-agent systems", "autonomy"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.1"
sources:
  - "Russell, S. & Norvig, P. (2021). Artificial Intelligence: A Modern Approach, 4th ed. Pearson."
  - "Wooldridge, M. (2009). An Introduction to MultiAgent Systems, 2nd ed. Wiley."
  - "Brooks, R. A. (1991). Intelligence without representation. Artificial Intelligence, 47(1–3), 139–159."
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/25_ARTIFICIAL_INTELLIGENCE/02_intelligent_agents.md
document_type: document
last_reviewed: 2026-11-24
---

# Intelligent Agents

## The agent abstraction

An **agent** is anything that perceives its environment through sensors and acts upon it through actuators. Russell and Norvig define rational behavior as acting so as to maximize expected performance measured by a **performance measure** — an external, task-relative criterion, not a vague notion of intelligence. This definition deliberately avoids requiring human-like cognition: thermostats, chess programs, and large language model agents all fit the framework, differing in perception, actuation, and sophistication of the agent function.

A **task environment** is characterized by properties such as observability (fully vs. partially observable), determinism, episodicity, dynamism, continuity of state space/action space, agent count, and knowledge level. These properties determine which architectures are viable: fully observable, deterministic, episodic, discrete environments suit search; partially observable, stochastic, dynamic ones demand probabilistic state tracking (e.g., POMDPs).

## Agent architectures

### Simple reflex and model-based reflex agents

A **simple reflex agent** selects actions by a fixed mapping from percepts to actions. It cannot handle environments where the same percept requires different responses depending on history — it has no memory. **Model-based reflex agents** maintain internal state, updated by a model of how the world evolves and how actions affect it, enabling them to handle partially observable environments to a limited extent.

### Goal-based and utility-based agents

**Goal-based agents** reason about desired future states and search for action sequences achieving them. **Utility-based agents** optimize a quantitative measure over states, handling trade-offs among competing goals (e.g., speed vs. safety) and uncertainty through expected utility. Utility theory connects agent design to decision theory and expected-utility maximization under risk.

### Learning agents

**Learning agents** improve through experience, separating a performance element (the acting component), a critic (evaluating performance), a learning element (modifying the agent), and a problem generator (exploring). Modern deep RL systems instantiate this loop end-to-end: a policy is trained to maximize a scalar reward, which functions as the utility measure.

### Deliberative (BDI) architectures

A second tradition, prominent in multi-agent systems, models practical reasoning as **Beliefs–Desires–Intentions (BDI)**: beliefs represent the agent's model of the world; desires are possible goals; intentions are committed plans. The agent deliberates about what to want, then means-ends reasons about how to achieve committed intentions. BDI systems (e.g., PRS/PRS-like architectures, and modern frameworks such as Jadex) remain influential in robotics and simulation because they provide predictable, explainable commitment structures. Criticisms note that hand-built models are expensive to engineer and brittle in open environments.

### Hybrid and subsumption architectures

Rodney Brooks's **subsumption architecture** (1986) rejected centralized symbolic planning, arguing intelligence emerges from layered, parallel reactive behaviors tightly coupled to sensors and actuators. Real robots (e.g., the Genghis and Allen legged robots) demonstrated robust locomotion without explicit world models. Modern practice is hybrid: fast reactive layers handle immediate control while slower deliberative or learned layers handle goals, a pattern visible in hierarchical RL and in contemporary robot stacks.

### LLM-based agents

Large language models instantiated as agents use natural-language reasoning over tool calls (function calling), retrieval, and environment feedback. They blur the architecture taxonomy: the LLM acts as both model-based reasoner and policy generator, while external scaffolding (replanners, verifiers, memory stores) supplies persistence and reliability. Their failures — infinite loops, hallucinated tool use, goal drift — illustrate that autonomy without robust evaluation infrastructure remains fragile.

## Rationality, performance measures, and specification

The performance measure must be supplied by the designer; agents optimize exactly what they are measured on (Goodhart dynamics apply to agents too). Omitting side constraints in the measure can produce degenerate behavior — e.g., a cleaning robot maximizing cleaned area might push dirt under furniture. Agent design therefore includes careful environment specification, which is why many AI safety concerns reduce to problems of reward and environment specification.

## Multi-agent systems

When multiple agents share an environment, game-theoretic structure appears. Interaction may be cooperative, competitive, or mixed. Key results and tools include:

- **Nash equilibrium** as the canonical solution concept for strategic interaction (von Neumann & Morgenstern, 1944; Nash, 1950).
- **Mechanism design**: engineering environments (auction rules, voting protocols) so that strategic behavior yields desired outcomes.
- **Communication**: agents may need to share beliefs, negotiate, or coordinate; speech-act theory (Searle) and modern LLM-based negotiation protocols operationalize this.
- **Scaling**: centralized training with decentralized execution (CTDE) in multi-agent RL, and population-based training, address non-stationarity when other agents are also learning.

## Agent evaluation

Agents are evaluated in three broad regimes: task benchmarks (ALFWorld, WebArena, SWE-bench for software agents; OSWorld for computer use), simulation environments (Magent, Melting Pot for social dilemmas), and real-world deployment. Benchmarks measure task completion under fixed scaffolding; claims about autonomous capability must specify the scaffolding, because scaffolding — memory, tools, retry logic — frequently contributes more to observed performance than the base model.

## Mathematical foundations of agency

An agent can be formalized as a tuple

`A = (P, A, S, T, R, π, γ)`,

where `P` is the set of percepts or observations, `A` the action space, `S` the environment state space, `T(s' | s, a)` the transition model, `R(s, a)` an immediate reward or cost, `π` a policy mapping histories or states to actions, and `γ ∈ [0, 1)` a discount factor. This tuple is deliberately broader than a program: the agent need not know `T` or `R`, and it may act under partial observability.

In a fully observable Markov decision process, the objective is to maximize expected discounted return

`G_t = E[ Σ_{k=0}^∞ γ^k R(s_{t+k+1}, a_{t+k}) | s_t, π ]`.

The value of a state under policy `π` satisfies Bellman's equation

`V^π(s) = Σ_a π(a|s) [ R(s,a) + γ Σ_{s'} T(s'|s,a) V^π(s') ]`.

A utility-based agent instead chooses actions by comparing expected utility rather than only reward. If outcomes are uncertain, the decision rule is

`a* = argmax_a Σ_o P(o|a) U(o)`,

where `U` may encode preferences over states, costs, risks, and secondary objectives. Rationality in the AI-agent sense means selecting an action that is expected to perform well given the agent's information, not possessing omniscience or human-like consciousness.

## Agent loop and pseudocode

Most practical agents share a control loop:

```text
function AGENT-LOOP:
    state ← initial internal state
    while true:
        percept ← read sensors or user input
        state ← incorporate percept into beliefs or memory
        if time to deliberate:
            goal ← update goals from state and preferences
            plan ← search or optimize for goal
        action ← select action from policy, plan, or reflex
        execute action in environment
        state ← update internal model with predicted effects
```

The important design choice is where computation happens. A purely reactive agent maps percepts directly to actions and is fast but may repeat mistakes. A deliberative agent plans over an explicit model but can be too slow or brittle. A hybrid agent uses fast reflexes for routine situations and invokes planning only when novelty, risk, or opportunity justifies the cost.

For a partially observable environment, the agent maintains a belief state `b(s)` rather than assuming it knows the true state. If `P(o | s', a)` is the observation model, a Bayesian filter updates

`b'(s') ∝ P(o | s', a) Σ_s T(s' | s, a) b(s)`.

This formula explains why agents need memory: identical current percepts can imply different futures when hidden state differs.

## Worked numerical example: a delivery robot

Suppose a warehouse robot can move north, south, east, or west. Each move costs 1 unit and may be blocked by a shelf with probability depending on congestion. The robot's utility combines delivery reward and travel cost. A simple one-step decision is

`U(a) = P(success | a) * 20 - cost(a)`,

where `P(success | a)` is estimated from recent failures and `cost(a)` includes distance and battery use. If moving north has success probability 0.8 and cost 3, utility is `0.8*20 - 3 = 13`. Moving east may have success probability 0.95 but cost 8, giving `0.95*20 - 8 = 11`. The risk-averse robot might choose north despite lower success probability because variance matters; a risk-neutral robot chooses the higher expected utility only if its calculation includes all terms correctly.

This example exposes several agent-design issues. First, probabilities must be estimated or learned; treating them as fixed magic numbers is dangerous. Second, utility must reflect real costs, including safety, customer delay, and maintenance. Third, the one-step calculation ignores future states; a full planner would use dynamic programming or search to value positions two or more steps ahead. Fourth, actions have side effects on information: moving toward a sensor may reveal shelf locations and change future decisions.

## Architectures compared

| Architecture | Representation | Strengths | Weaknesses | Typical use |
|---|---|---|---|---|
| Reactive | Percept → action rules | Fast, robust, simple | No explicit goals or memory | Motor control, thermostats |
| Deliberative | World model + planner | Goal-directed, explainable | Slow, model-dependent | Logistics, scheduling |
| Belief-desire-intention (BDI) | Beliefs, desires, plans | Practical reasoning, commitment | Complex commitment logic | Assistants, workflow agents |
| Utility-based | Preferences and expected utility | Handles trade-offs and uncertainty | Utility elicitation is hard | Robotics, finance, medical triage |
| Learning-based | Policy or value function | Improves from experience | Needs exploration and safe evaluation | Games, control, recommendation |

These categories are not mutually exclusive. A modern robot may use reactive collision avoidance, a learned navigation policy, and a task planner for high-level goals. The agent abstraction is valuable precisely because it separates what the system perceives, what it believes, what it wants, and what it does.

## Communication and multi-agent systems

A single agent becomes a multi-agent system when other agents have independent goals, private information, or the ability to affect shared resources. Communication introduces a new layer of representation: messages may be factual reports, requests, offers, commitments, or strategic signals. In cooperative settings, agents may share plans or observations; in competitive settings, they may conceal information or mislead.

A simple communication protocol can be modeled as a signaling game. Sender `i` observes type `θ_i`, chooses message `m_i`; receiver `j` forms posterior `P(θ_i | m_i)` and chooses action `a_j`. Coordination requires compatible conventions or learned protocols. When incentives diverge, cheap talk may fail because messages are not verifiable. Mechanism design adds transfers or rules so that truthful reporting becomes individually rational.

Multi-agent RL extends this to learning. Each agent `i` maximizes its own return, producing a stochastic game. If agents share a reward and can coordinate, the joint problem resembles a centralized MDP; if rewards conflict, equilibria become central. Nash equilibrium is a standard solution concept, but learning dynamics may not converge to it, and equilibrium selection can be ambiguous. This is why multi-agent systems require explicit assumptions about communication, commitment, and institution design.

## Agent evaluation and failure analysis

Agent performance should be evaluated on trajectories, not only final states. Metrics include task success rate, time to completion, cost, safety violations, regret relative to an oracle, calibration of beliefs, and robustness under perturbation. For learning agents, evaluation must include exploration cost and distribution shift; a policy that performs well after extensive training may be unsafe during learning.

Common failure modes are instructive. An agent may have a correct model but an incorrect utility function, producing actions that are optimal for the wrong objective. It may have a correct objective but insufficient observability, causing repeated mistakes. It may plan correctly but execute too slowly for a dynamic environment. It may communicate ambiguously, causing other agents to misinterpret intent. Finally, it may optimize a proxy metric while degrading the true objective—the agent-level version of Goodhart's law.

## Algorithmic sketch: utility-based deliberation

```text
function DELIBERATE(belief_state, goals, model, horizon):
    candidates ← generate candidate plans or actions
    best_utility ← -infinity
    best_action ← null
    for candidate in candidates:
        expected_utility ← 0
        for trajectory in sample_trajectories(model, belief_state, candidate, horizon):
            reward ← evaluate trajectory against goals and costs
            expected_utility += probability(trajectory) * reward
        if expected_utility > best_utility:
            best_utility ← expected_utility
            best_action ← first action of candidate
    return best_action
```

This pseudocode deliberately hides two hard problems: generating good candidates and estimating trajectory probabilities. In deterministic planning, candidate generation can use forward search; in stochastic settings, Monte Carlo simulation or dynamic programming may be needed. The algorithm also assumes goals can be converted into utilities; real systems often have lexicographic constraints, such as "never collide" before "minimize travel time," which require constrained optimization rather than a single scalar.

## Exercises

1. Formalize a traffic-light controller as an agent. Define percepts, actions, state, transition uncertainty, reward, and discount factor. Identify what is observable and what must be estimated.
2. Derive the Bayesian filter update for a two-state hidden variable and compute the posterior after one observation.
3. Compare reactive, deliberative, and BDI architectures for a hospital triage assistant. Which assumptions does each make, and what can go wrong?
4. Construct a two-player cheap-talk game in which truthful reporting is not an equilibrium. What mechanism could restore truthfulness?
5. A robot estimates `P(success)=0.7`, reward `10`, cost `4`. Under what utility should it prefer a safer action with `P=0.9`, cost `6`? Write the inequality and discuss risk sensitivity.

## Practical design checklist

Before deploying an agent, specify the observation model, action preconditions, failure recovery, communication protocol, stopping criteria, and audit log. Decide whether uncertainty is represented explicitly or learned implicitly. Decide whether the agent is allowed to explore in production or only in simulation. Decide how human approval is obtained for irreversible actions. These choices determine whether the agent is merely an impressive prototype or a reliable component of a larger system.

## From specification to implementation

The hardest part of building an agent is often not choosing an architecture but translating a vague requirement into a measurable objective. A request such as "help users find information" can hide several distinct tasks: retrieve relevant documents, summarize them, ask clarifying questions, cite sources, and refuse when evidence is absent. Each subtask has different percepts, actions, uncertainty, and failure costs. A useful design document separates them explicitly.

Start with the environment boundary. What can the agent observe directly, and what must be inferred? What actions can it take, and which are reversible? Can other agents or humans change the environment while it acts? What are the latency constraints? These answers determine whether a reactive controller, a planning system, or a learning policy is appropriate. A robot operating at 100 Hz needs millisecond decisions and cannot run expensive search in the inner loop. A research assistant can spend seconds deliberating because its actions are text or tool calls.

Next, define the objective. Rewards should be aligned with deployment costs, but scalar rewards can hide ethical and safety constraints. It is often safer to use constrained objectives: maximize task utility subject to hard limits on collisions, privacy violations, or irreversible actions. When constraints cannot be checked reliably, the agent should be conservative and escalate to a human.

Then choose a representation. Symbolic state is readable and supports reasoning, but may fail to capture continuous sensor noise. Probabilistic beliefs support uncertainty but can be expensive to maintain. Neural policies can learn complex mappings but may be difficult to audit. Hybrid systems use symbolic interfaces for commitments and learned components for perception or prediction.

Finally, build evaluation before deployment. Use simulated rollouts for safety-critical behavior, logged traces for debugging, and shadow deployments for realistic distribution shift. Track not just success but also regret, calibration, communication errors, and recovery time. An agent that succeeds 95 percent of the time but cannot explain or recover from the remaining 5 percent may be less useful than a slower agent with transparent safeguards.

## A deeper mathematical view

For finite-horizon problems, dynamic programming provides an exact recursive solution. Let `V_t(s)` be the optimal value with `t` steps remaining. Then

`V_t(s) = max_a [ R(s,a) + γ Σ_{s'} T(s'|s,a) V_{t-1}(s') ]`,

with `V_0(s) = 0` or a terminal value. For infinite-horizon discounted problems, value iteration repeatedly applies

`V_{k+1}(s) = max_a [ R(s,a) + γ Σ_{s'} T(s'|s,a) V_k(s') ]`

until convergence. Policy iteration alternates between evaluating a policy and improving it greedily. These methods are foundational but require known transition and reward models. Real agents often learn approximate models from data or bypass explicit models through direct policy search.

Partial observability changes the state from `s` to a belief `b`. The belief is a probability distribution over hidden states. The agent chooses actions based on expected value under `b`, observes a new percept, and updates using Bayes' rule. This is the POMDP framework. It explains why memory and sensing are not incidental features but part of the decision problem: information has value because it reduces uncertainty about future rewards.

## Communication as a design problem

In multi-agent systems, communication can be explicit or implicit. Explicit messages require a protocol: message types, schemas, confidence fields, acknowledgments, and failure handling. Implicit communication occurs through actions in a shared environment, such as one robot yielding a corridor to another. Both forms can be exploited if incentives are misaligned. For example, an agent may report a task as complete to avoid further work. Auditing therefore requires independent verification, not just self-reported status.

A practical protocol should state what a message means, who may send it, what evidence supports it, and how receivers should act when the message is stale or contradictory. In safety-critical settings, messages should be idempotent and timestamped. In learning systems, communication policies themselves may be learned, but the channel should remain interpretable enough for debugging.

## Worked example: meeting scheduling agent

Consider an assistant that schedules meetings across calendars. Its observations include availability windows, time zones, meeting priorities, and participant preferences. Its actions include proposing times, sending invitations, rescheduling, and cancelling. Its objective is not merely to find a feasible slot but to balance convenience, urgency, fairness, and social norms.

A naive algorithm might choose the earliest common slot. A utility-based agent instead estimates cost for each participant, such as working outside preferred hours or breaking focus blocks. Suppose a slot saves the organizer 30 minutes but requires two participants to attend at 7 a.m. The utility function may assign a large penalty to early meetings. The agent should then compare several candidates, perhaps using

`U(slot) = Σ_i w_i c_i(slot) - conflict_cost(slot)`,

where `c_i` measures inconvenience for participant `i` and `w_i` reflects urgency. Because calendars change, the agent must replan after each update. If a participant declines, the agent should preserve constraints rather than repeatedly proposing the same slot.

This example shows why agents need memory, negotiation, and explanation. The final schedule is a joint outcome, not a single-agent optimum. The agent may need to explain trade-offs to the user: "I chose Tuesday at 2 p.m. because it avoids your focus block and minimizes overtime for two attendees." Such explanations are not cosmetic; they support trust and debugging.

## Failure taxonomy

| Failure | Cause | Detection | Mitigation |
|---|---|---|---|
| Wrong objective | Utility does not match deployment goals | Outcome audits, user complaints | Constraint review, stakeholder sign-off |
| Stale beliefs | Environment changed after observation | Prediction errors, sensor disagreement | Replanning, freshness timestamps |
| Communication error | Ambiguous protocol or malicious message | Schema validation, contradiction checks | Typed messages, redundancy, authentication |
| Unsafe action | Missing precondition or model error | Near misses, simulation tests | Guardrails, interlocks, human approval |
| Infinite deliberation | Search space too large or no stopping rule | Latency monitoring | Anytime algorithms, deadlines |
| Proxy optimization | Metric improves while true goal degrades | Longitudinal evaluation | Multi-metric dashboards |

## Exercises: agency in practice

1. Design an agent for email triage. Identify hard constraints, soft preferences, reversible actions, and irreversible actions. Propose an audit trail.
2. Extend the delivery-robot utility example to include risk aversion using a variance penalty `U = E[R] - λ Var(R)`. Explain how `λ` changes behavior.
3. Write pseudocode for a POMDP agent that decides whether to request more sensor data before acting.
4. Describe how a multi-agent warehouse system could communicate intentions without revealing proprietary routes. What information should remain private?
5. Choose a real application and map its subproblems to reactive, deliberative, learning-based, and hybrid components.

## References within the treatise

Core references: Russell & Norvig (2021, ch. 2); Wooldridge (2009) for multi-agent systems; Brooks (1991) for the subsumption critique of symbolic AI; Shoham & Leyton-Brown (2009), *Multiagent Systems: Algorithmic, Game-Theoretic, and Logical Foundations*, for the game-theoretic treatment.


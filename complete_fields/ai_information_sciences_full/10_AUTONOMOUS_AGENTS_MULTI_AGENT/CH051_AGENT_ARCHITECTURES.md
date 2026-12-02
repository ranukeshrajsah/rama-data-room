---
domain_id: AIIS-10-051
title: Agent Architectures and Cognitive Models
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div09-11
keywords: [agent architecture, reactive agent, deliberative agent, hybrid agent, BDI, cognitive architecture, sense-think-act, utility-based agent]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/10_AUTONOMOUS_AGENTS_MULTI_AGENT/CH051_AGENT_ARCHITECTURES.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Agent Architectures and Cognitive Models

## Abstract

An agent is a system that perceives its environment through sensors and acts upon it through actuators, pursuing goals autonomously. This chapter surveys agent architectures — the structural designs that determine how agents perceive, decide, and act. We formalize the agent-environment interface (observations, actions, states), then examine the major architectural families: reactive (stimulus-response), deliberative (planning-based), hybrid (layered), utility-based (expected utility maximization), learning (reinforcement learning), cognitive (belief-desire-intention and cognitive architectures), and the modern LLM-based agents that blur traditional categories. For each architecture we analyze the perceive-decide-act loop, knowledge representation, reasoning mechanisms, strengths, weaknesses, and representative systems. We conclude with design trade-offs — reactivity vs deliberation, modularity vs integration, symbolic vs neural — and open problems in agent architecture for autonomous systems.

## Keywords

agent architecture, reactive agent, deliberative agent, hybrid architecture, BDI, cognitive architecture, sense-think-act, utility-based agent, LLM agent

## 1. Introduction

Agents are the bridge between AI's internal models and external action. While machine learning systems produce predictions, agents produce *behavior* — sequences of actions taken to achieve goals in dynamic environments [ESTABLISHED]. The agent abstraction is central to AI: it unifies robotics, software agents, game AI, and increasingly LLM-based autonomous systems.

An agent architecture specifies: how the agent perceives (sensors → observations), how it decides (reasoning → actions), and how it learns/adapts. The architecture determines the agent's capabilities, limitations, and failure modes. This chapter surveys the design space systematically; subsequent chapters cover planning (CH052), tool use (CH053), multi-agent systems (CH054), and memory/governance (CH055).

## 2. Formal Foundations

### 2.1 The agent-environment interface

An agent interacts with its environment through a cycle [ESTABLISHED]:

- **Sensors**: perceive environment state → observation $o_t$.
- **Actuators**: execute actions $a_t$ that change environment state.
- **Percept sequence**: $o_0, a_0, o_1, a_1, \dots$ — the agent's history.

Formally, an agent is a function $\pi: (O^* \times A^*) \to A$ mapping percept-action history to next action [ESTABLISHED]. The environment is typically modeled as an MDP (Markov Decision Process): states $S$, actions $A$, transition probabilities $T(s'|s,a)$, rewards $R(s,a)$, discount $\gamma$ — for stochastic, goal-directed environments (CH052, Division 04).

### 2.2 Rationality and agency

A *rational* agent selects actions that maximize expected utility given its beliefs and goals [ESTABLISHED]. Utility theory formalizes preferences: $U: \text{Outcomes} \to \mathbb{R}$, and the agent maximizes $E[U(\text{outcome})]$. Bounded rationality (Simon) recognizes computational limits — agents can't optimize perfectly, so they *satisfice* (choose "good enough" actions) [ESTABLISHED]. Agency adds intentionality: the agent has goals, beliefs, and acts to achieve them — distinguishing agents from mere reactive systems.

### 2.3 Types of agents

Classification by capability [ESTABLISHED]:

- **Simple reflex**: action depends only on current percept ($\pi(o_t)$) — thermostat, light sensor.
- **Model-based reflex**: maintains internal state to handle partial observability.
- **Goal-based**: uses search/planning to achieve explicit goals — knows *what* it wants but not necessarily *how*.
- **Utility-based**: optimizes expected utility over goal achievement and other preferences — handles trade-offs.
- **Learning**: improves performance over time via experience.
- **Autonomous**: operates without continuous human oversight — the modern emphasis.

### 2.4 Partial observability and POMDPs

Most real environments are partially observable: the agent sees only sensor readings, not the full state [ESTABLISHED]. Partially Observable MDPs (POMDPs) formalize this: the agent maintains a *belief state* $b(s) = P(s_t = s | o_{0:t}, a_{0:t-1})$ — a probability distribution over possible states — and chooses actions maximizing expected utility under uncertainty. POMDP planning is computationally hard (PSPACE-complete for finite horizons), so practical systems use point-based methods, Monte Carlo tree search, or approximate belief tracking [ESTABLISHED]. The belief state is the agent's "world model" — its best guess about what's true given what it has observed.

### 2.5 Agent vs controller vs system

Terminology matters: an *agent* implies autonomy and goal-directedness; a *controller* implies feedback regulation without goals; a *system* is any organized collection of components. The agent concept requires: perception (sensors), action (actuators), and *rationality* (goal-directed choice) [ESTABLISHED]. A thermostat is arguably not an agent (no goals, no learning); a delivery robot navigating to a destination is.

## 3. Reactive Architectures

### 3.1 Characteristics

Reactive agents respond directly to stimuli without internal models, deliberation, or planning [ESTABLISHED]. The architecture is a mapping from percepts to actions — implemented as if-then rules, finite state machines, behavior trees, or subsumption architectures.

### 3.2 Subsumption architecture

Brooks's subsumption architecture (1986) layers behaviors: higher-priority layers can suppress lower ones, creating complex behavior from simple components without central representation [ESTABLISHED]. Example: a robot with "avoid obstacle" (high priority), "wander" (medium), "explore" (low) — obstacle avoidance overrides wandering when triggered. This achieves robust real-time behavior but cannot plan or reason about goals.

### 3.3 Behavior trees

Behavior trees (games industry) structure reactive behavior as trees: sequence (do children in order), selector (try children until one succeeds), parallel, decorators [ESTABLISHED]. More modular and debuggable than subsumption, widely used in game AI and robotics.

### 3.4 Strengths and limitations

Reactive architectures excel at: real-time response, robustness (no planning to fail), simplicity, and emergent complexity from layered behaviors [ESTABLISHED]. They fail at: goal-directed planning, handling novel situations requiring reasoning, learning from experience, and tasks requiring memory beyond current percept. They are the foundation of low-level robot control (Division 11) but insufficient alone for high-level autonomy.

## 4. Deliberative Architectures

### 4.1 Characteristics

Deliberative agents maintain internal models of the world and use explicit reasoning — typically symbolic planning — to decide actions [ESTABLISHED]. The architecture separates perception (build world model), deliberation (plan), and execution (execute plan), often implementing the BDI (belief-desire-intention) model or similar.

### 4.2 BDI architecture

The Belief-Desire-Intention model (Rao & Georgeff, 1995) is the dominant cognitive architecture for deliberative agents [ESTABLISHED]:

- **Beliefs**: what the agent believes about the world (knowledge base).
- **Desires**: what the agent wants to achieve (goals).
- **Intentions**: what the agent has committed to doing (plans).

The agent cycle: perceive → update beliefs → generate/consider options → deliberate on desires → select intentions → execute → monitor. BDI provides a principled framework for practical reasoning — agents don't replan constantly but maintain commitments, enabling efficient operation [ESTABLISHED].

### 4.3 Classical planning integration

Deliberative agents typically use classical planning (STRIPS, PDDL — Division 03) to generate action sequences from current beliefs to goals [ESTABLISHED]. The planner searches state space for action sequences satisfying preconditions and achieving goals; execution monitors progress and replans on failure. This enables goal-directed behavior but is computationally expensive and brittle to model errors.

### 4.4 Strengths and limitations

Deliberative architectures provide: goal-directed reasoning, explicit plans (explainable, verifiable), principled commitment management, and integration with symbolic knowledge representation (CH046–CH050) [ESTABLISHED]. Limitations: computational cost, brittleness (model errors → plan failure), difficulty with real-time constraints, and the *qualification problem* (specifying all preconditions) and *ramification problem* (unmentioned consequences).

### 4.5 Procedural reasoning systems

The Procedural Reasoning System (PRS, Georgeff & Lansky, 1987) represents plans as *procedures* — parameterized action sequences with preconditions — selected by matching against current beliefs [ESTABLISHED]. Procedures can be primitive (single action) or complex (subprocedure calls), forming a plan library. The agent maintains intentions (active procedures) and reconsiders when circumstances change — an early implementation of practical reasoning under resource bounds. PRS influenced modern agent frameworks and robotic task planning (CH052).

## 5. Hybrid Architectures

### 5.1 Layered/hierarchical designs

Hybrid architectures combine reactive and deliberative layers, typically organized hierarchically [ESTABLISHED]:

- **Three-layer architecture** (Bonasso et al., 1997): perception layer (sensors → world model), deliberation layer (planning → goals), execution layer (reactive control → motor commands). Information flows up (percepts → beliefs → goals) and down (plans → actions → motor commands).
- **InteRRaP**: belief-desire-intention with explicit world model and planning.
- **PRS (Procedural Reasoning System)**: procedural knowledge (plans as procedures) + reactive execution.

The key insight: different time scales need different architectures — fast reactive loops for immediate response, slower deliberative loops for planning, and learning loops for adaptation [ESTABLISHED].

### 5.2 Blackboard architectures

Blackboard systems provide a shared workspace where multiple knowledge sources cooperate: specialists read the blackboard, contribute partial solutions, and trigger other specialists [ESTABLISHED]. Used in speech understanding, vision, and multi-agent coordination — the blackboard serves as both shared memory and coordination mechanism.

### 5.3 Strengths and limitations

Hybrid architectures balance reactivity and deliberation, handle real-time constraints, and scale to complex tasks [ESTABLISHED]. Limitations: integration complexity (layers must synchronize), knowledge representation consistency across layers, and the *frame problem* at the deliberative level (which beliefs to update when?).

## 6. Utility-Based and Learning Architectures

### 6.1 Utility-based agents

Utility-based agents optimize expected utility: $U(s) = \sum_a P(s'|s,a) \cdot R(s,a)$, choosing actions maximizing long-term expected reward [ESTABLISHED]. Implemented via MDPs, dynamic programming, or reinforcement learning (Division 04). Advantages: principled handling of trade-offs (speed vs safety, exploration vs exploitation), no need for explicit goals (utility captures preferences). Limitations: requires accurate reward specification, computationally expensive for large state spaces, opaque decision-making.

### 6.2 Reinforcement learning agents

RL agents learn policies $\pi(a|s)$ through trial-and-error: receive rewards, update value estimates, improve over time [ESTABLISHED]. Deep RL (DQN, PPO, SAC) enables learning complex behaviors from high-dimensional inputs. Advantages: learns without explicit programming, adapts to environment, handles stochasticity. Limitations: sample inefficiency, reward specification difficulty, safety concerns during exploration, poor transfer to new tasks.

### 6.3 Learning within architectures

Modern agents integrate learning into architectures: learning world models (model-based RL), learning heuristics for planning, learning from demonstration (imitation learning), and meta-learning (learning to learn) [ESTABLISHED]. The architecture determines what can be learned and how — a key design consideration.

### 6.4 Learning architecture spectrum

Learning approaches span a spectrum [ESTABLISHED]:

- **Tabular RL**: Q-learning, SARSA — provably convergent for finite MDPs, impractical for large spaces.
- **Function approximation**: linear, kernel, neural — scalable but convergence not guaranteed.
- **Deep RL**: DQN, PPO, SAC, Rainbow — state-of-the-art for games, robotics, but sample-inefficient and unstable.
- **Model-based RL**: learn environment model, plan through it — more sample-efficient, model errors compound.
- **Offline/batch RL**: learn from logged data without interaction — safe but suffers from distribution shift.
- **Imitation learning**: learn from expert demonstrations — sample-efficient but limited to demonstrated behaviors.
- **Inverse RL**: infer reward function from demonstrations — addresses reward specification.

The choice depends on environment access, sample budget, safety constraints, and whether expert demonstrations are available [ESTABLISHED].

## 7. Cognitive Architectures

### 7.1 SOAR, ACT-R, CLARION

Cognitive architectures attempt to model human cognition comprehensively [ESTABLISHED]:

- **SOAR**: based on universal subgoaling and chunking — learns by creating rules from experience. Strong in problem solving, weak in perception/motor.
- **ACT-R**: models human memory (declarative/procedural), attention, and learning — predicts human performance on cognitive tasks. Strong psychological validity, limited autonomy.
- **CLARION**: dual-process theory — implicit (subsymbolic) and explicit (symbolic) systems interacting. Bridges connectionist and symbolic AI.

Cognitive architectures aim for general intelligence by modeling the full cognitive cycle: perception → working memory → deliberation → action → learning. They are research platforms more than deployed systems — too complex for most applications but scientifically valuable [ESTABLISHED].

### 7.3 LLM-based agent architectures in detail

Modern LLM agents implement a perceive-reason-act loop in natural language [EMERGING]:

1. **Perception**: user input, tool outputs, retrieved documents → prompt context.
2. **Reasoning**: LLM generates reasoning traces (chain-of-thought), plans, or directly produces actions/tool calls.
3. **Action**: tool calls (API calls, code execution, search), text responses, or structured outputs.
4. **Memory**: context window + external memory (vector stores, databases, files) for persistence beyond context.

Frameworks (LangChain, AutoGen, CrewAI, MetaGPT) provide orchestration; the LLM itself provides the "cognition." This architecture trades explicitness for generality: no hand-coded planner, but also no guarantees — the LLM may hallucinate plans, misuse tools, or fail to recover from errors [EMERGING].

## 8. Agent Evaluation

Evaluating agents differs from evaluating predictors — agents produce *trajectories*, not single outputs [ESTABLISHED]. Evaluation dimensions:

- **Task success**: did the agent achieve its goal?
- **Efficiency**: how many steps/actions/resources used?
- **Robustness**: performance under perturbations, novel situations, adversarial conditions.
- **Safety**: did the agent avoid harmful actions?
- **Explainability**: can we understand why the agent acted as it did?
- **Human-likeness** (for social agents): naturalness, appropriateness.

Benchmarks include simulated environments (AI2-THOR, Habitat, WebArena for web agents), game environments (Atari, StarCraft, Dota), and real-world deployments. Evaluation remains challenging: agent behavior is stochastic, environments are complex, and success metrics are often task-specific [ESTABLISHED].

## 9. Comparative Analysis

| Architecture | Reactivity | Deliberation | Learning | Explainability | Real-time | Complexity |
|---|---|---|---|---|---|---|
| Reactive | High | None | None | Low | High | Low |
| Deliberative | Low | High | Possible | High | Low | High |
| Hybrid | Medium | Medium | Possible | Medium | Medium | High |
| Utility/RL | Medium | Medium | High | Low | Medium | Medium |
| Cognitive | Medium | High | Medium | Medium | Low | Very High |
| LLM-based | Medium | Medium | Low | Low | Medium | Medium |

## 10. Design Trade-offs

Key architectural decisions [ESTABLISHED]:

- **Reactivity vs deliberation**: fast response vs goal-directed reasoning — usually both needed (hybrid).
- **Modularity vs integration**: separate layers vs unified processing — modularity aids debugging, integration aids coherence.
- **Symbolic vs subsymbolic**: explicit reasoning vs learned patterns — neuro-symbolic integration is the frontier.
- **Centralized vs distributed**: single agent vs multi-agent (CH054).
- **Autonomy vs oversight**: independent operation vs human-in-the-loop — governance trade-off (CH055).

## 11. Limitations and Open Problems

- **Architecture selection**: no principled method for choosing architecture for a given task.
- **Integration**: combining reactive, deliberative, and learning components coherently.
- **Verification**: verifying agent architectures meet requirements is hard.
- **Explainability**: most architectures (especially RL, LLM) are opaque.
- **Safety**: ensuring agents don't take harmful actions — architecture-level safety is an open problem (CH055).
- **General intelligence**: no architecture has achieved human-level general intelligence.

### 11.1 The architecture-selection problem

Choosing an agent architecture is itself an AI problem [ESTABLISHED]. Factors: task characteristics (reactive vs deliberative requirements, real-time constraints), environment (observable vs partially observable, static vs dynamic), resources (compute, memory, time), safety requirements, and development team expertise. In practice, most deployed systems are hybrid — combining learned components (perception, low-level control) with symbolic or LLM components (high-level reasoning) — but the *integration* remains more art than science. Formal methods for architecture selection and verification are underdeveloped relative to the diversity of deployed systems [EMERGING].

## 12. Conclusion / Synthesis

Agent architectures determine how AI systems perceive, decide, and act. The field has evolved from simple reactive systems through deliberative planners to hybrid architectures and now LLM-based agents — each solving prior limitations while introducing new ones. The modern trend is toward *integrated* architectures combining symbolic reasoning, neural learning, and reactive control. The choice of architecture is fundamental: it determines the agent's capabilities, limitations, and failure modes. For the AIIS corpus, agent architectures are the structural foundation for autonomous systems (CH052–CH055) and embodied intelligence (Division 11).

## Cross-References

- Chapter 52 (Planning, Execution, and Long-Horizon Task Management; AIIS-10-052) — deliberative planning
- Chapter 53 (Tool-Using Agents; AIIS-10-053) — tool integration
- Chapter 54 (Multi-Agent Systems; AIIS-10-054) — distributed architectures
- Chapter 55 (Agent Memory, State, and Governance; AIIS-10-055) — memory and safety
- Division 01 (Foundations) — agency, rationality, autonomy
- Division 03 (Classical AI) — planning, BDI, cognitive architectures
- Division 04 (Machine Learning) — RL, utility-based agents
- Division 06 (Generative AI) — LLM agents
- Division 11 (Robotics) — embodied agent architectures

## References / Further Reading

- Russell, S., & Norvig, P. (2021). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
- Wooldridge, M. (2009). *An Introduction to MultiAgent Systems* (2nd ed.). Wiley.
- Rao, A. S., & Georgeff, M. P. (1995). "BDI Agents: From Theory to Practice." *ICMAS*.
- Brooks, R. A. (1986). "A Robust Layered Control System for a Mobile Robot." *IEEE JRA*.
- Bonasso, R. P., et al. (1997). "A Three-Layer Architecture for the Saphira Mobile Robot System." *Artificial Intelligence-Based Mobile Robots*.
- Newell, A. (1990). *Unified Theories of Cognition*. Harvard University Press.
- Laird, J. E., et al. (1987). "SOAR: An Architecture for General Intelligence." *Artificial Intelligence*.
- Anderson, J. R., et al. (2004). "An Integrated Theory of the Mind." *Psychological Review*.
- Sun, R. (ed.) (2008). *The Cambridge Handbook of Computational Psychology*. Cambridge.
- Weng, J., et al. (2001). "Autonomous Mental Development by Robots and Animals." *Science*.
- Park, J. S., et al. (2023). "Generative Agents: Interactive Simulacra of Human Behavior." *UIST*.
- Wang, L., et al. (2024). "A Survey on LLM-based Autonomous Agents." *Frontiers of Computer Science*.

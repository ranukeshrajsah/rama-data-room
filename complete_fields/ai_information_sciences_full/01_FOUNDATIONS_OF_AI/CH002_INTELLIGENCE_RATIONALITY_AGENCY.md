---
domain_id: AIIS-01-002
title: Intelligence, Rationality, Adaptation, Autonomy, and Agency — Core Concepts of AI
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div01-03
keywords: [rationality, agency, autonomy, adaptation, learning, perception, action, goals, utility, intelligent agent]
evidence_labels: [ESTABLISHED, CONTESTED, HYPOTHESIS]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/01_FOUNDATIONS_OF_AI/CH002_INTELLIGENCE_RATIONALITY_AGENCY.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Intelligence, Rationality, Adaptation, Autonomy, and Agency

## Abstract

This chapter develops the conceptual toolkit of modern AI: the agent-environment loop, the decomposition of intelligence into perception, learning, reasoning, planning, and action, and the normative concepts of rationality, adaptation, autonomy, and agency. We formalize the agent as a mapping from percept histories to actions, introduce utility and goal representations, distinguish perfect from bounded rationality (Herbert Simon's satisficing), and analyze the degrees of autonomy that separate automation from agency. We then survey the standard agent taxonomy — simple reflex, model-based, goal-based, utility-based, and learning agents — with their mathematical characterizations, and examine the problems of partial observability (POMDPs) and multi-agent interaction. The chapter closes with the contested frontier: whether agency requires intentionality, consciousness, or moral standing, and how the field's engineering usage diverges from the philosophical one.

## Keywords

rational agent, agency, autonomy, bounded rationality, adaptation, perception, planning, utility, POMDP, agent architecture

## 1. The Agent–Environment Loop

[ESTABLISHED] The foundational abstraction of AI is the **agent**: an entity that perceives its environment through **sensors** and acts on it through **actuators**. Formally, an agent can be described by a function

π : P* → A

mapping finite sequences of percepts (observations) to actions, where P is the percept space and A the action space. The environment evolves according to its own dynamics, and the agent's actions influence future percepts — closing the perception–action loop.

A cleaner formalization uses **agent state** s_t ∈ S summarizing everything the agent needs to know: a function

agent : S × P → S (state update)
agent : S → A (action selection)

or equivalently the single mapping from percept histories to actions above. Whether the agent "remembers" history explicitly (history-based agents) or compresses it into a state (state-based agents) is an architectural choice with deep computational consequences (Chapter 12 on agent foundations in Division 10; also Chapter 15 here for agent architectures).

**Example.** A vacuum-cleaner robot has percepts {location, dirt-present} and actions {move-left, move-right, suck, stop}. A medical-diagnosis system has percepts {patient data, test results} and actions {diagnoses, test orderings, referrals}. Same abstraction, wildly different domains — which is precisely the point of the agent framework.

## 2. The Components of Intelligence

[ESTABLISHED] Textbook treatments decompose intelligence into five functional capacities:

1. **Perception**: converting sensor inputs into structured representations — object recognition, speech decoding, sensor fusion. Perception is where most real-world AI difficulty concentrates (the "perception bottleneck").
2. **Learning**: improving performance on a task class through experience, without explicit reprogramming. Formalized in Chapter 8 (ML mathematics) as the problem of finding hypotheses with low expected loss.
3. **Reasoning**: deriving conclusions from premises via inference rules — deduction (logic, Chapters 12–13), induction (generalization), abduction (inference to best explanation), and probabilistic inference (Chapter 8).
4. **Planning**: selecting sequences of actions to achieve goals, including under uncertainty and resource constraints (Chapters 14–15).
5. **Action/Actuation**: executing chosen behaviors in the world, including motor control, communication, and tool use.

These capacities are modular in textbook accounts but deeply intertwined in practice [CONTESTED whether they are truly separable]. Perception is theory-laden (what you see depends on what you expect); planning requires learned world models; reasoning without perception or action is "armchair intelligence" of limited value.

## 3. Rationality and Utility

[ESTABLISHED] The **rational agent** is one that acts so as to maximize the expected value of a **performance measure** — a utility function U over environment states (or histories). Formally:

π* = argmax_π E[ Σ_t γ^t U(s_t) | π ]

where γ ∈ [0,1] is a discount factor for future utility and the expectation is over environment dynamics and perceptual uncertainty. This is the Bellman/objective formulation underlying reinforcement learning (see the RL material in the machine-learning division).

Key subtleties:

- **Utility is normative, not descriptive.** Rationality says nothing about what goals an agent *should* have — only that it should pursue them coherently. Specifying U is the "value alignment" problem (ethics/governance division).
- **Instrumental convergence.** Even with arbitrary terminal goals, agents have instrumental reasons to acquire resources, self-preservation, and cognitive capabilities — a contested but influential argument in AI safety.
- **Omniscience vs. uncertainty.** A *perfectly rational* agent with full knowledge of dynamics and utility would compute the optimal policy — in general intractable (Chapter 10, complexity). Real agents are bounded.

## 4. Bounded Rationality and Satisficing

[ESTABLISHED] Herbert Simon's concept of **bounded rationality** (1947, *Administrative Behavior*; 1955, "A Behavioral Model of Rational Choice") holds that real agents — human or machine — face limits on knowledge, computation, and time, and therefore cannot optimize globally. They **satisfice**: adopt the first option meeting an aspiration level rather than search for the best. Simon shared the 1978 Nobel Prize for this work.

In AI terms, bounded rationality motivates:

- Heuristic search and anytime algorithms (Chapter 11).
- Approximation algorithms for NP-hard problems (Chapter 10).
- Metaheuristics and sampling methods (computational intelligence division).
- Resource-bounded deliberation in real-time agents (robotics division).

[CONTESTED] Whether human-style bounded rationality is the right target for AI, or whether machines should exploit superhuman computation to approach omniscience in narrow domains, is an open design question. Deep RL agents, for instance, often exceed human sample efficiency while remaining brittle in ways humans are not.

## 5. Adaptation, Learning, and Autonomy

**Adaptation** [ESTABLISHED] is change in an agent's policy or internal model in response to environmental feedback, parameterized by a **learning rule**. Degrees of adaptation range from parameter tuning (weights in a neural net) to architecture search (neural architecture search) to open-ended self-modification [EMERGING, contested].

**Autonomy** [ESTABLISHED] is the capacity of an agent to select its own goals, plans, and actions without continuous external direction. Autonomy is graded:

- *Automation*: fixed procedures, no goal selection (a thermostat, a script).
- *Assisted autonomy*: agent proposes, human disposes (copilots, recommendation systems).
- *Supervised autonomy*: agent acts within bounded authority with monitoring (warehouse robots, trading systems).
- *Full autonomy*: agent sets sub-goals and acts over long horizons (research agents, self-driving vehicles in geo-fenced domains).

The engineering literature (autonomous agents division) treats autonomy as a design variable trading capability against risk; the philosophical literature asks whether autonomy requires self-awareness or reasons of its own — see Chapter 5.

**Agency** is the umbrella concept: an agent has agency insofar as its actions are attributable to its own states, goals, and decisions rather than to direct external control. Philosophers distinguish **moral agency** (capacity for responsible action), **legal agency** (capacity to enter contracts), and **rational agency** (capacity for reason-responsive action) — a system may have one without the others [CONTESTED mapping onto AI systems].

## 6. Agent Taxonomy: From Reflex to Learning

[ESTABLISHED] The standard taxonomy (Russell & Norvig) orders agents by sophistication:

1. **Simple reflex agents**: action = f(current percept). Example: thermostat. Memoryless, fast, brittle — fail in partially observable environments.
2. **Model-based reflex agents**: maintain an internal model of how the world evolves; action = f(percept, model state). Handle partial observability via state estimation.
3. **Goal-based agents**: choose actions by searching for action sequences that achieve explicit goals — requires search (Chapter 11) and planning (Chapters 14–15).
4. **Utility-based agents**: optimize expected utility rather than binary goal satisfaction — handles trade-offs, risk, and conflicting objectives.
5. **Learning agents**: improve the elements above (performance element, critic, learning element, problem generator) through experience — the architecture underlying modern ML.

Each level subsumes the previous capabilities while adding computational cost and design complexity. The taxonomy is a design space, not a strict hierarchy of "real" intelligence [ESTABLISHED].

## 7. Partial Observability and the POMDP

[ESTABLISHED] Most real environments are **partially observable**: the agent does not directly perceive the full state. The formal model is the **Partially Observable Markov Decision Process (POMDP)**: a tuple (S, A, T, R, Ω, O, γ) where S is hidden state, A actions, T transition probabilities, R rewards, Ω observations, O observation probabilities, γ discount. The agent maintains a **belief state** — a probability distribution b(s) over hidden states — updated by Bayes' rule:

b'(s') ∝ O(o | s') Σ_s T(s'|s,a) b(s)

and selects actions maximizing expected utility under the belief. Solving POMDPs exactly is PSPACE-complete; practical agents use point-based approximations, Monte Carlo methods, or deep RL on recurrent belief representations (machine-learning division).

[ESTABLISHED] The distinction between **observable Markov decision processes (MDPs)** and POMDPs is one of the deepest in AI: full observability lets an agent react; partial observability forces it to *infer*, making perception, memory, and exploration first-class problems.

## 8. Multi-Agent and Social Agency

[ESTABLISHED] When multiple agents interact, single-agent rationality is insufficient: other agents are part of the environment and may adapt strategically. This yields **game theory** (Chapter 8 covers decision theory), **mechanism design**, and **multi-agent systems** (Division 10). Canonical problems include coordination (achieving joint goals), negotiation (bargaining over resources), and mechanism design (structuring incentives so self-interested agents produce desirable outcomes) [ESTABLISHED].

[EMERGING] LLM-based multi-agent systems — orchestrations of language-model agents with roles, tools, and communication protocols — instantiate collective agency at software speed, raising new questions about emergent coordination, collusion, and accountability (agents division; ethics division).

## 9. The Contested Frontier: Does Agency Require Mind?

[CONTESTED] Three positions structure the debate:

- **Thin view**: agency is functional — a system has agency if its behavior is appropriately caused by internal states pursuing goals. Under this view, sufficiently sophisticated AI has agency regardless of consciousness. This is the dominant engineering view.
- **Thick view**: agency requires intentionality — states that are *about* things, with semantic content. Whether artificial systems can have intentional states is the subject of Searle's Chinese Room and related arguments (Chapter 5).
- **Phenomenal view**: agency or moral standing requires subjective experience — consciousness. If machines lack phenomenal consciousness, they may be powerful tools but not agents in the morally relevant sense.

[CONTESTED] The mapping between these views and engineering practice is unresolved. This corpus adopts the thin view for engineering chapters while flagging the thick/phenomenal debates wherever they bear on claims.

## 10. Beliefs, Desires, and Intentions: The BDI Framework

[ESTABLISHED] The **BDI model** (Bratman, Rao & Georgeff, 1987) decomposes rational agency into three mental attitudes:

- **Beliefs**: what the agent takes to be true about the world — a probability distribution or knowledge base.
- **Desires**: what the agent wants to be true — goals, potentially conflicting.
- **Intentions**: what the agent has committed to doing — the bridge between desires and action.

The BDI framework explains why agents don't simply pursue all desires: intentions are *committed* courses of action, adopted for reasons and abandoned only under specific conditions (reconsideration). This captures the human-like property of **bounded commitment** — we don't re-deliberate every moment.

**AI implementations**: BDI architectures influenced early agent systems; modern LLM agents implicitly implement BDI-like structures (system prompts as beliefs/values, task queues as intentions). The formal connection between BDI and decision-theoretic agency remains an active research area [EMERGING].

## 11. Instrumental vs. Epistemic Rationality

[ESTABLISHED] Rationality splits into two dimensions often conflated:

- **Instrumental rationality**: taking the means most likely to achieve one's ends — efficiency in action.
- **Epistemic rationality**: forming beliefs that are well-supported by evidence — accuracy in representation.

An agent can be instrumentally rational but epistemically irrational (pursuing goals efficiently with false beliefs) or vice versa. AI systems typically excel at instrumental rationality within their training distribution while exhibiting characteristic epistemic failures — hallucination, overconfidence, inability to say "I don't know" reliably [ESTABLISHED observation about LLMs].

This distinction matters for AI safety: an agent with perfect instrumental rationality but flawed epistemic rationality can pursue mis-specified goals with superhuman efficiency — the "evil genie" problem in alignment research.

## 12. Agency in Law, Ethics, and Multi-Agent Contexts

[CONTESTED] Agency has legal and moral dimensions beyond the engineering sense:

- **Legal agency**: capacity to enter contracts, bear rights and duties. Current law requires legal personhood — corporations have it; AI systems do not (though the EU AI Act and proposed AI-personhood debates are changing this [EMERGING]).
- **Moral agency**: capacity for morally responsible action — requires (on most accounts) intentionality, understanding of moral considerations, and capacity for restraint. Whether AI can satisfy these is contested.
- **Distributed agency**: when actions result from human-AI collaboration, attributing agency and responsibility becomes genuinely difficult — the "many hands" problem amplified.

For the corpus, the engineering sense of agency (goal-directed autonomous action) is primary; legal and moral agency are flagged where relevant (ethics/governance divisions).

## 13. Perception, Action, and the Sensorimotor Loop [ESTABLISHED]

[ESTABLISHED] Perception and action are not passive input/output but an active loop: the agent's actions change what it will perceive next. This **sensorimotor contingency** (O'Regan & Noë, 2001) means perception is inseparable from action — you see by moving your eyes, touch by moving your hand.

**Active perception**: agents choose actions to improve future perception — look closer, move to see around obstacles, ask clarifying questions. Active inference (predictive processing theory, Chapter 4) formalizes this: actions are chosen to minimize expected free energy — both epistemic (reduce uncertainty) and pragmatic (achieve goals).

**Implications for AI**:

- Robots must actively explore to perceive — passive cameras have blind spots.
- LLM agents "perceive" by querying tools — web search, code execution — choosing what to look at.
- Embodied cognition argues this loop is constitutive of intelligence, not incidental (Chapter 4's embodied theory).

## 14. Learning as Adaptation: The Formal Structure [ESTABLISHED]

Learning can be formalized as adaptation of a policy π or model M based on experience:

**Supervised**: given (x, y) pairs, find f minimizing Σ ℓ(f(x), y) — the ERM framework (Chapter 8).
**Unsupervised**: find structure in x without labels — clustering, density estimation, representation learning.
**Reinforcement**: find policy π maximizing E[Σ γ^t r_t] — the MDP framework (Chapter 8).
**Self-supervised**: create labels from data itself — masked prediction, contrastive learning (the dominant modern paradigm for LLMs).
**Continual/lifelong**: learn sequentially without forgetting — catastrophic forgetting is the key challenge [EMERGING].

The unifying view: learning is **credit assignment** — determining which past decisions caused good/bad outcomes, then adjusting accordingly. This is what distinguishes learning from mere adaptation: the credit assignment problem is what makes learning hard.

## 15. Goals, Plans, and Intentions: The Teleological Structure [ESTABLISHED]

Intelligence is inherently **teleological** — directed toward ends. Formalizing this:

- **Goals**: desired states or outcomes — the "what" of agency.
- **Plans**: sequences of actions predicted to achieve goals — the "how."
- **Intentions**: committed plans the agent is disposed to execute — the "will."

The distinction matters: an agent can have goals without plans (aspirations), plans without commitment (considerations), and intentions without achieving goals (trying). BDI theory (Section 10) formalizes these distinctions.

[ESTABLISHED] In AI systems: goals are encoded in reward functions (RL), objective functions (optimization), or goal conditions (planning). Plans are generated by search, planning algorithms, or learned policies. Intentions correspond to committed policies or task queues — the agent's current course of action.

## 16. Autonomy Gradations and the Control Spectrum [ESTABLISHED]

[ESTABLISHED] Autonomy exists on a spectrum from full human control to full machine autonomy:

1. **Human-controlled**: human makes all decisions; machine executes (remote control, teleoperation).
2. **Human-supervised**: machine proposes, human approves (copilots, recommendation systems).
3. **Human-on-the-loop**: machine acts autonomously but human can intervene (air traffic control, industrial automation).
4. **Human-in-the-loop**: machine acts autonomously within bounded authority; human handles exceptions (warehouse robots, trading systems).
5. **Full autonomy**: machine sets goals and acts without human oversight (research agents, autonomous vehicles in geofenced domains).

[ESTABLISHED] The appropriate level depends on: risk of errors, reversibility of actions, availability of human oversight, and regulatory requirements. The trend is toward increasing autonomy as systems prove reliable — but the appropriate ceiling remains contested (safety division).

## 17. Memory, Knowledge, and Representation [ESTABLISHED]

[ESTABLISHED] Intelligence requires memory and representation:

- **Working memory**: current context, active goals — limited capacity, fast access.
- **Episodic memory**: past experiences — what happened, when, where.
- **Semantic memory**: general knowledge — facts, concepts, relationships.
- **Procedural memory**: skills, habits — how to do things.
- **External memory**: tools, databases, documents — extending internal capacity.

[ESTABLISHED] Representation formats: symbolic (rules, logic), subsymbolic (neural activations), hybrid (knowledge graphs + embeddings). The choice affects reasoning capabilities, interpretability, and learning efficiency — a key design decision in AI systems.

## 18. Conclusion / Synthesis

Intelligence, in the engineering sense, is the capacity of an agent to perceive, learn, reason, plan, and act toward goals under uncertainty and resource constraints. Rationality supplies the normative standard (expected utility maximization); bounded rationality supplies the practical one (satisficing, heuristics). Adaptation distinguishes learning systems from fixed automata; autonomy grades how much of the goal-selection process the agent controls; agency is the umbrella concept tying them together. The agent–environment loop, the belief-state formalism for partial observability, and the reflex-to-learning taxonomy provide the vocabulary used throughout the corpus. The philosophical depth of these concepts — especially agency, autonomy, and their relation to mind — is deferred to Chapter 5.

## Cross-References

- Chapter 1 (Concepts and Definitions of AI; AIIS-01-001) — definitional context for the agent framework.
- Chapter 3 (Theories of Intelligence; AIIS-01-004) — theoretical frameworks underlying different agent architectures.
- Chapter 4 (Intelligent-Agent Foundations; AIIS-01-004? ) — note: agent architectures detailed in Division 10 chapters; classical agent types in Chapter 15 (Hybrid and Neuro-Symbolic AI; AIIS-03-015) for architecture discussion.
- Chapter 8 (Probability, Statistics, and Machine Learning Mathematics; AIIS-02-008) — formalizes utility, expectation, and learning objectives.
- Autonomous agents and multi-agent systems (Division 10) — extended treatment of agent architectures, coordination, and governance.
- POMDPs and reinforcement learning (machine-learning division) — computational methods for the framework of §7.

## References / Further Reading

- Russell, S., & Norvig, P. *Artificial Intelligence: A Modern Approach* (4th ed., 2021), Ch. 2–3.
- Simon, H. A. (1955). "A Behavioral Model of Rational Choice." *Quarterly Journal of Economics*, 69(1), 99–118.
- Simon, H. A. (1996). *The Sciences of the Artificial* (3rd ed.). MIT Press.
- Kaelbling, L. P., Littman, M. L., & Cassandra, A. R. (1998). "Planning and Acting in Partially Observable Stochastic Domains." *Artificial Intelligence*, 101(1–2), 99–134.
- Wooldridge, M. (2009). *An Introduction to MultiAgent Systems* (2nd ed.). Wiley.
- Franklin, S., & Graesser, C. (1997). "Is It an Agent, or Just a Program?: A Taxonomy for Autonomous Agents." *International Workshop on Agent Theories, Architectures, and Languages*.
- Dennett, D. C. (1987). *The Intentional Stance*. MIT Press.

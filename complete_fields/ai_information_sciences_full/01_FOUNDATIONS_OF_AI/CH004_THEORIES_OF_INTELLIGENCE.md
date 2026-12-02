---
domain_id: AIIS-01-004
title: Theories of Intelligence — Symbolic, Connectionist, Predictive, Embodied, Distributed, and Evolutionary Accounts
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div01-03
keywords: [theories of intelligence, symbolic AI, connectionism, predictive processing, embodied cognition, distributed intelligence, evolutionary computation, computational theory of mind]
evidence_labels: [ESTABLISHED, CONTESTED, HYPOTHESIS, EMERGING]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/01_FOUNDATIONS_OF_AI/CH004_THEORIES_OF_INTELLIGENCE.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Theories of Intelligence

## Abstract

This chapter surveys the major theoretical accounts of what intelligence *is* and how it is implemented. We organize the theories along two axes: the **computational theory of mind** tradition (intelligence as information processing in a representational system) and the **dynamical/embodied** tradition (intelligence as adaptive coupling between organism and environment), with important hybrids. For each theory we give its core claims, its signature AI research program, its principal evidence, and its principal failure modes. Theories covered: the rational-agent framework; the physical symbol system hypothesis; computationalism; connectionism; predictive processing and the free-energy principle; embodied and situated cognition; distributed and collective intelligence; evolutionary accounts; and active inference. The chapter concludes that no single theory currently dominates, that the field is converging on hybrid accounts, and that the choice of theory is not merely philosophical — it determines which AI architectures are built.

## Keywords

theories of intelligence, computational theory of mind, physical symbol system, connectionism, predictive processing, free energy principle, embodied cognition, distributed intelligence, evolutionary intelligence

## 1. What a "Theory of Intelligence" Must Do

[ESTABLISHED] A theory of intelligence must answer three questions: (1) **What is the stuff of intelligence?** (symbols, numbers, patterns, dynamics, bodies?); (2) **What is the process?** (search, learning, prediction, energy minimization?); (3) **What is it for?** (survival, prediction, goal achievement, homeostasis?). Different AI research programs correspond to different answers, which is why theory choice has engineering consequences.

A useful organizing distinction [ESTABLISHED] separates **computational** theories — intelligence as manipulation of representations according to rules — from **dynamical** theories — intelligence as the self-organizing behavior of coupled physical systems. Most of the history of AI is the history of these two families alternately dominating.

## 2. The Rational-Agent Theory [ESTABLISHED]

Developed by von Neumann, Morgenstern, Savage, and formalized in AI by Russell, Weng, and others: intelligence is **rational action** — selecting actions that maximize expected utility given beliefs and desires. This is the theory underlying decision theory, game theory, MDPs/POMDPs, and reinforcement learning (Chapter 8 covers the mathematics).

**Strengths**: mathematically precise; domain-general; unifies economics, AI, and control theory; provides optimality benchmarks.
**Weaknesses**: assumes utility functions exist and are specifiable (the value-alignment problem); computationally intractable in general (Chapter 10 on complexity); says nothing about *how* real systems approximate rationality; silent on consciousness and meaning [CONTESTED].

The rational-agent theory is less a psychological theory of intelligence than an **engineering specification** — it tells you what to build, not what intelligence is in nature.

## 3. The Physical Symbol System Hypothesis [ESTABLISHED/CONTESTED]

Newell and Simon's hypothesis (§2.3 of Chapter 1): "a physical symbol system has the necessary and sufficient means for general intelligent action." Intelligence, on this view, is **symbol manipulation**: the capacity to create, store, transform, and interpret patterns that stand for other patterns or processes.

**AI program generated**: GOFAI (Good Old-Fashioned AI) — search, logic, planning, expert systems (Chapters 11–15 of this corpus). Also underlies knowledge representation research (Division 09).

**Evidence for**: human symbolic reasoning is real; computers demonstrably manipulate symbols; expert systems succeeded in narrow domains.
**Challenges**: Fodor's language-of-thought arguments support it; the connectionist critique argues much cognition is sub-symbolic; the "symbol grounding problem" (Harnad, 1990) asks how symbols acquire meaning without semantic interpretation [CONTESTED].

[CONTESTED] Whether the hypothesis is *necessary* (only symbol systems can be intelligent) or merely *sufficient* (symbol systems can be intelligent) is the crux. Connectionism argues the former is false; the neuro-symbolic program (Chapter 15) hedges by combining both.

## 4. The Computational Theory of Mind [CONTESTED/ESTABLISHED-as-program]

The broader family: mental states are computational states; cognition is computation over representations. Variants include:

- **Classical CTM**: language-of-thought — cognition as syntactic manipulation of mental sentences (Fodor, 1975).
- **Connectionist CTM**: cognition as distributed pattern processing in neural networks — representation is in the weights and activations, not explicit symbols (Rumelhart & McClelland, 1986).
- **Predictive-processing CTM**: cognition as hierarchical Bayesian inference — the brain predicts sensory inputs and updates on prediction errors (Friston, Rao & Ballard, 1999; Clark, 2013).

[CONTESTED] The general claim — mind as computation — is supported by the success of computational models but challenged by: (a) the hard problem of consciousness (Chalmers, 1995); (b) embodied/extended mind arguments (Clark & Chalmers, 1998 — the extended mind thesis); (c) the grounding/semantics problem. Whether computation *is* the right level of description remains open.

## 5. Connectionism [ESTABLISHED as engineering; CONTESTED as theory of mind]

Connectionism holds that intelligence emerges from networks of simple processing units (artificial neurons) connected by weighted links, trained by adjusting weights to reduce error. The theory's mathematical core is the universal approximation theorem (Cybenko, 1989; Hornik, 1991): a sufficiently wide single-hidden-layer network can approximate any continuous function — establishing that connectionist architectures are *expressively complete*.

**AI program**: neural networks, deep learning — now the dominant paradigm (Deep Learning division).

**Evidence**: biological plausibility (real neurons are threshold-like units); learning-by-example capability; empirical dominance across vision, language, speech.
**Challenges**: biological implausibility of backpropagation (no known cortical mechanism); opacity/interpretability problems; data hunger; lack of systematic compositionality [CONTESTED].

Connectionism's deepest theoretical claim is that **representation is learned, not designed** — intelligence constructs its own ontology from data. This contrasts sharply with symbolic AI's hand-engineered representations and remains the central axis of AI theory debates.

## 6. Predictive Processing and the Free-Energy Principle [EMERGING/CONTESTED]

Predictive processing (also: predictive coding, the Bayesian brain hypothesis) proposes that the brain is fundamentally a **prediction machine**: it maintains a hierarchical generative model of the world and minimizes **prediction error** — the mismatch between predicted and actual sensory signals. Friston's **free-energy principle** generalizes this: all self-organizing systems minimize variational free energy, which bounds surprise.

Formally, an agent minimizes:

F = E_q[log q(s) − log p(o,s)]

where q is an approximate posterior over hidden states s given observations o. This is mathematically equivalent to variational Bayesian inference (Chapter 8/9 territory).

**AI program**: active inference, world models, energy-based models, some approaches to intrinsic motivation in RL.
**Evidence**: explains diverse perceptual phenomena ( illusions, binocular rivalry); connects perception, action, and learning in one framework.
**Challenges**: computational intractability of exact inference; unclear whether free-energy minimization is a real principle or a repackaging of Bayesian inference; limited direct translation to engineering practice [EMERGING/CONTESTED].

## 7. Embodied and Situated Cognition [CONTESTED as complete theory; ESTABLISHED as influence]

The embodied cognition tradition (Varela, Thompson, Rosch 1991; Brooks 1991; Clark 1997) argues intelligence is not disembodied symbol manipulation but **adaptive coupling between organism and environment**: the body, sensors, and action possibilities constitute intelligence, not merely implement it. Key claims:

- **Intelligence without representation**: Brooks' subsumption architecture — layered reactive behaviors without central representation — demonstrated competent robot behavior without explicit world models.
- **Morphological computation**: bodies themselves perform computation (a leg's dynamics solve control problems "for free").
- **Extended mind**: cognitive processes extend beyond the skull into tools and environment (Clark & Chalmers 1998).

**AI program**: robotics, developmental robotics, reinforcement learning in embodied settings, affordance-based perception.
**Evidence**: real robots benefit from embodiment; human cognition is deeply sensorimotor.
**Challenges**: hard to scale to abstract reasoning; unclear how embodied systems achieve language and mathematics [CONTESTED whether embodiment is necessary or merely sufficient].

## 8. Distributed and Collective Intelligence [ESTABLISHED phenomenon; CONTESTED sufficiency]

Intelligence can be distributed across multiple agents — ants, neurons, markets, societies, multi-agent AI systems. Theories here include:

- **Swarm intelligence**: decentralized control producing global competence (ant colony optimization, particle swarm optimization — computational intelligence division).
- **Collective intelligence**: groups outperform individuals on certain tasks (suprathreshold models, prediction markets).
- **Stigmergy**: coordination via environmental traces (pheromone trails) — indirect communication.

[CONTESTED] Whether collective intelligence is a distinct *kind* of intelligence or merely the aggregation of individual intelligences is unresolved. Multi-agent LLM systems make this empirically pressing (agents division).

## 9. Evolutionary Theories [ESTABLISHED as method; HYPOTHESIS as complete account]

Evolutionary accounts hold that intelligence is what natural selection builds: adaptive problem-solving shaped by survival and reproduction. AI analogues: genetic algorithms, genetic programming, neuroevolution, evolutionary strategies (computational intelligence division).

**Claims**: intelligence is fundamentally about adaptation; evolution is a universal optimization algorithm (contested); open-endedness — the capacity to keep generating novelty — is intelligence's deepest property (Stanley, Lehman; artificial life).

**Challenges**: evolution optimizes for reproduction, not intelligence per se; evolutionary computation is slow compared to gradient methods for many tasks; the analogy between biological and computational evolution is imperfect (e.g., no Lamarckian inheritance in biology, but cultural transmission in humans).

## 10. Hybrid and Integrationist Theories [EMERGING]

The current frontier is **neuro-symbolic AI**: systems combining neural learning with symbolic reasoning — differentiable theorem proving, neural-guided search, LLMs augmented with external solvers. The theoretical claim: connectionist systems provide perception and pattern recognition; symbolic systems provide compositionality, interpretability, and systematic generalization. Neither alone suffices [CONTESTED but empirically promising].

Related emergent frameworks: **active inference** (unifying perception, action, learning under free-energy minimization), **world models** (learning internal simulators for planning), and **energy-based models** (intelligence as energy minimization over configurations).

## 11. Comparative Assessment

| Theory | Core claim | AI program | Key strength | Key weakness |
|--------|-----------|------------|--------------|--------------|
| Rational agent | Intelligence = utility maximization | Decision theory, RL, game theory | Mathematical precision | Ignores implementation, meaning |
| Symbol system | Intelligence = symbol manipulation | Search, logic, expert systems | Compositionality, interpretability | Brittleness, grounding problem |
| Computational mind | Mind = computation | All of AI | Unifying framework | Doesn't say *what kind* of computation |
| Connectionism | Intelligence = learned distributed patterns | Neural networks, deep learning | Empirical dominance, learning | Opacity, data hunger, compositionality questions |
| Predictive processing | Intelligence = prediction-error minimization | World models, active inference | Unifies perception/action/learning | Intractable, contested as principle |
| Embodied | Intelligence = organism-environment coupling | Robotics, developmental AI | Physical grounding | Scaling to abstraction unclear |
| Distributed | Intelligence = emergent collective behavior | Swarm intelligence, MAS | Robustness, scalability | Coordination overhead, attribution |
| Evolutionary | Intelligence = adapted problem-solving | Genetic algorithms, open-endedness | Creativity, diversity | Slowness, unclear intelligence link |

[ESTABLISHED] The table shows the field's pluralism: no theory explains all intelligent behavior, and the most productive research often occurs at theory boundaries.

## 12. Levels of Analysis and Marr's Framework [ESTABLISHED]

David Marr's levels-of-analysis framework (1982), developed for vision but applicable broadly, provides a crucial meta-theoretical tool:

1. **Computational level**: what is the system trying to compute? (the goal/inputs/outputs)
2. **Algorithmic level**: what procedure achieves it? (the method)
3. **Implementational level**: how is it physically realized? (the hardware/substrate)

This framework dissolves many apparent theory conflicts: connectionism and symbolic AI may be answering different levels — symbols might be the algorithmic-level description while neural networks are the implementational level, or vice versa. The "levels" insight suggests theories of intelligence need not be mutually exclusive; they may describe the same system at different levels of abstraction [ESTABLISHED methodological point].

## 13. Developmental and Evolutionary Theories [EMERGING]

**Developmental robotics** (Breazeal, Lungarella, Cangelosi): intelligence emerges through embodied interaction and development — children learn through sensorimotor exploration, not just data. This challenges the "download" model of AI (training on static datasets) and motivates continual learning, intrinsic motivation, and developmental scaffolding [EMERGING].

**Open-endedness** (Stanley, Lehman; artificial life): the deepest form of intelligence may be the capacity to endlessly generate novelty — evolution's defining feature. Evolutionary computation approximates this but remains far from open-endedness; whether AI can achieve it is an open problem (frontiers division).

**Morphological computation**: bodies compute — a leg's passive dynamics solve control problems; octopus arms distribute neural processing. Intelligence is not confined to brains; it's a property of brain-body-environment systems [CONTESTED whether this generalizes to artificial systems].

## 14. Quantum and Unconventional Theories [HYPOTHESIS/CONTESTED]

[HYPOTHESIS] Speculative theories propose non-classical substrates for intelligence:

- **Quantum cognition**: quantum-like effects (superposition, entanglement) in cognition — contested whether real or metaphorical.
- **Quantum machine learning**: quantum algorithms for ML — active research area; practical advantage unproven for most ML tasks [EMERGING].
- **Neuromorphic computing**: brain-inspired hardware (spiking neural networks, memristors) — engineering approach rather than theory of intelligence; promising for energy efficiency [EMERGING].
- **Reservoir computing**: fixed random dynamical systems with trained readout — echoes of cybernetics; efficient for temporal processing.

[CONTESTED] These are fringe relative to mainstream AI but represent the field's willingness to question computational orthodoxy — relevant to the corpus's "new paradigms" coverage in Division 24.

## 15. Information-Theoretic and Cybernetic Theories [ESTABLISHED/EMERGING]

**Cybernetic theory**: intelligence as effective control — the agent's capacity to maintain goal states against disturbance via feedback. Rooted in Wiener's cybernetics (Chapter 3's history); emphasizes homeostasis, adaptation, and requisite variety. Modern descendants: control theory, RL, homeostatic agents.

**Information-theoretic theory**: intelligence as efficient information processing — the capacity to compress, predict, and transmit information about the environment. Shannon's framework provides metrics (entropy, mutual information) but doesn't fully capture goal-directedness [CONTESTED as complete theory].

**Free-energy principle** (Friston): unifies perception, action, and learning as free-energy minimization — the most ambitious current attempt at a unified theory [EMERGING/CONTESTED].

## 16. Theories of Specific Capabilities [ESTABLISHED]

Beyond general intelligence, specific capacities have dedicated theories:

- **Learning theory**: intelligence as the capacity to improve with experience — PAC learning, statistical learning theory (Chapter 8).
- **Reasoning theory**: intelligence as logical deduction, probabilistic inference, or causal reasoning — different theories for different reasoning types.
- **Perception theory**: intelligence as constructing useful representations from sensory data — computational vision, predictive processing.
- **Language theory**: intelligence as symbol manipulation, statistical pattern matching, or grounded communication — the Chomskyan vs. usage-based debate.

[ESTABLISHED] These domain-specific theories are often more tractable and empirically grounded than grand theories of intelligence — which is why AI research tends to be domain-specific rather than theoretically unified.

## 17. The Bayesian Brain and Probabilistic Theories [ESTABLISHED/EMERGING]

**Bayesian brain hypothesis**: the brain performs approximate Bayesian inference — maintaining probabilistic beliefs and updating them via Bayes' rule in response to sensory evidence. Explains perceptual phenomena ( illusions, binocular rivalry, size constancy) and provides a normative framework for cognition.

**Predictive coding**: a specific implementation — hierarchical generative models where each level predicts the level below and sends prediction errors upward. Efficient coding (predictable signals are compressed) explains receptive field properties.

**Active inference**: extends predictive processing to action — agents act to minimize expected free energy, balancing epistemic (information-seeking) and pragmatic (goal-directed) value. Unifies perception, action, and learning under one objective.

[EMERGING/CONTESTED] Whether the brain actually implements Bayesian inference, or whether this is a useful approximation, remains debated — but the framework has generated productive AI research (world models, active inference agents, Bayesian deep learning).

## 18. The "No Free Lunch" of Theories [CONTESTED]

[CONTESTED] Every theory of intelligence has failure modes:

- **Computational theories** struggle with meaning, consciousness, embodiment.
- **Dynamical theories** struggle with abstraction, language, systematic reasoning.
- **Evolutionary theories** struggle with speed, direction, and the intelligence/reproduction gap.
- **Collective theories** struggle with attribution, coordination costs, emergent pathologies.

The "no free lunch" insight: no single theory explains all intelligent behavior; the most productive research integrates multiple levels — Marr's framework (Section 12) provides the meta-theoretical resolution.

## 19. Theories of Specific AI Architectures [ESTABLISHED]

Beyond general theories, specific architectures embody theoretical commitments:

- **Transformers**: attention-based sequence models — embody the "everything is a sequence" hypothesis; scale-driven success.
- **CNNs**: convolutional networks — embody translation invariance and hierarchical feature learning.
- **RNNs/LSTMs**: recurrent networks — embody sequential state and temporal dynamics.
- **Graph neural networks**: message passing on graphs — embody relational structure.
- **Diffusion models**: iterative denoising — embody the score-matching/predictive-processing view.
- **Mixture of experts**: conditional computation — embody modularity and specialization.

[ESTABLISHED] Each architecture implicitly encodes a theory of what intelligence requires — the architecture IS the theory made executable.

## 20. Theories of Learning Specifically [ESTABLISHED]

[ESTABLISHED] How different theories explain learning:

- **Symbolic**: learning as rule induction — acquire explicit rules from examples.
- **Connectionist**: learning as weight adjustment — error backpropagation.
- **Bayesian**: learning as posterior updating — prior → likelihood → posterior.
- **Evolutionary**: learning as population adaptation — genetic algorithms.
- **Reinforcement**: learning as reward maximization — trial and error.
- **Predictive**: learning as model building — minimize prediction error.

[ESTABLISHED] These aren't mutually exclusive — modern systems combine multiple learning mechanisms; the theory determines which mechanisms are privileged.

## 21. Conclusion / Synthesis

Theories of intelligence divide into computational (symbolic, connectionist, rational-agent) and dynamical (predictive, embodied, evolutionary, distributed) families. Each generated a distinct AI research program with characteristic successes and pathologies. The history of AI (Chapter 3) is in part the history of these theories alternately claiming dominance. Current evidence favors hybrid accounts: neural networks for perception and pattern learning, symbolic/structured methods for reasoning and guarantees, predictive/world-model frameworks for planning and action. The deepest unresolved question — whether any computational theory can fully capture intelligence, or whether some essential property (consciousness, meaning, embodiment) lies outside computation — is deferred to Chapter 5's philosophical treatment and remains genuinely contested.

## Cross-References

- Chapter 1 (Concepts and Definitions of AI; AIIS-01-001) — how definitions relate to theories.
- Chapter 2 (Intelligence, Rationality, Agency; AIIS-01-002) — the rational-agent theory's formal development.
- Chapter 3 (History of AI; AIIS-01-003) — historical sequence of paradigm dominance.
- Chapter 5 (Philosophy of AI; AIIS-01-005) — consciousness, intentionality, and the limits of computational theories.
- Chapter 15 (Hybrid Neuro-Symbolic AI; AIIS-03-015) — the integrationist program in detail.
- Deep learning and computational intelligence divisions — the connectionist and evolutionary programs' technical development.

## References / Further Reading

- Newell, A., & Simon, H. A. (1976). "Computer Science as Empirical Inquiry: Symbols and Search." *Communications of the ACM*, 19(3), 113–126.
- Fodor, J. A. (1975). *The Language of Thought*. Harvard University Press.
- Rumelhart, D. E., & McClelland, J. L. (eds.) (1986). *Parallel Distributed Processing*, Vol. 1. MIT Press.
- Cybenko, G. (1989). "Approximation by superpositions of a sigmoidal function." *Mathematics of Control, Signals and Systems*, 2, 303–314.
- Clark, A. (2013). "Whatever next? Predictive brains, situated agents, and the future of cognitive science." *Behavioral and Brain Sciences*, 36(3), 181–204.
- Friston, K. (2010). "The free-energy principle: a unified brain theory?" *Nature Reviews Neuroscience*, 11, 127–138.
- Varela, F. J., Thompson, E., & Rosch, E. (1991). *The Embodied Mind*. MIT Press.
- Brooks, R. A. (1991). "Intelligence without representation." *Artificial Intelligence*, 47, 139–159.
- Clark, A., & Chalmers, D. (1998). "The extended mind." *Analysis*, 58(1), 7–19.
- Harnad, S. (1990). "The symbol grounding problem." *Physica D*, 42, 335–346.
- Chalmers, D. J. (1995). "Facing up to the problem of consciousness." *Journal of Consciousness Studies*, 2(3), 200–219.

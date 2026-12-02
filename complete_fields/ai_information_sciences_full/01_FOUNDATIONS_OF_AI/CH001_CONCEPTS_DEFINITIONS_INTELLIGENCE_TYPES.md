---
domain_id: AIIS-01-001
title: Concepts and Definitions of Artificial Intelligence; Natural, Artificial, Biological, and Collective Intelligence
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div01-03
keywords: [artificial intelligence, definitions of AI, natural intelligence, biological intelligence, collective intelligence, machine intelligence, intelligence taxonomy]
evidence_labels: [ESTABLISHED, CONTESTED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/01_FOUNDATIONS_OF_AI/CH001_CONCEPTS_DEFINITIONS_INTELLIGENCE_TYPES.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Concepts and Definitions of Artificial Intelligence; Natural, Artificial, Biological, and Collective Intelligence

## Abstract

Artificial intelligence resists a single agreed definition, and this chapter surveys the principal candidate definitions and the taxonomic space they carve out. We distinguish AI-as-scientific-field from AI-as-artifact, survey the "four intelligences" — natural (human), biological (non-human organisms), artificial (machine), and collective (distributed, swarm, institutional) — and organize the definitional debate along three axes: capability (what systems can do), process (how intelligence is produced), and relation-to-humans (human-likeness versus rationality). We review the canonical definitions of Turing (1950), McCarthy (1955/2007), Newell and Simon (1976), Searle's behavioral characterization, Legg and Hutter's "universal" definition, and more recent formulations emphasizing agency and information processing. Along the way we establish the key core distinctions that recur throughout the corpus: intelligence versus computation, narrow versus general intelligence, and competence versus understanding. Evidence labels mark which claims are settled history, which are active debates, and which remain contested philosophical territory.

## Keywords

artificial intelligence, definitions of AI, natural intelligence, biological intelligence, collective intelligence, machine intelligence, rational agent, Turing test, AGI, intelligence taxonomy

## 1. Why Definitions Matter

[ESTABLISHED] AI is unusual among engineering fields in lacking a consensus definition of its central term. The consequences are practical: funding, regulation, benchmark selection, and even marketing all depend on what counts as "intelligent." Legg and Hutter's survey (2007) catalogued over 70 published definitions of AI and general intelligence, finding them organized around five recurring themes: **thinking like humans**, **acting like humans**, **thinking rationally**, **acting rationally**, and **being a rational agent**. These themes correspond to two independent binary choices — human-centered versus idealized, and thought-centered versus behavior-centered — yielding the classical "four schools of definition."

The definitional question is not merely semantic. As Chapter 2 on intelligence concepts and Chapter 5 on philosophy of AI will show, whether a definition requires consciousness, intentionality, or human-like cognition determines which systems qualify and which research programs are coherent [CONTESTED]. For engineering purposes, however, most of the field has converged on a pragmatic stance: define intelligence operationally through measurable performance, not through metaphysics.

## 2. The Classical Definitions

### 2.1 Turing's Behavioral Criterion [HISTORICAL]

Turing's 1950 paper "Computing Machinery and Intelligence" deliberately avoided defining intelligence outright. Instead he proposed the **imitation game**: a machine passes if a human interrogator, communicating via text, cannot reliably distinguish it from a human respondent. Turing's contribution was methodological as much as substantive — he shifted the question from an unanswerable metaphysical one ("can machines think?") to an empirical one ("can machines perform indistinguishably?"). Critics immediately noted the test's limitations: it measures only linguistic performance, rewards deception, and says nothing about internal processes [CONTESTED].

### 2.2 The Dartmouth Formulation [HISTORICAL]

The 1955 Dartmouth proposal (McCarthy, Minsky, Shannon, Rochester) described AI as "the science and engineering of making intelligent machines," with the conjecture that "every aspect of learning or any other feature of intelligence can in principle be so precisely described that a machine can be made to simulate it." This "simulation conjecture" remains the field's founding faith [ESTABLISHED]. Note its two claims: a **descriptive** claim (intelligence is precisely describable) and a **constructive** claim (a machine can implement the description).

### 2.3 Newell and Simon: The Physical Symbol System Hypothesis [ESTABLISHED]

Newell and Simon (1976, *The Logic Theorist*) proposed that "a physical symbol system has the necessary and sufficient means for general intelligent action." A physical symbol system is a machine that manipulates symbols (patterns that designate other patterns or processes) according to rules, with storage, access, and interpretation all physically realizable. This hypothesis anchored the symbolic-AI paradigm (Chapter 11–15 of this corpus) and remains one of its deepest commitments — and one of its most contested, given the connectionist counter-tradition [CONTESTED].

### 2.4 Rational-Agent Definitions [ESTABLISHED]

The dominant textbook formulation — used by Russell and Norvig — defines AI as the study of **rational agents**: systems that perceive their environment through sensors and act upon it through actuators, where rationality is defined as acting so as to maximize the expected value of a performance measure, given what the agent has perceived. This definition deliberately avoids human-likeness: a thermostat can be a rational agent; a human can fail to be one. The definition is operational, mathematically tractable, and general enough to cover everything from game-playing to robotics.

### 2.5 Universal Intelligence [HYPOTHESIS/CONTESTED]

Legg and Hutter (2007) define intelligence as "a measure of an agent's ability to achieve goals in a wide range of environments." The attractive feature is generality — one definition covering humans, animals, machines, and even collectives — but "wide range of environments" is vague, and the formalization (Hutter's AIXI, Chapter 6 of Division 02 territory) yields an incomputable ideal rather than a practical target [HYPOTHESIS]. Goertzel, Pennachin, and colleagues have pursued similar "universal intelligence" metrics via compression-based approaches [CONTESTED as a complete account].

## 3. The Four Intelligences

A useful taxonomy distinguishes four senses in which "intelligence" is used:

**3.1 Natural intelligence** — the intelligence exhibited by humans, studied by psychology, neuroscience, and cognitive science. It is embodied, developmental, social, and (as far as we know) unique in its combination of language, abstract reasoning, cumulative culture, and metacognition [ESTABLISHED]. Natural intelligence is the *reference standard* against which artificial intelligence is implicitly measured, even when definitions deny the comparison.

**3.2 Biological intelligence** — intelligence in non-human organisms: octopuses solving puzzles, corvids using tools, ants coordinating colonies, bees communicating via waggle dance. Studying biological intelligence reveals that the space of intelligent designs is far wider than the human one: distributed nervous systems, bodies that compute, evolutionarily tuned heuristics [ESTABLISHED]. It grounds the "biological inspiration" tradition in AI (Chapter 3 theories; Division 12 computational intelligence).

**3.3 Artificial (machine) intelligence** — intelligence implemented in engineered artifacts: computers, robots, software agents. This is AI's own subject matter. Key sub-distinctions [ESTABLISHED]:
- *Symbolic* intelligence: explicit rules, logic, search (Chapters 11–15).
- *Statistical/sub-symbolic* intelligence: learned patterns from data (Machine Learning division).
- *Connectionist* intelligence: neural networks (Deep Learning division).
- *Embodied/robotic* intelligence: intelligence coupled to physical action (Robotics division).

**3.4 Collective intelligence** — intelligence emerging from interaction among multiple agents, human or machine: ant colonies, markets, Wikipedia, swarm robotics, multi-agent LLM systems. Properties like stigmergy, quorum sensing, and distributed consensus appear in both biological and engineered systems [ESTABLISHED]. Collective intelligence is increasingly the substrate of frontier AI systems (multi-agent orchestration) and raises questions about whether intelligence is fundamentally a property of individuals or networks [CONTESTED].

## 4. Organizing the Definitional Space

Legg and Hutter's axis analysis suggests organizing definitions along three questions:

1. **Human-likeness vs. rationality.** "Thinking like a human" (Turing, cognitive modeling) versus "acting optimally" (rational agent). The former is descriptive of humans; the latter is normative and may diverge from human behavior.
2. **Internal process vs. external behavior.** Searle's distinction between "strong AI" (machines literally have mental states) and "weak AI" (machines simulate intelligent behavior) tracks this axis [CONTESTED]. Most engineering AI is weak AI by construction.
3. **General vs. narrow scope.** Whether the definition requires competence across domains (AGI) or permits task-specific competence (ANI/narrow AI). The practical field is overwhelmingly narrow-AI engineering; AGI remains a contested research aspiration [CONTESTED].

A fourth axis, often implicit: **singular vs. distributed agency**. Is the intelligent entity an individual system, or a network, organization, or collective? Multi-agent and collective-intelligence research makes this axis explicit [EMERGING].

## 5. Narrow vs. General Intelligence

[ESTABLISHED] The dominant deployed systems are narrow (or "weak") AI: they excel at specific tasks — translation, image classification, game playing — while lacking the cross-domain generality of humans. General AI would transfer competence across novel domains without task-specific training.

The contested question is whether generality is (a) an engineering problem solvable by scaling current methods, (b) a conceptual problem requiring new architectures, or (c) not a coherent target at all [CONTESTED]. Arguments on all three sides are reviewed in the philosophy chapter (Chapter 5) and the research-frontiers division.

## 6. Intelligence vs. Computation vs. Processing

A recurring confusion equates intelligence with computation. The distinctions [ESTABLISHED]:

- **Computation** is the manipulation of formal symbols according to rules — what Turing machines do. Every digital system computes; few are intelligent in any rich sense.
- **Information processing** is a broader category: any transformation of inputs to outputs carrying information, including analog and physical processes (a thermostat "processes information" in a minimal sense).
- **Intelligence** adds goal-directedness, adaptation, and (typically) learning: the capacity to improve performance on tasks through experience, and to select actions under uncertainty toward valued outcomes.

The minimal formalization (Bateson, later Maturana & Varela): intelligence as "a difference that makes a difference" — an agent whose internal state changes in response to environmental differences in ways relevant to its continued functioning [ESTABLISHED as a systems-theoretic framing; CONTESTED as a complete definition].

## 7. Core Distinctions Used Throughout the Corpus

This chapter establishes vocabulary that later chapters use repeatedly:

- **Intelligence vs. competence**: competence is measured performance; intelligence is the underlying capacity. A system can perform well without "being intelligent" in the strong sense [ESTABLISHED distinction].
- **Knowledge vs. data vs. information**: data are raw observations; information is data made meaningful in context; knowledge is justified, structured, reusable information (detailed in the information-science divisions).
- **Learning vs. memorization**: learning implies generalization to unseen cases; memorization reproduces training instances (Chapter 8 covers this distinction operationally).
- **Reasoning vs. pattern matching**: reasoning derives conclusions via explicit inference; pattern matching retrieves stored associations. Most modern ML does the latter at scale; symbolic AI attempts the former [ESTABLISHED distinction, CONTESTED boundary].
- **Prediction vs. explanation**: a model can predict accurately without explaining why; causal and explanatory accounts are a separate (contested) requirement [CONTESTED].
- **Autonomy vs. automation**: automation executes fixed procedures; autonomy involves goal selection, planning, and adaptation to novel situations. The difference is degree, not kind [ESTABLISHED].

## 8. AI as Science, Engineering, and Artifact

[ESTABLISHED] "Artificial intelligence" names three distinct enterprises that are often conflated:

- **AI as science**: the empirical and theoretical study of intelligence — its nature, mechanisms, and limits. Like cognitive science or neuroscience, it seeks understanding, not just performance. Questions like "what is intelligence?" and "can machines think?" belong here.
- **AI as engineering**: the design and construction of systems that perform intelligent tasks — the applied discipline that produces deployed systems. Most of the corpus's technical chapters operate at this level.
- **AI as artifact**: the systems themselves — models, agents, robots, language models — studied as objects with properties (capabilities, failure modes, biases) independent of the science or engineering that produced them.

This tripartite distinction matters methodologically: a claim about an artifact ("GPT-4 scores X on benchmark Y") is empirical; a claim about the science ("intelligence requires symbols") is theoretical and contested; a claim about the engineering ("transformers train efficiently on GPUs") is practical and established. Confusing these levels produces much of the hype and confusion around AI.

## 9. Measuring Intelligence: Benchmarks and Their Limits

[ESTABLISHED] Because intelligence lacks a definition, it is measured through benchmarks: standardized tasks with quantifiable performance. Historical benchmarks trace the field's ambitions — checkers (Samuel, 1959), chess (Deep Blue, 1997), Go (AlphaGo, 2016), ImageNet classification (2012), GLUE/SuperGLUE and MMLU for language models, SWE-bench for coding.

Benchmark measurement has known pathologies [ESTABLISHED]:

- **Goodhart's law**: when a measure becomes a target, it ceases to be a good measure — models optimize for benchmark-specific patterns rather than general capability.
- **Contamination**: training data may include test items, inflating scores.
- **Narrowness**: high benchmark scores don't imply the broad competence the benchmark name suggests (a system can ace MMLU trivia while failing elementary physics reasoning).
- **Adversarial fragility**: benchmark performance can collapse under distribution shift or adversarial inputs.

[EMERGING] The current response is **benchmark suites and agentic evaluations** — multi-step tasks in realistic environments (SWE-bench, OSWorld, terminal benchmarks) rather than single-shot questions. Whether these better capture "intelligence" is itself contested.

## 10. Intelligence, Automation, and Informatics: Neighboring Concepts

[ESTABLISHED] Several adjacent concepts are routinely confused with AI:

- **Automation**: executing fixed procedures without judgment — a thermostat, a script, a macro. AI subsumes automation but adds adaptation and goal-directedness.
- **Informatics/data science**: extracting patterns and knowledge from data — AI's statistical wing overlaps heavily; the distinction is that AI additionally emphasizes autonomous action and decision-making.
- **Cybernetics**: control and communication in animals and machines (Wiener, 1948) — AI's historical parent, emphasizing feedback and regulation.
- **Machine learning**: the subfield of AI concerned with learning from data — a means, not the whole of AI; classical AI includes non-learning components (logic, search, knowledge representation).
- **Data mining / knowledge discovery**: pattern extraction from large datasets — closely related to ML but historically oriented toward databases rather than agents.

The boundaries are porous and shifting: modern "AI" is largely machine learning; classical "AI" persists in reasoning, planning, and knowledge representation. The corpus treats them as complementary layers of one field.

## 11. The AI Stack: From Definitions to Systems [ESTABLISHED]

It is useful to situate definitions within the layered architecture of AI systems:

- **Layer 0 — Hardware**: processors (CPU/GPU/TPU), memory, interconnects — the physical substrate.
- **Layer 1 — Systems software**: frameworks (PyTorch, TensorFlow, JAX), compilers, distributed runtimes.
- **Layer 2 — Models**: trained parameterizations — neural networks, probabilistic models, symbolic rule bases.
- **Layer 3 — Algorithms**: training procedures, inference algorithms, search, optimization.
- **Layer 4 — Applications**: deployed systems — assistants, recommenders, robots, decision support.
- **Layer 5 — Governance**: evaluation, monitoring, safety, ethics, regulation.

Different definitions of AI emphasize different layers: the rational-agent definition operates at Layers 3–4; the "thinking like humans" definition spans Layers 2–4; the artifact view focuses on Layer 2 outputs. Confusion arises when claims about one layer are generalized to the whole stack — e.g., "AI can't reason" based on Layer 2 limitations ignores Layer 3 search/planning capabilities, and vice versa.

## 12. Intelligence as a Spectrum, Not a Binary [CONTESTED/ESTABLISHED-as-heuristic]

[ESTABLISHED as heuristic] Treating intelligence as binary (intelligent/not) is unhelpful. Better models:

- **Dimensional**: multiple axes — speed, breadth, depth, adaptability, autonomy, social intelligence. Systems excel on some axes and fail on others.
- **Domain-relative**: a system may be "intelligent" within a narrow domain (medical diagnosis) and unintelligent outside it.
- **Task-relative**: intelligence is always *of* something — "intelligent at X" is the correct form; unqualified "intelligent" is meaningless.
- **Comparative**: intelligence is measured relative to alternatives — human, animal, machine, or other machines.

[CONTESTED] Whether there exists a single general intelligence factor (analogous to g in psychology) that predicts performance across all domains is an open empirical question. Current evidence suggests domain-specific capabilities dominate — the "savant" pattern where systems excel narrowly while failing broadly.

## 13. The Four Intelligences in Detail: Cross-Cutting Comparisons [ESTABLISHED]

Comparing the intelligence types reveals instructive contrasts:

| Dimension | Natural (human) | Biological (animal) | Artificial (machine) | Collective |
|-----------|-----------------|---------------------|---------------------|------------|
| Embodiment | Fully embodied | Fully embodied | Varies (software to robot) | Distributed |
| Development | Lifespan learning | Evolved + learned | Trained (batch) | Emergent |
| Sociality | Innate social cognition | Varies by species | Limited (multi-agent) | Constitutive |
| Language | Native | Varies (some species) | Learned from data | Emergent |
| Transfer | Broad generalization | Domain-specific | Narrow (currently) | Task-dependent |
| Consciousness | Yes (presumably) | Varies | Unknown/contested | Distributed/unclear |

[ESTABLISHED] Key insight: **embodiment and development** distinguish biological from artificial intelligence most sharply — humans and animals learn through continuous sensorimotor interaction; machines are typically trained on static datasets then deployed. Whether this difference is fundamental or incidental is a live research question (embodied AI, developmental robotics).

## 14. Intelligence and Information: The Deep Connection [ESTABLISHED]

[ESTABLISHED] Intelligence and information are intimately related:

- Intelligence requires information processing — perceiving, storing, transforming, acting on information.
- Information theory quantifies what intelligence processes — entropy, mutual information, channel capacity.
- The "information processing" view of cognition (Chapter 4's computational theory) treats mind as information manipulation.
- AI systems are information-processing machines by construction.

[CONTESTED] Whether intelligence *is* information processing (computational theory) or something more (embodied, conscious, intentional) is the central philosophical question — Chapter 5 develops it.

## 15. AI and Adjacent Fields: The Disciplinary Landscape [ESTABLISHED]

[ESTABLISHED] AI sits at the intersection of multiple disciplines:

- **Computer science**: algorithms, systems, software engineering — the engineering substrate.
- **Mathematics**: statistics, optimization, information theory — the theoretical foundation.
- **Neuroscience**: brain mechanisms, neural computation — biological inspiration.
- **Psychology/cognitive science**: human cognition, learning, reasoning — the reference standard.
- **Philosophy**: mind, meaning, consciousness — the conceptual foundation.
- **Linguistics**: language structure, semantics, pragmatics — for NLP.
- **Engineering**: control, robotics, signal processing — for embodied AI.
- **Social sciences**: economics, sociology, political science — for multi-agent systems and societal impact.

[ESTABLISHED] This interdisciplinary character is AI's strength — it draws on diverse traditions — and its challenge: no single discipline fully captures intelligence.

## 16. Conclusion / Synthesis

No definition of AI is final, and the field's healthiest posture is pragmatic pluralism: use the rational-agent definition for engineering, the human-likeness definition for cognitive science, and the universal definition as a research ideal. The four-intelligences taxonomy (natural, biological, artificial, collective) provides the corpus's organizing frame: AI is the engineering of artificial intelligence within a broader landscape of biological and collective forms. Throughout the corpus, claims will be labeled by evidence status; definitional choices are among the most contested items in the corpus and are flagged accordingly.

## Cross-References

- Chapter 2 (Intelligence: Rationality, Agency, Adaptation; AIIS-01-002) — develops the agent-based definition introduced here.
- Chapter 3 (Theories of Intelligence; AIIS-01-004) — surveys the theoretical frameworks (symbolic, connectionist, predictive, embodied) implicit in the definitions surveyed here.
- Chapter 5 (Philosophy of AI and Machine Minds; AIIS-01-005) — examines the strong/weak AI distinction and the consciousness question raised in §4.
- Machine learning foundations (Division 04) — operationalizes narrow intelligence through empirical risk minimization.
- Autonomous agents and multi-agent systems (Division 10) — develops the collective-intelligence and agency themes of §3.4.
- Information theory (Division 14) — formalizes "information" referenced in §6.

## References / Further Reading

- Turing, A. M. (1950). "Computing Machinery and Intelligence." *Mind*, 59(236), 433–460.
- McCarthy, J., Minsky, M. L., Rochester, N., & Shannon, C. E. (1955). "A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence."
- Newell, A., & Simon, H. A. (1976). *The Logic Theorist: ITA 2.7*; and (1976) "Computer Science as Empirical Inquiry."
- Legg, S., & Hutter, M. (2007). "Universal Intelligence: A Definition of Machine Intelligence." *Minds and Machines*, 17, 391–444.
- Searle, J. R. (1980). "Minds, Brains, and Programs." *Behavioral and Brain Sciences*, 3(3), 417–424.
- Russell, S., & Norvig, P. *Artificial Intelligence: A Modern Approach* (4th ed., 2021), Ch. 1–2.
- Wang, P. (2007). "On Defining Artificial Intelligence." *Journal of Artificial General Intelligence*, 2(1).
- Goertzel, B., & Pennachin, C. (eds.) (2007). *Artificial General Intelligence.* Springer.

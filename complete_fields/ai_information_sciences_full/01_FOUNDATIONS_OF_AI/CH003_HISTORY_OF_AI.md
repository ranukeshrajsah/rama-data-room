---
domain_id: AIIS-01-003
title: History of Artificial Intelligence — From Philosophical Ideas to Foundation Models
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div01-03
keywords: [history of AI, Dartmouth, symbolic AI, expert systems, machine learning history, neural networks, deep learning, AI winters, foundation models]
evidence_labels: [HISTORICAL, ESTABLISHED, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/01_FOUNDATIONS_OF_AI/CH003_HISTORY_OF_AI.md
document_type: chapter
last_reviewed: 2026-11-29
---

# History of Artificial Intelligence

## Abstract

This chapter traces the intellectual history of AI from its philosophical precursors — Leibniz's calculus ratiocator, Boole's algebra of thought, Babbage's and Lovelace's mechanical computation — through the Dartmouth founding (1956), the symbolic era and its first winter, the expert-systems boom and second winter, the statistical revolution, the deep-learning breakthrough, and the foundation-model era. For each period we identify the core research program, its signature successes and failures, and the structural causes of its ascendance or decline. The chapter argues that AI history is best understood as a sequence of *paradigm commitments* — symbolic, connectionist, statistical, and now large-scale generative — each answering the same foundational question (how to build intelligent machines) with different assumptions about representation, learning, and scale. Hype cycles are treated as recurring features rather than anomalies. Cross-references point to the detailed technical chapters where each era's methods are developed.

## Keywords

history of AI, Dartmouth conference, logicism, connectionism, expert systems, AI winters, statistical learning, deep learning, large language models, paradigm shifts

## 1. Precursors: The Long Prehistory (–1945)

[HISTORICAL] AI's roots extend far before the term existed:

- **Leibniz (1646–1716)** imagined a *characteristica universalis* and *calculus ratiocator*: a formal language and mechanical procedure for settling disputes by calculation — arguably the first proposal for automated reasoning.
- **Boole (1815–1864)** and **Frege (1848–1925)** developed mathematical logic; Frege's *Begriffsschrift* (1879) provided the formal apparatus later used by logic-based AI.
- **Turing (1936)** defined computability via the Turing machine, establishing that any effectively calculable function is mechanically computable — the theoretical license for "machine intelligence."
- **McCulloch & Pitts (1943)** showed that networks of threshold logic units could compute any computable function — the first artificial-neuron model and the founding document of connectionism.
- **Wiener (1948)** founded cybernetics: control and communication in animals and machines, explicitly unifying biological and artificial intelligence.

These precursors share a conviction: intelligent processes are formalizable and therefore mechanizable. Whether that conviction is true remains contested (Chapter 5).

## 2. The Founding Era (1946–1956)

[HISTORICAL] The postwar decade produced the field's founding artifacts:

- **Turing's "Computing Machinery and Intelligence" (1950)** reframed the question behaviorally (Chapter 1).
- **Shannon & McCarthy's automata studies**, **von Neumann's self-reproducing automata** work (1948–49), and **Wiener's cybernetics** supplied theory.
- **Logic Theorist (Newell, Simon, Shaw, 1955–56)** proved 38 of the first 52 theorems in *Principia Mathematica* — widely regarded as the first AI program.
- **Dartmouth Summer Research Project (1956)**: McCarthy coined "artificial intelligence"; attendees included Minsky, Shannon, and Rochester. The proposal's optimism ("every aspect of learning… can in principle be so precisely described") set the field's agenda.

[ESTABLISHED] Early programs — Logic Theorist, General Problem Solver (GPS, 1957), checkers player (Samuel, 1959) — demonstrated search and heuristics on toy domains, establishing the symbolic paradigm: intelligence as manipulation of formal representations.

## 3. The First Boom and First Winter (1956–1974)

[HISTORICAL] The late 1950s–60s were euphoric: Minsky predicted human-level AI "within a generation" (1967 interview); ALPAC report (1966) devastated machine translation funding; the Lighthill Report (1973) cut UK AI funding. Causes of the first winter [ESTABLISHED]:

1. **Combinatorial explosion**: search-based methods scaled catastrophically with problem size.
2. **Brittleness**: hand-coded knowledge covered tiny domains; systems failed outside them.
3. **Perceptron limits**: Minsky & Papert's *Perceptrons* (1969) proved single-layer networks couldn't compute XOR — chilling neural-net research for a decade [ESTABLISHED mathematical result; its historical impact CONTESTED in degree].

Survivors: theorem proving, game playing (Samuel's checkers improved via self-play — an early learning system), robotics (Shakey the Robot, SRI, 1966–72 — the first mobile robot reasoning about its actions).

## 4. The Expert-Systems Boom (1974–1987)

[HISTORICAL] The second wave shifted from general intelligence to **knowledge engineering**: encode human expertise as rules. Key systems:

- **MYCIN (Stanford, 1970s)**: diagnosed blood infections with ~65% accuracy comparable to specialists; introduced certainty factors (early uncertainty handling) and explanation facilities. Never deployed clinically due to liability and integration issues — a cautionary tale about expert-system economics.
- **DENDRAL (1960s)**: inferred molecular structures from mass spectrometry — arguably the first successful knowledge-based system.
- **XCON/R1 (DEC, 1980)**: configured VAX computer orders; saved an estimated tens of millions of dollars — the commercial proof-of-concept.
- **Japan's Fifth Generation Project (1982–1992)**: massive government bet on logic programming and parallel inference; largely failed commercially but seeded logic-programming research.

[ESTABLISHED] The boom collapsed by the late 1980s: knowledge acquisition bottleneck (extracting expertise is slow and expensive), maintenance hell, inability to handle uncertainty and common sense, and the rise of cheap workstations undercutting dedicated AI hardware. Lisp machine companies (Symbolics, Lisp Machines Inc.) went bankrupt.

## 5. The Statistical Turn and ML Winter (1987–2012)

[HISTORICAL] Three developments rebuilt AI on empirical foundations:

- **Machine learning formalization**: Valiant's **PAC learning** (1984), **probably approximately correct** learning theory; Vapnik's **statistical learning theory** and **support vector machines** (1990s); the bias–variance framework.
- **Ensemble methods**: bagging (Breiman, 1996), boosting (Freund & Schapire, 1995/1997), random forests — robust, practical learners.
- **Probabilistic graphical models**: Bayesian networks (Pearl, 1980s), HMMs, CRFs — principled uncertainty handling.

Meanwhile, symbolic AI persisted in niches (planning, theorem proving, semantic web) and neural networks survived marginally (backpropagation popularized by Rumelhart, Hinton & Williams, 1986). The term "AI winter" was extended to describe funding droughts in neural-net research through the 1990s–2000s.

## 6. The Deep Learning Revolution (2012–2017)

[HISTORICAL] A sequence of breakthroughs re-established neural networks:

- **AlexNet (Krizhevsky, Sutskever, Hinton, 2012)**: deep CNN trained on GPUs won ImageNet by a landslide — demonstrating that scale (data + compute + depth) transformed a marginal technique into a dominant one.
- **Word2vec (Mikolov et al., 2013)**: distributed word embeddings — learning representations as a pretraining objective.
- **Seq2seq + attention (2014–15)**: neural machine translation displaced phrase-based systems.
- **ResNet (He et al., 2015)**: skip connections enabled training of very deep networks.
- **AlphaGo (Silver et al., 2016)**: deep RL + tree search defeated Lee Sedol — a landmark combining learned evaluation with classical search.

[ESTABLISHED] The enabling factors: GPU computing, large datasets (ImageNet 2009), algorithmic refinements (ReLU, dropout, batch normalization, Adam), and open frameworks (TensorFlow 2015, PyTorch 2016). The lesson generalized: **representation learning at scale** — letting systems learn features rather than hand-engineering them — became the new paradigm.

## 7. The Foundation-Model Era (2017–present)

[HISTORICAL/EMERGING] The transformer architecture ("Attention Is All You Need," Vaswani et al., 2017) enabled parallelized sequence modeling at scale. GPT-2 (2019), GPT-3 (2020, 175B parameters, few-shot prompting), instruction tuning and RLHF (InstructGPT, 2022), ChatGPT (Nov 2022), GPT-4 (2023), and open-weight models (Llama, Mistral, Qwen families) made large language models general-purpose interfaces to knowledge work. Multimodal models (CLIP, GPT-4V, Gemini) extended this to vision and audio.

[ESTABLISHED] This era is characterized by: (a) **scaling laws** — predictable performance gains with data, compute, parameters; (b) **emergent capabilities** — abilities appearing discontinuously at scale (in-context learning, chain-of-thought); (c) **general-purpose models** — one model serving many tasks rather than task-specific systems.

[CONTESTED] Whether this constitutes progress toward AGI or a powerful but narrow pattern-completion technology is the era's central debate (Chapters 5, and the frontiers division).

## 8. Structural Patterns Across the History

[ESTABLISHED] Five recurring patterns emerge:

1. **Paradigm oscillation**: symbolic ↔ connectionist ↔ statistical ↔ (currently) hybrid neuro-symbolic. Each swing is triggered by perceived limitations of the incumbent.
2. **Hype cycles**: predictions of human-level AI have been made in every decade since 1956 and have consistently failed on timelines while succeeding on capability in unexpected ways [ESTABLISHED pattern].
3. **Hardware dependence**: AI progress tracks compute availability — vacuum tubes → transistors → GPUs → TPUs/accelerators; each era's methods are constrained by its hardware.
4. **Bottleneck migration**: solve representation → hit knowledge bottleneck; solve knowledge → hit uncertainty/common-sense bottleneck; solve perception → hit reasoning/robustness bottleneck. Each solved layer exposes the next.
5. **Winter mechanism**: winters follow overpromising relative to delivered capability, typically 5–10 years after a funding surge.

## 9. What the History Teaches

[ESTABLISHED] Lessons for the corpus:

- Methods are paradigm-bound: a technique that fails in one representation regime may succeed in another (perceptrons failed; deep networks succeeded — same neuron concept, different scale and training).
- Scale changes qualitative behavior: emergent capabilities at large scale were not predicted by small-scale theory [EMERGING interpretation, contested].
- Symbolic and connectionist traditions are complementary, not mutually exclusive — neuro-symbolic AI (Chapter 15) explicitly integrates them.
- Evaluation matters: benchmark-driven progress (chess, Go, ImageNet, MMLU) has been the field's most reliable progress mechanism, though vulnerable to gaming and contamination (evaluation division).

## 10. Regional and Institutional History [HISTORICAL]

AI developed unevenly across institutions and nations:

- **United States**: dominant funder and innovator — DARPA, NSF, and university labs (MIT, Stanford, CMU, Berkeley) drove most breakthroughs. The 2016 AlphaGo moment and the 2022–present LLM era cemented US leadership, though with growing competition.
- **Europe**: strong in logic and knowledge representation (Edinburgh, the European logic-programming community), neural-symbolic research, and AI ethics regulation (EU AI Act, 2024).
- **Japan**: Fifth Generation Project (1982–92) — ambitious but commercially failed; later strengths in robotics (Honda ASIMO, Sony AIBO) and industrial AI.
- **Soviet Union/Russia**: early cybernetics research (Lyapunov, Kitov) was politically constrained; contemporary Russia has strong mathematical AI tradition but limited industry.
- **China**: rapid rise from 2010s — massive investment in facial recognition, autonomous vehicles, and LLMs (DeepSeek, Qwen); state-directed AI strategy.

[ESTABLISHED] Institutional factors — funding cycles, national priorities, academic traditions — shaped which paradigms thrived where and when. The current multipolar AI landscape (US models, Chinese open-weights, European regulation) continues this pattern.

## 11. The Role of Games and Benchmarks in AI History [HISTORICAL]

[ESTABLISHED] Games have been AI's most reliable progress engine:

- **Checkers** (Samuel, 1959): first learning program.
- **Chess**: decades of incremental progress culminating in Deep Blue (1997) — symbolic search + evaluation + hardware.
- **Go**: long considered AI's "Mount Everest" — AlphaGo (2016) combined deep learning with MCTS.
- **Poker**: Libratus/Brown (2017) — imperfect-information game theory at superhuman level.
- **StarCraft II**: AlphaStar (2019) — real-time strategy with imperfect information.
- **Dota 2**: OpenAI Five (2019) — team-based real-time control.

Games provide: clear rules, fast evaluation, perfect simulators for training, and measurable progress. They also risk distorting research toward game-specific techniques — though the underlying methods (search, RL, self-play) generalize.

## 12. Hype Cycles and the Sociology of AI [CONTESTED/ESTABLISHED]

[ESTABLISHED] AI history includes recurring hype cycles — periods of inflated expectations followed by disillusionment ("AI winters"). Each cycle follows a pattern: breakthrough → media amplification → overpromising → funding cuts → quiet progress → next breakthrough.

[CONTESTED] Whether current LLM enthusiasm represents a genuine paradigm shift or another hype cycle is debated. Historical precedent suggests both are possible: the technology is real and transformative in specific domains, while claims of imminent AGI repeat a 70-year pattern of overpromising [ESTABLISHED pattern; CONTESTED interpretation].

## 13. The Prehistory in More Detail [HISTORICAL]

Before the term "AI" existed, the intellectual foundations were laid across millennia:

- **Ancient mechanization**: Hero of Alexandria's automata (1st century CE), Al-Jazari's programmable robots (12th century), Jacques de Vaucanson's duck (1739) — early demonstrations that machines could mimic life.
- **Enlightenment mechanism**: La Mettrie's *L'Homme Machine* (1747) — humans as machines; Hobbes' "reasoning is computing" (1651); Descartes' animal-machine distinction (which he used to argue animals lack minds — the first explicit mind/body boundary in AI's ancestry).
- **19th century**: Babbage's Analytical Engine (1837) and Ada Lovelace's notes (1843) — the first general-purpose computer design and the first speculation that it might compose music or solve problems beyond calculation. Lovelace's "analytic engine has no pretensions to originate anything" is often cited as the first statement of the limits-of-computation argument — though her reasoning was about the machine's lack of understanding, not a proof of impossibility.
- **Early 20th century**: Hilbert's program (formalize all mathematics), Gödel's incompleteness theorems (1931 — limits of formal systems), Turing's computability (1936), Church's lambda calculus — establishing both the power and limits of formal reasoning.

[HISTORICAL] These precursors share the conviction that intelligence is formalizable — the premise on which all AI rests, and which the philosophy chapter (Chapter 5) examines critically.

## 14. The Cybernetics Interlude [HISTORICAL]

[HISTORICAL] Between the precursors and the Dartmouth founding, **cybernetics** (Wiener, 1948; Ashby, 1947; McCulloch & Pitts, 1943) offered a parallel vision: intelligence as control and communication in animals and machines, studied through feedback loops rather than symbol manipulation.

Key cybernetic concepts that persist in AI:

- **Feedback**: self-correcting control loops — the basis of control theory, RL, and homeostatic agents.
- **Requisite variety** (Ashby): a controller must have at least as much variety as the system it controls — a fundamental limit on intelligence.
- **Homeostasis**: maintaining stability through feedback — the biological analogue of error correction.
- **Black-box methods**: studying systems by inputs/outputs without internal models — anticipating modern ML's empirical approach.

Cybernetics faded as a distinct field but its ideas permeate AI: reinforcement learning is cybernetic; control theory underlies robotics; the feedback-loop view of agency persists in agent architecture.

## 15. The Expert Systems Boom in Detail [HISTORICAL]

[HISTORICAL] The 1980s expert-systems boom deserves closer examination as AI's first commercial success and failure:

**Successes**:
- DENDRAL: first AI system with commercial deployment — chemical analysis for pharmaceutical companies.
- MYCIN: demonstrated medical diagnosis could match specialists — though never deployed due to liability concerns.
- XCON/R1: saved DEC an estimated $25M/year by configuring VAX orders — the proof that AI could deliver ROI.
- Hundreds of smaller systems in manufacturing, finance, and engineering.

**Failures**:
- **Knowledge acquisition bottleneck**: extracting expertise took years per system.
- **Brittleness**: systems failed outside their narrow domains.
- **Maintenance**: rule bases decayed as domains changed; updating was costly.
- **The Lisp machine collapse**: specialized AI hardware companies (Symbolics, Lisp Machines Inc.) went bankrupt as workstations commoditized.

[HISTORICAL] The boom's collapse taught the field that knowledge engineering doesn't scale — directly motivating the statistical turn. But the expert-systems legacy persists in business rules engines, clinical decision support, and the neuro-symbolic synthesis.

## 16. The Neural Network Thread: From Perceptron to Transformer [HISTORICAL]

The connectionist thread deserves detailed tracing as it became the dominant paradigm:

- **1943**: McCulloch & Pitts — threshold logic units can compute any computable function.
- **1957**: Rosenblatt's perceptron — first trainable neural network; learned weights from examples.
- **1969**: Minsky & Papert's *Perceptrons* — proved single-layer limits (XOR); chilled neural-net research.
- **1986**: Rumelhart, Hinton & Williams — backpropagation algorithm; multi-layer networks learnable.
- **1989-1997**: LeCun's CNNs for digit recognition; recurrent networks; the field stagnated as SVMs and other methods dominated the 1990s-2000s.
- **2012**: AlexNet — deep CNNs + GPUs + ImageNet data; the deep-learning revolution begins.
- **2014-2017**: word2vec, seq2seq, attention, ResNet — representation learning and sequence modeling mature.
- **2017**: Transformer architecture — "Attention Is All You Need"; the architecture underlying all modern LLMs.
- **2018-present**: GPT, BERT, T5, LLaMA — scaling laws discovered; foundation models emerge.

[HISTORICAL] This thread shows paradigm persistence: neural networks were proposed in 1943, marginalized for 40 years, then transformed AI. The enabling factors — compute, data, algorithms — arrived together, suggesting paradigm shifts are often enabling-technology-driven rather than purely conceptual.

## 17. The Symbolic Thread: From Logic Theorist to Knowledge Graphs [HISTORICAL]

The symbolic thread's trajectory:

- **1956**: Logic Theorist, GPS — first AI programs; search + logic.
- **1960s-70s**: theorem proving, game playing, robotics (Shakey).
- **1970s-80s**: expert systems boom — MYCIN, DENDRAL, XCON.
- **1980s-90s**: knowledge representation (frames, semantic networks, description logics); logic programming (Prolog).
- **1990s-2000s**: semantic web, ontologies, knowledge graphs — symbolic AI persists in niche domains.
- **2010s-present**: neuro-symbolic revival — combining neural learning with symbolic reasoning.

[HISTORICAL] Symbolic AI never died — it retreated to domains requiring guarantees (verification, ontologies, planning) while neural methods dominated perception and language. The neuro-symbolic synthesis (Chapter 15) represents their reunion.

## 18. The Statistical Revolution in Detail [HISTORICAL]

[HISTORICAL] The 1990s-2000s statistical turn deserves detailed treatment:

**Key developments**:
- **PAC learning** (Valiant, 1984): rigorous learning theory — probably approximately correct.
- **SVMs** (Vapnik, 1995): maximum margin classification — statistical learning theory applied.
- **Ensemble methods**: bagging (Breiman, 1996), boosting (Freund & Schapire, 1995) — robust practical learners.
- **Probabilistic graphical models**: Bayesian networks (Pearl, 1980s), HMMs — principled uncertainty.
- **Kernel methods**: implicit feature maps — nonlinear learning via linear methods.

**Why it won**: statistical methods offered what symbolic AI lacked — principled learning from data, uncertainty handling, and empirical validation. The "AI winter" of the late 1980s was really a symbolic-AI winter; statistical methods were already growing.

## 19. Conclusion / Synthesis

AI's history is a 2,500-year arc from Leibniz's dream of mechanized reasoning to foundation models that write code and hold conversations. The field's defining feature is not steady accumulation but paradigm revolution: at least four distinct "AI"s have existed — symbolic, connectionist (both eras), statistical, and generative — each with its own assumptions, successes, and failures. The current era combines the statistical learning tradition (representation learning, scaling) with residual symbolic elements (tool use, chain-of-thought prompting, retrieval). Whether the next paradigm integrates these explicitly (neuro-symbolic) or replaces them remains open — an open problem registered in Division 32.

## Cross-References

- Chapter 1 (Concepts and Definitions of AI; AIIS-01-001) — definitional issues that shaped each era.
- Chapter 3 (Theories of Intelligence; AIIS-01-004) — the theoretical frameworks behind each paradigm.
- Chapter 5 (Philosophy of AI; AIIS-01-005) — the "can machines think" debate recurring since Turing.
- Chapter 11 (Problem Solving and Search; AIIS-03-011) — the search methods of the symbolic era, still used inside modern systems (e.g., AlphaGo's tree search).
- Chapter 15 (Hybrid Neuro-Symbolic AI; AIIS-03-015) — the current synthesis attempt of the oscillation pattern.
- Deep learning division chapters — detailed technical history of the 2012–present era.

## References / Further Reading

- McCorduck, P. (2004). *Machines Who Think* (2nd ed.). A.K. Peters.
- Russell, S., & Norvig, P. *Artificial Intelligence: A Modern Approach* (4th ed., 2021), Ch. 1.
- Crevier, D. (1993). *AI: The Tumultuous History of the Search for Artificial Intelligence.* Basic Books.
- Minsky, M., & Papert, S. (1969). *Perceptrons.* MIT Press.
- Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). "Learning representations by back-propagating errors." *Nature*, 323, 533–536.
- Krizhevsky, A., Sutskever, I., & Hinton, G. E. (2012). "ImageNet Classification with Deep Convolutional Neural Networks." *NeurIPS*.
- Vaswani, A., et al. (2017). "Attention Is All You Need." *NeurIPS*.
- Silver, D., et al. (2016). "Mastering the game of Go with deep neural networks and tree search." *Nature*, 529, 484–489.
- Lighthill Report (1973). "Artificial Intelligence: A General Survey."

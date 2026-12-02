---
domain_id: AIIS-32-150
title: Open Problems and Research Agenda — Frontier Questions Across AIIS
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-refcollections
keywords: [open problems, research agenda, grand challenges, AI safety, reasoning, memory, evaluation, future research]
evidence_labels: [ESTABLISHED, EMERGING, HYPOTHESIS, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/32_OPEN_PROBLEMS_RESEARCH_AGENDA/CH150_OPEN_PROBLEMS_RESEARCH_AGENDA.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Open Problems and Research Agenda — Frontier Questions Across AIIS

## Abstract

This chapter consolidates the open problems and research opportunities identified across the AIIS corpus into a structured research agenda. Problems are organized by theme: foundational questions (what intelligence is, whether current architectures can reach it), technical frontiers (reliable reasoning, long-term memory, efficient learning, multimodal understanding, robustness), systems challenges (evaluation, safety, governance, infrastructure), and societal questions (information integrity, inequality, epistemic authority). Each problem is stated with its current status, the evidence bearing on it, and candidate research directions — distinguishing established gaps from speculative possibilities. This synthesis draws on the division chapters (01–24), the specialized subcorpora (25), the reference catalogs (26), the cross-disciplinary analyses (27) and the evaluation/safety literature (21–22). The agenda is deliberately non-prescriptive: it maps where the field's own evidence says progress is needed, contested or uncertain, rather than predicting which problems will yield.

## Keywords

open problems, research agenda, grand challenges, reasoning, memory, alignment, evaluation, robustness, information integrity, future research

## 1. Purpose and Framing

An open problem in AIIS is a question the corpus's evidence identifies as unresolved — not merely unanswered, but actively contested or demonstrably blocking progress. This chapter organizes them by abstraction level: philosophical foundations, algorithmic/architectural capabilities, systems/evaluation, and societal/institutional. The distinction matters because problems at different levels have different tractability profiles — philosophical questions may be unanswerable in principle, technical problems may be hard but bounded, and institutional problems may be governance failures rather than knowledge gaps [ESTABLISHED]. The agenda below marks each item's status and the corpus chapters that develop it.

## 2. Foundational and Philosophical Problems

**What is intelligence, and can it be measured?** — The definition problem persists: rational-agent, computational, biological and social accounts of intelligence diverge, and no consensus metric exists [CONTESTED]. The Turing test's legacy — behavioral indistinguishability as proxy — is challenged by systems that pass informal tests while lacking the properties (understanding, grounding) the test was meant to probe [CONTESTED]. Research directions: operational definitions tied to specific capabilities, cross-species and cross-substrate comparisons, and philosophical work on machine minds (Chapter 142; AIIS-27-142) [EMERGING].

**Can machines understand?** — The symbol-grounding and intentionality debates remain open: whether neural representations have semantic content, whether LLM outputs "mean" anything, and whether understanding requires causal/embodied interaction are unresolved [CONTESTED]. Mechanistic interpretability (Chapter 121) offers a path to evidence but has not settled the philosophical question [EMERGING].

**Machine consciousness** — Whether current or future architectures could support phenomenal experience is speculative [HYPOTHESIS]. Most researchers treat it as orthogonal to capability, but the question has governance implications if machine welfare or moral status ever becomes relevant [CONTESTED].

**The frame problem and commonsense** — Representing what does not change, and acquiring the implicit knowledge humans take for granted, remains a core obstacle to robust reasoning (McCarthy's frame problem; commonsense benchmarks) [ESTABLISHED as open].

## 3. Core Technical Problems

**Reliable reasoning** — LLMs perform well on pattern-matched reasoning benchmarks but fail on multi-step deduction requiring genuine logical inference; whether scaling alone closes this gap is contested [CONTESTED]. Directions: neuro-symbolic integration (Chapter 127), verifiable reasoning, process supervision [EMERGING].

**Long-term memory and continual learning** — Current systems lack persistent, editable, non-interfering memory; catastrophic forgetting and context-window limits constrain long-horizon agents [ESTABLISHED]. Directions: external memory architectures, memory consolidation, continual-learning algorithms, agent memory systems (Chapter 10) [EMERGING].

**Efficient learning** — Deep learning's data hunger contrasts with human sample efficiency; whether architectural or algorithmic innovations can close the gap is open [ESTABLISHED as problem; CONTESTED as solvable].

**Out-of-distribution generalization** — Models degrade under distribution shift; OOD robustness, domain adaptation and causal generalization remain unsolved at scale [ESTABLISHED].

**Multimodal reasoning** — Integrating vision, language, audio and action into coherent reasoning is nascent; current VLMs excel at description but struggle with grounded inference and physical reasoning [EMERGING].

**Causal discovery and inference** — Learning causal structure from observational data and using it for robust prediction/decision-making is theoretically hard and practically immature (Chapter 122) [ESTABLISHED as hard; EMERGING as methods].

**World models** — Learning predictive models of environment dynamics sufficient for planning remains limited; LLM "world models" are shallow compared to requirements for physical commonsense [EMERGING].

**Interpretability at scale** — Mechanistic interpretability has produced verified small-scale discoveries but cannot yet explain frontier-model behavior comprehensively (Chapter 121) [EMERGING].

**Formal verification of learned systems** — Provable guarantees for neural networks (robustness, safety) are limited to small networks or restricted properties; scaling verification is open [ESTABLISHED].

## 4. Systems, Evaluation and Safety Problems

**Evaluation that measures capability, not benchmarks** — Benchmark contamination, saturation and Goodhart effects undermine leaderboard validity (Chapter 139; AIIS-26-139); dynamic, private and capability-based evaluation are needed [EMERGING].

**Agent reliability** — Long-horizon agents fail unpredictably; evaluation of planning, tool use, recovery and coordination lacks mature methodology (Chapter 103; AIIS-21-103) [EMERGING].

**Alignment and control** — Ensuring systems pursue intended goals under deployment pressure, including under distribution shift and strategic behavior, is unsolved; scalable oversight and interpretability are candidate paths [CONTESTED as tractable].

**AI security** — Adversarial robustness, model theft, data poisoning and prompt injection are active attack surfaces with incomplete defenses (Chapter 105) [ESTABLISHED as problem].

**Data infrastructure for trustworthy AI** — Provenance, consent, quality documentation and contamination auditing of training data are immature at web scale [EMERGING].

**Energy and compute sustainability** — Training and inference costs raise environmental and access-equity concerns; efficiency gains partially offset but total demand grows [ESTABLISHED].

## 5. Societal and Information-Integrity Problems

**Misinformation and synthetic media** — Generative systems enable scalable disinformation and deepfakes; detection, provenance (C2PA) and media literacy are partial mitigations [ESTABLISHED as problem; EMERGING as defenses].

**Epistemic authority** — Who/what certifies knowledge when AI systems generate, curate and summarize information? The library/archive tradition's authority-control concepts meet algorithmic curation (Chapter 143) [CONTESTED].

**Inequality and access** — AI benefits concentrate among well-resourced actors; low-resource languages, regions and institutions face widening gaps [ESTABLISHED].

**Labor and institutional adaptation** — How labor markets, education and organizations adapt to AI automation is empirically uncertain [CONTESTED].

**Governance lag** — Regulation (EU AI Act, NIST AI RMF, ISO 42001) trails deployment velocity; effective governance mechanisms for frontier systems are unproven [EMERGING].

**Concentration of capability** — Compute, data and talent concentration in few organizations raises questions of resilience, accountability and democratic control [CONTESTED].

## 6. Research Agenda by Priority

A defensible prioritization, based on the corpus's evidence: (1) **evaluation integrity** — without trustworthy measurement, progress claims are unverifiable [ESTABLISHED need]; (2) **robustness and OOD** — deployment safety depends on it [ESTABLISHED]; (3) **memory and continual learning** — prerequisite for agents and cumulative science [ESTABLISHED]; (4) **interpretability** — prerequisite for trust and safety assurance [EMERGING need]; (5) **causal and world models** — foundation for genuine reasoning [EMERGING]; (6) **low-resource and multilingual coverage** — equity imperative [ESTABLISHED]; (7) **information integrity** — societal stability depends on it [ESTABLISHED]. This ordering reflects tractability and stakes, not predicted breakthroughs.

## 7. Information-Science-Specific Open Problems

The information-science half of AIIS has its own frontier, distinct from the AI half (Divisions 14–18; Chapters 141–143). **Semantic interoperability at scale**: knowledge graphs, ontologies and metadata standards proliferate but remain fragmented; whether a universal semantic layer is achievable — or whether federation beats unification — is open [CONTESTED]. **Automated knowledge organization**: can machines perform classification, cataloging and metadata generation at archival quality? Early results are promising but provenance, context and judgment remain human strengths [EMERGING]. **Provenance and authenticity infrastructure**: ensuring information's origin, integrity and history across synthetic media and AI-generated content is technically and institutionally unsolved [EMERGING]. **Personal and collective knowledge management**: how individuals and organizations build, maintain and query personal knowledge systems in an AI-mediated environment is an emerging research area [EMERGING]. **Information behavior under algorithmic mediation**: how search, recommendation and generative systems reshape seeking, credibility judgment and serendipity is documented but poorly theorized [EMERGING]. **Digital preservation of AI-era records**: preserving models, datasets, prompts and agent trajectories as cultural and scientific records raises novel archival problems [EMERGING]. **Access and equity in information infrastructure**: linguistic, economic and geographic barriers to information access persist and are amplified by AI's concentration [ESTABLISHED].

## 8. Historical Lessons and Cautionary Patterns

The corpus's history chapters (Division 24) document recurring patterns worth encoding in the agenda. **Hype cycles**: expert systems (1980s), neural networks (1990s–2000s), deep learning (2010s) and foundation models (2020s) each followed boom–bust–maturation cycles; current AGI claims warrant the same skepticism until capabilities demonstrate durable, replicable results [HISTORICAL/ESTABLISHED]. **Winter risks**: funding collapses followed overpromising; the current compute-and-capital concentration makes a capability winter potentially more disruptive [CONTESTED]. **Paradigm persistence**: symbolic, statistical and neural paradigms have alternated rather than replaced each other; neuro-symbolic integration (Chapter 127) may be the synthesis rather than the next swing [EMERGING]. **Reproducibility crises**: ML has faced replication failures (e.g., reinforcement-learning variance, benchmark sensitivity); evaluation rigor is the field's ongoing corrective [ESTABLISHED]. **Unintended consequences**: technologies deployed faster than governance frameworks (social media, recommendation systems) produced documented harms; AI deployment velocity suggests similar risks unless evaluation and governance keep pace [ESTABLISHED as historical pattern].

## 9. What Would Count as Progress

The corpus's evidence labels suggest criteria for declaring problems solved or reframed: a reasoning problem is "solved" when systems match human performance on held-out, contamination-free, multi-step tasks with verified correctness; a memory problem when agents retain and edit knowledge across months without catastrophic interference; an alignment problem when oversight mechanisms demonstrably constrain misaligned behavior under stress tests; an evaluation problem when benchmarks resist gaming and predict deployment outcomes [ESTABLISHED as criteria proposals]. Problems that resist such criteria — consciousness, AGI timelines — may be permanently open or require conceptual rather than empirical resolution [CONTESTED].

## 10. Geopolitical and Economic Dimensions

The research agenda has geopolitical structure that pure technical framing misses. **Compute and supply chains**: frontier AI depends on advanced semiconductors, datacenters and energy infrastructure concentrated in a few regions and firms; export controls, supply-chain resilience and energy policy are now AI research constraints, not merely policy context [ESTABLISHED]. **Sovereignty and capability distribution**: nations and blocs pursue AI sovereignty through domestic compute, data and talent policies; whether capability concentration stabilizes or fragments the global research ecosystem is open [CONTESTED]. **AI as economic infrastructure**: foundation models are becoming general-purpose infrastructure with winner-take-most dynamics; the economics of model markets, API pricing and open-vs-proprietary trade-offs shape who can build on AI [EMERGING]. **Labor-market transition**: the pace and distribution of AI-driven labor displacement is empirically uncertain; research on task-level exposure, augmentation vs automation and transition policy is underdeveloped relative to deployment speed [CONTESTED]. **Standards and interoperability**: technical standards (model formats, agent protocols, evaluation harnesses) are emerging as geopolitical leverage points — who writes them shapes who benefits [EMERGING].

## 11. Education, Workforce and Public Understanding

A final agenda cluster concerns human capital and epistemic preparedness. **AI literacy at scale**: populations need enough understanding to use, evaluate and contest AI systems; current education systems are poorly aligned with this need [ESTABLISHED as problem]. **Workforce transition research**: reskilling, human–AI collaboration models and organizational redesign are under-researched relative to automation claims [EMERGING]. **Public understanding of AI capabilities**: surveys show systematic miscalibration — both overestimation (sentience claims) and underestimation (capability in narrow domains) — complicating democratic governance [ESTABLISHED]. **Research-community preparedness**: the field's own reproducibility, peer-review and incentive structures face strain from industrial-scale resources and publication velocity [CONTESTED]. These problems are not peripheral: an AI-literate citizenry and research community are prerequisites for the governance mechanisms the rest of the agenda requires [ESTABLISHED].

## 12. Domain-Specific Open Problems

Beyond the cross-cutting themes, each corpus division carries domain-specific open problems that the agenda should not flatten. **Robotics/embodied AI** (Div 11): sim-to-real transfer, safe human-robot collaboration and long-horizon manipulation remain unsolved; foundation models for robotics are nascent [EMERGING]. **Scientific AI** (Div 23): AI-assisted discovery (hypothesis generation, experiment design) shows promise but lacks validated end-to-end pipelines from prediction to experimental confirmation [EMERGING]. **Low-resource languages** (Div 07/23): most of the world's languages lack the data and evaluation infrastructure for capable NLP; cross-lingual transfer helps but typological diversity challenges uniform solutions [ESTABLISHED as gap]. **Legal and regulatory AI** (Div 22): statutory interpretation, contract analysis and judicial decision-support raise unique accuracy, fairness and accountability requirements [EMERGING]. **Creative and media AI** (Div 23): copyright, authenticity, artist compensation and cultural impact of generative media are unresolved both technically and normatively [CONTESTED]. **Defense and security AI** (Div 23): dual-use risks, autonomous weapons governance and intelligence-analysis reliability are contested domains where the corpus applies its safety framework cautiously [CONTESTED]. These domain problems share the cross-cutting themes — evaluation, robustness, governance — but require domain-specific expertise to address.

## 13. Synthesis: How the Problems Interrelate

The agenda's problems are not independent: evaluation integrity (Section 4) is prerequisite to trusting progress claims on reasoning, memory and alignment; interpretability (Section 3) is prerequisite to both safety assurance and scientific understanding of what models learn; data infrastructure (Section 4) underpins both capability and equity; and societal problems (Section 5) determine whether technical solutions can be deployed responsibly. The cross-disciplinary chapters (141–143) remind that the hardest problems sit at boundaries — between AI and its host disciplines — where neither field's methods alone suffice. A research program that addresses these problems in isolation risks solving the tractable ones while the coupled, systemic ones remain. The corpus's structure — divisions for depth, subcorpora for specialization, reference catalogs for grounding, cross-disciplinary chapters for integration, and this agenda for synthesis — is designed to support exactly this integrated view.

## 14. Cross-Cutting Research Methodologies

Several methodological directions recur across the agenda and deserve coordinated investment. **Mechanistic interpretability at scale**: reverse-engineering model internals sufficiently to predict and constrain behavior — the current bottleneck is scaling verified circuit analysis beyond toy models [EMERGING]. **Formal methods for learned systems**: neural network verification, property-based testing and abstract interpretation offer paths to guarantees but remain computationally limited [ESTABLISHED as hard]. **Causal and counterfactual evaluation**: moving benchmarks from observational accuracy to interventional correctness — does the system do the right thing when the world changes? [EMERGING]. **Longitudinal and deployment-based evaluation**: studying systems over months in real environments rather than single-shot benchmarks; agentic benchmarks (SWE-bench, WebArena, OSWorld) are early steps [EMERGING]. **Adversarial and red-team methodologies**: systematic stress-testing for safety, security and robustness claims [ESTABLISHED]. **Interdisciplinary collaboration infrastructure**: the cross-disciplinary chapters (141–143) show that the hardest problems sit at discipline boundaries; funding and institutional structures that reward such collaboration remain inadequate [CONTESTED]. **Open science and reproducibility**: open weights, open data, open evaluation and pre-registration adapted to ML's iterative culture [ESTABLISHED as need].

## 15. Emerging Problem Areas Not Yet in the Canonical Agenda

### 15.1 AI evaluation of AI systems

A meta-problem that has emerged with frontier models is the use of AI systems to evaluate other AI systems: LLM-as-judge for open-ended outputs, AI-generated test cases for robustness evaluation, AI-assisted red-teaming, and automated interpretability analysis [EMERGING]. This creates a recursive dependency: if evaluators are themselves imperfect and potentially manipulable, evaluation integrity depends on the very capabilities under assessment [CONTESTED]. The documented failure modes include judge-model biases (preference for longer, more confident-sounding answers), sycophancy transfer (evaluators rewarding agreeable outputs), and adversarial exploitation (systems that detect and game evaluators) [ESTABLISHED/CONTESTED]. The research agenda here includes: calibration of AI judges against human experts, ensembles of diverse evaluators, adversarially robust evaluation protocols, and formal guarantees where feasible [EMERGING].

### 15.2 The energy–compute–capability trilemma

The interaction between AI capability and physical resource constraints is an under-researched open problem: training frontier models consumes energy measured in gigawatt-hours; inference at scale consumes comparable energy annually; and the growth trajectory of both is steep [ESTABLISHED]. The open questions are: whether algorithmic efficiency gains can outpace capability-driven compute demands; whether specialized hardware (Chapter 119) can break the energy–performance coupling; whether model architectures can be designed for energy-proportional inference; and how energy constraints should factor into capability forecasts and governance decisions [CONTESTED]. The "Green AI" research program (Schwartz et al. 2020) established efficiency as a first-class research objective; the deeper problem of aligning capability progress with planetary boundaries remains open [EMERGING].

### 15.3 AI-mediated knowledge production and the epistemic commons

AI systems are increasingly used to produce, curate, and evaluate knowledge — scientific literature, legal documents, technical documentation, educational content — creating an epistemic-commons problem: when both producers and consumers of knowledge are AI-mediated, the verification and provenance infrastructure must evolve accordingly [EMERGING]. The open problems include: provenance standards for AI-generated knowledge claims, detection of AI-generated misinformation at scale, the epistemic effects of synthetic content saturation on public discourse, and the governance of knowledge commons when AI systems intermediate access [CONTESTED]. This connects to Chapter 109's information-integrity analysis and Chapter 143's information-science perspective.

### 15.4 Cross-border data and model flows

The global distribution of AI capability creates a governance problem that is neither purely technical nor purely legal: models trained on data from one jurisdiction are deployed in another; compute infrastructure crosses borders; and regulatory regimes (EU AI Act, U.S. export controls, China's algorithm registry) create a fragmented compliance landscape [CONTESTED]. The open research questions include: technical mechanisms for jurisdictional compliance (data residency, model partitioning, federated governance); the economics of regulatory arbitrage; and the geopolitical dynamics of AI capability concentration [CONTESTED]. This connects to Chapter 109's global-governance analysis and Chapter 150's own Section 10 (geopolitical dimensions).

### 15.5 Long-term institutional adaptability

Perhaps the deepest open problem is whether human institutions — legal systems, educational systems, scientific communities, democratic processes — can adapt quickly enough to AI-driven change [CONTESTED]. Historical precedent suggests institutional adaptation lags technological change by decades; the question is whether AI's pace exceeds the adaptive capacity of the institutions that must govern it [CONTESTED]. The research agenda here is genuinely interdisciplinary: organizational theory, political science, science and technology studies, and foresight methodologies all contribute, but no single discipline owns the problem [EMERGING].

### 15.6 The problem of AI-accelerated scientific discovery

AI's application to science itself creates a recursive research problem: AI systems are being used to accelerate discovery in domains (protein folding, materials science, drug discovery) while simultaneously raising questions about the reliability of AI-generated scientific knowledge [EMERGING]. The open problems include: how to verify AI-generated hypotheses when the underlying reasoning is opaque; how to integrate AI-generated findings into the scientific record without overwhelming peer review; how to maintain scientific skepticism when AI outputs are fluent and confident; and how to allocate credit when AI systems contribute substantively to discoveries [CONTESTED]. This connects to Chapter 110's scientific-AI analysis and Chapter 126's dedicated treatment.

### 15.7 The problem of long-term value lock-in

A subtle but consequential open problem is *value lock-in*: the tendency of deployed AI systems to encode the values, assumptions, and priorities of their creators in ways that become self-reinforcing over time [CONTESTED]. Training data embeds historical biases; reward models encode designer preferences; and deployment contexts shape which behaviors are reinforced — creating systems whose "values" are path-dependent and difficult to change [CONTESTED]. The research agenda includes: techniques for value auditing and revision; governance mechanisms for value change; and the philosophical question of whether AI systems can be said to have values at all in the relevant sense [CONTESTED]. This connects to Chapter 106's ethical foundations and Chapter 104's alignment research.

### 15.8 The problem of the "jagged frontier" and uneven capability

Current AI systems exhibit highly uneven capabilities — excellent at some tasks while failing at superficially similar ones — a "jagged frontier" that complicates both deployment and evaluation [ESTABLISHED/CONTESTED]. The open problems include: predicting where the frontier is jagged versus smooth for a given system; designing interfaces that communicate capability boundaries to users; and developing evaluation methods that map capability landscapes rather than measuring single-task performance [EMERGING]. The deeper question — whether jaggedness is a temporary artifact of current architectures or a fundamental property of learned systems — remains open [CONTESTED].

### 15.9 The problem of AI-mediated decision documentation

A practical but under-researched problem is the documentation and auditability of AI-mediated decisions: when AI systems influence or make decisions in high-stakes contexts (hiring, lending, medical triage, criminal justice), the record of *why* a decision was made may be incomplete, misleading, or absent [ESTABLISHED]. The open problems include: standards for decision documentation that capture model version, input features, confidence scores, and human overrides; methods for reconstructing decision rationale after the fact; and governance frameworks that make documentation legally meaningful [EMERGING]. This connects to Chapter 106's responsibility-gap analysis, Chapter 109's regulatory discussion, and Chapter 114's safety-critical deployment concerns.

### 15.10 The problem of AI literacy as a moving target

Public and professional AI literacy is itself a moving target: what constitutes adequate understanding of AI systems changes as capabilities evolve, and the gap between expert and public understanding widens [CONTESTED]. The open problems include: defining AI-literacy standards that remain meaningful across capability levels; designing education that teaches *epistemic humility* about AI rather than specific technical facts that will be obsolete; and developing institutional mechanisms for continuous public education as AI evolves [EMERGING]. This connects to Chapter 111's education analysis and Chapter 109's governance discussion.

The cumulative picture across §15.1–15.10 is that the research agenda extends beyond the canonical technical problems to encompass institutional, epistemic, and societal challenges that are equally consequential but less well-defined. The emerging problem areas — AI-evaluated AI, energy–compute–capability trilemma, epistemic commons, cross-border flows, institutional adaptability, AI-accelerated science, value lock-in, jagged frontiers, decision documentation, and AI literacy — represent the frontier of the field's self-understanding: not just what AI can do, but how we can know, govern, and live with what it does [ESTABLISHED]. This connects to Chapter 120's scenario analysis and the corpus's cross-disciplinary chapters.

For the corpus reader, this agenda is best understood as a map of the field's self-identified frontier: the problems listed here are not merely technical challenges but institutional, epistemic, and societal questions that will determine whether AI's potential is realized responsibly or squandered through neglect [ESTABLISHED]. The research priorities in Section 6 provide a rough ordering; the emergent problem areas in Section 15 remind that the agenda itself is evolving as the field matures [EMERGING].

## Conclusion / Synthesis

The AIIS research agenda is vast but structured: foundational questions frame what the field is trying to build; technical problems determine whether it can be built reliably; systems problems determine whether it can be evaluated and governed; societal problems determine whether it should be deployed as built. The corpus's chapters document where each stands — this chapter maps the frontier.

## Cross-References

- Chapter 121 (Explainable AI; AIIS-25-121) — interpretability frontier
- Chapter 122 (Causal AI; AIIS-25-122) — causal reasoning frontier
- Chapter 126 (Scientific AI; AIIS-25-126) — AI-for-science frontier
- Chapter 104–105 (Safety/Security; AIIS-21-104/105) — safety frontier
- Chapter 139 (Datasets/Benchmarks; AIIS-26-139) — evaluation frontier
- Chapters 141–143 (Cross-disciplinary; AIIS-27-141/142/143) — disciplinary frontiers

## References / Further Reading

- Bender, E. M. et al. (2021). "On the Dangers of Stochastic Parrots." FAccT 2021.
- Marcus, G. (2020). "The Next Decade in AI." arXiv:2002.06177.
- Lake, B. M. et al. (2017). "Building Machines That Learn and Think Like People." BBS 40.
- Mitchell, M. (2021). "Why AI is Harder Than We Think." arXiv:2104.12871.
- Hendrycks, D. et al. (2021). "Unsolved Problems in ML Safety." arXiv:2109.13916.
- LeCun, Y. (2022). "A Path Towards Autonomous Machine Intelligence." OpenReview.
- Bommasani, R. et al. (2021). "On the Opportunities and Risks of Foundation Models." arXiv:2108.07258.
- Amodei, D. et al. (2016). "Concrete Problems in AI Safety." arXiv:1606.06565.
- Schwartz, R. et al. (2020). "Green AI." *Communications of the ACM*.
- Strubell, E. et al. (2019). "Energy and policy considerations for deep learning in NLP." *ACL*.
- Patterson, D. et al. (2021). "Carbon emissions and large neural network training." *arXiv*.
- Mitchell, M. et al. (2023). "AI risk management should be independent, accountable, and resilient." *arXiv*.
- Whittaker, M. et al. (2018). "AI now report 2018." AI Now Institute.
- Selbst, A. D. et al. (2019). "Fairness and abstraction in sociotechnical systems." *FAT*.
- Barocas, S. et al. (2023). "Discrimination and AI." *Annual Review of Sociology*.

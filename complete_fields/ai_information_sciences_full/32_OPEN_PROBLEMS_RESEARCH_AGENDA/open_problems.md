---
domain_id: AIIS-32-OPEN-PROBLEMS
title: Open Problems and Research Agenda
author_agent: agent-support-collections
status: draft
created: 2026-11-29
last_updated: 2026-11-29
keywords: [open problems, research agenda, limitations, future directions]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/32_OPEN_PROBLEMS_RESEARCH_AGENDA/open_problems.md
document_type: document
last_reviewed: 2026-11-29
---

# Open Problems and Research Agenda

Organized by division. Each section lists **known** results, **uncertain** claims, **untested** assumptions, **limitations**, and **research paths**. Items are evidence-aware: contested claims are marked; speculation is labeled. This is a seed agenda — it will be refined as chapters mature.

---

## Division 01 — Foundations of AI and Intelligence

**Known.** The definition of "intelligence" remains unsettled after 70 years — the field operates with operational definitions (rational agency, learning ability, task performance) rather consensual ones. The Turing test is widely considered an inadequate measure of understanding or general intelligence, though no replacement has achieved consensus. [ESTABLISHED]

**Uncertain/Contested.** Whether current LLMs exhibit "understanding," "reasoning," or "world models" is actively disputed — arguments range from sophisticated statistical pattern-matching critiques (Mahowald et al., 2024) to claims of emergent cognitive capacities. No agreed-upon test distinguishes the positions. [CONTESTED]

**Untested.** Claims that scaling alone will produce general intelligence; claims that current architectures have hit fundamental limits; claims that alternative paradigms (neuro-symbolic, embodied) are necessary prerequisites. [HYPOTHESIS]

**Limitations.** "General intelligence" lacks operational definition; "consciousness" and "understanding" lack agreed tests; philosophical questions (intentionality, meaning, agency) resist empirical resolution.

**Research paths.** Operational definitions of generality; cross-domain transfer benchmarks that resist memorization; cognitive-science-inspired evaluation of understanding vs. performance; philosophical work on machine intentionality and meaning.

---

## Division 02 — Mathematical and Computational Foundations

**Known.** Computational complexity bounds (P vs NP and relatives) remain unresolved; they constrain what is efficiently computable but don't predict practical ML difficulty. Statistical learning theory provides generalization bounds that are often too loose to explain deep learning's empirical success. [ESTABLISHED]

**Uncertain.** Why overparameterized networks generalize despite classical bias-variance predictions; the geometry of neural loss landscapes; the sample complexity of transformers vs. classical bounds. [EMERGING]

**Untested.** Whether neural networks implicitly learn algorithms matching hand-designed ones; whether gradient descent has provable convergence guarantees for realistic non-convex objectives at scale.

**Limitations.** SLT bounds are vacuous for modern networks; numerical stability at extreme scale is empirical, not proven; information-geometric methods are underexplored relative to their potential.

**Research paths.** Tighter generalization theory for overparameterized models; neural tangent kernel and mean-field limits; loss-landscape geometry; algorithmic information-theoretic accounts of learning.

---

## Division 04 — Machine Learning

**Known.** Distribution shift remains the dominant real-world failure mode: models trained on historical data degrade under temporal, geographic, and adversarial shift. Fairness criteria provably conflict with each other (impossibility results). Causal inference from observational data requires untestable assumptions. [ESTABLISHED]

**Uncertain.** Whether foundation-model embeddings transfer fairly across domains; whether causal discovery algorithms scale to real-world complexity; whether continual learning can avoid catastrophic forgetting at LLM scale. [EMERGING]

**Untested.** Robustness guarantees against adaptive adversaries; certified fairness under intersectional demographics; causal ML under distribution shift.

**Limitations.** No free lunch in learning; label noise and selection bias are endemic; interpretability methods provide post-hoc explanations, not causal accounts.

**Research paths.** Domain generalization and invariant risk minimization; causally robust ML; continual/lifelong learning without replay; uncertainty quantification that survives distribution shift.

---

## Division 05 — Deep Learning and Neural Networks

**Known.** Transformers dominate sequence and increasingly vision tasks; scaling laws predict loss reduction but not capability emergence. Mechanistic interpretability has identified real circuits (induction heads, IOI circuits) but coverage is partial. [ESTABLISHED]

**Uncertain.** Whether sparse autoencoders recover "true" features or artifacts; whether transformers will be superseded by state-space models or hybrid architectures; whether grokking and phase transitions reveal fundamental learning mechanisms. [EMERGING]

**Untested.** Neural network verification at scale; provable robustness to adversarial perturbations for large models; theoretical accounts of in-context learning.

**Limitations.** Interpretability is partial and contested; memorization vs. generalization boundary is unclear; adversarial vulnerability persists despite defenses.

**Research paths.** Scalable interpretability (automated circuit discovery); neural architecture search informed by theory; biologically plausible alternatives; formal verification for safety-critical deployment.

---

## Division 06 — Generative AI and Foundation Models

**Known.** Hallucination is a well-documented, unresolved failure mode: LLMs generate plausible falsehoods confidently. Model collapse from recursive synthetic training is demonstrated in theory and small-scale experiments. Scaling laws predict capability gains but not reliability. [ESTABLISHED]

**Uncertain.** Whether RLHF produces genuine alignment or sophisticated impression management; whether inference-time compute scaling (chain-of-thought, search) substitutes for training scale; whether multimodal models achieve genuine cross-modal reasoning or sophisticated pattern-matching. [CONTESTED]

**Untested.** Long-horizon agentic reliability; memory consolidation across sessions; whether world models emerge from next-token prediction alone.

**Limitations.** Context windows remain finite and attention degrades over long contexts; factuality is not guaranteed by retrieval alone; energy cost of training is substantial and growing.

**Research paths.** Faithfulness guarantees for RAG; calibrated uncertainty in generation; agentic architectures with verifiable intermediate steps; efficient architectures (sparse, MoE) that reduce cost without capability loss.

---

## Division 07 — NLP and Speech

**Known.** Low-resource languages remain dramatically underserved — performance disparities of 10–100x between high and low-resource languages are documented. ASR accuracy varies widely by dialect, accent, and channel. Machine translation quality for morphologically rich and low-resource languages lags high-resource pairs. [ESTABLISHED]

**Uncertain.** Whether LLMs achieve human-level pragmatic understanding (irony, implicature, cultural context); whether speech models handle emotional prosody and speaker intent robustly. [CONTESTED]

**Untested.** Cross-lingual transfer to truly unseen languages; dialect fairness in production ASR; multilingual alignment across typologically distant languages.

**Limitations.** Tokenization disadvantages for non-Latin scripts; cultural bias in training corpora; code-switching remains poorly handled.

**Research paths.** Low-resource data augmentation; dialect-aware ASR; culturally grounded evaluation; typology-informed multilingual architectures.

---

## Division 08 — Computer Vision and Perception

**Known.** Distribution shift and adversarial perturbations degrade vision models reliably; benchmark saturation (ImageNet, COCO) masks real-world brittleness. 3D reconstruction (NeRF, Gaussian splatting) works well for static scenes but struggles with dynamics and sparse views. [ESTABLISHED]

**Uncertain.** Whether vision transformers match CNNs' data efficiency; whether generative models can replace discriminative ones for perception tasks; whether embodied vision requires fundamentally different architectures. [EMERGING]

**Untested.** Out-of-distribution detection guarantees; few-shot adaptation to novel object categories; robust 3D scene understanding under occlusion.

**Limitations.** Adversarial examples remain unsolved; medical imaging generalization gaps documented (see case study); video understanding lags image understanding.

**Research paths.** Robust representation learning; neuro-symbolic perception; active vision and embodied perception; evaluation beyond static benchmarks.

---

## Division 09 — Knowledge Representation and Reasoning

**Known.** Knowledge graphs scale to billions of triples but construction, entity resolution, and schema alignment remain labor-intensive. OWL reasoning is decidable but doesn't scale to web-sized ontologies. Hybrid neuro-symbolic systems show promise but lack principled integration. [ESTABLISHED]

**Uncertain.** Whether LLMs can serve as knowledge bases (they memorize but don't reliably retrieve); whether graph embeddings capture relational semantics faithfully; whether neuro-symbolic integration will scale. [EMERGING]

**Untested.** Temporal and causal reasoning over KGs at scale; commonsense knowledge acquisition; knowledge graph completion under distribution shift.

**Limitations.** KG coverage is sparse and biased toward Western/English entities; reasoning over incomplete KGs produces confident errors; provenance tracking is immature.

**Research paths.** Automated KG construction and validation; temporal/causal KG reasoning; LLM-KG hybrid architectures; provenance-aware knowledge systems.

---

## Division 10 — Autonomous Agents and Multi-Agent Systems

**Known.** LLM-based agents handle short-horizon tool use but degrade on long-horizon tasks; multi-agent coordination shows emergent behaviors but also emergent failures. Agent memory is fragmented across sessions. [ESTABLISHED]

**Uncertain.** Whether agent societies develop stable conventions; whether emergent coordination requires explicit mechanisms or arises from scaling; whether agent evaluation can capture long-horizon reliability. [EMERGING]

**Untested.** Robust agent behavior under adversarial manipulation; agent alignment when agents pursue instrumental sub-goals; multi-agent safety under conflicting objectives.

**Limitations.** Context windows constrain agent memory; tool-use reliability is brittle; agents lack persistent identity and goals across sessions.

**Research paths.** Agent memory architectures; verifiable agent planning; multi-agent protocol standards; long-horizon evaluation benchmarks; agent governance frameworks.

---

## Division 11 — Robotics and Embodied Intelligence

**Known.** Sim-to-real transfer remains unreliable; robots excel at structured tasks but struggle with open-world generalization. Foundation models for robotics (RT-2, π0) show promise but lack the reliability needed for unsupervised deployment. [ESTABLISHED]

**Uncertain.** Whether world models can enable real-world planning without extensive real-world data; whether embodied cognition requires architectural innovations beyond transformers. [EMERGING]

**Untested.** Dexterous manipulation at human level; robust navigation in unstructured environments; robot learning without simulation.

**Limitations.** Data scarcity for physical interaction; safety certification for learning-based controllers; energy and hardware constraints.

**Research paths.** Sim-to-real domain randomization; robot foundation models; tactile and multimodal sensing; safe learning-based control; developmental robotics.

---

## Division 13 — Data Science and Knowledge Discovery

**Known.** Data quality issues (missingness, bias, leakage) cause more model failures than algorithm choice. Reproducibility crisis affects ML research — many published results don't replicate. Data governance is often retrofitted rather than designed in. [ESTABLISHED]

**Uncertain.** Whether synthetic data can replace real data for training; whether automated feature engineering (AutoML) matches expert feature design; whether causal discovery scales to high-dimensional data. [EMERGING]

**Untested.** Data valuation and provenance at scale; federated learning under realistic non-IID conditions; privacy-preserving analytics that preserve utility.

**Limitations.** Label quality is often the bottleneck; dataset documentation is inconsistent; benchmark datasets age and leak into training corpora.

**Research paths.** Data-centric AI (quality over quantity); reproducible pipelines; data documentation standards; privacy-preserving ML; automated data cleaning and validation.

---

## Division 14 — Information Theory and Information Science

**Known.** Classical information theory (Shannon) is mature; algorithmic information theory provides elegant foundations but limited practical algorithms. Semantic information theory lacks consensus definitions. [ESTABLISHED]

**Uncertain.** Whether information-theoretic measures capture relevance in IR; whether semantic information can be quantified rigorously; whether quantum information theory will impact classical AI. [CONTESTED]

**Untested.** Information bottleneck applications to deep learning interpretability; rate-distortion theory for generative models; information-geometric approaches to representation learning.

**Limitations.** Shannon's theory ignores meaning; semantic/pragmatic information lacks formal grounding; information measures don't capture user context or value.

**Research paths.** Semantic information measures; information-theoretic interpretability; rate-distortion for compression generative models; information geometry for neural networks.

---

## Division 15 — Information Organization and Knowledge Structures

**Known.** Classification systems (DDC, LCC, UDC) are mature but struggle with interdisciplinary and emerging topics. Metadata standards proliferate without full interoperability. Linked data adoption is partial — many institutions publish but few consume at scale. [ESTABLISHED]

**Uncertain.** Whether ontologies scale to web-wide knowledge organization; whether folksonomies complement or conflict with controlled vocabularies; whether AI can automate classification without quality loss. [EMERGING]

**Untested.** Automated ontology alignment at scale; dynamic classification that adapts to emerging fields; multilingual knowledge organization.

**Limitations.** Classification reflects historical biases; metadata creation is labor-intensive; semantic interoperability remains aspirational.

**Research paths.** Automated classification and indexing; ontology learning from text; crosswalk and alignment tools; AI-assisted cataloging; linked-data quality assessment.

---

## Division 16 — Information Retrieval and Search

**Known.** Dense retrieval and hybrid sparse-dense systems outperform either alone; BM25 remains a durable baseline. Neural IR improves semantic matching but struggles with exact-match and rare-term queries. Conversational search and RAG are converging but introduce hallucination risk. [ESTABLISHED]

**Uncertain.** Whether LLMs can replace traditional IR components entirely; whether retrieval quality can be measured without human judgments; whether personalized search improves or harms information diversity. [CONTESTED]

**Untested.** Retrieval under adversarial queries; cross-lingual retrieval at scale; retrieval-augmented reasoning over multi-hop queries.

**Limitations.** Evaluation relies on human judgments that don't scale; benchmark datasets age; click-based signals reinforce popularity bias.

**Research paths.** Hybrid retrieval architectures; retrieval evaluation without judgments; conversational search evaluation; personalized IR that preserves diversity; adversarially robust retrieval.

---

## Division 17 — Databases and Information Systems

**Known.** CAP theorem constraints are fundamental; distributed transactions remain complex; vector databases are immature relative to relational systems. Data lake quality problems ("data swamps") are widespread. [ESTABLISHED]

**Uncertain.** Whether lakehouse architectures resolve data quality issues; whether vector search will merge with traditional indexing; whether ML can automate database tuning and optimization. [EMERGING]

**Untested.** Consistency guarantees for distributed ML pipelines; query optimization for hybrid relational-vector workloads; data contracts at scale.

**Limitations.** Schema evolution is painful; data lineage is often incomplete; real-time analytics tradeoffs remain unresolved.

**Research paths.** Unified relational-vector databases; automated data quality monitoring; ML-driven query optimization; data contracts and governance automation.

---

## Division 18 — Knowledge Management and Digital Libraries

**Known.** Tacit knowledge remains difficult to capture; knowledge management systems often fail due to adoption, not technology. Digital preservation faces format obsolescence and funding challenges. Open access adoption is uneven across disciplines and countries. [ESTABLISHED]

**Uncertain.** Whether AI can automate knowledge extraction without quality loss; whether institutional repositories will achieve critical mass; whether preprint culture improves or harms scientific quality. [CONTESTED]

**Untested.** AI-assisted metadata generation at scale; automated knowledge graph construction from library collections; preservation of AI-generated content.

**Limitations.** Knowledge silos persist; metadata quality is inconsistent; digital preservation lacks sustainable funding models.

**Research paths.** AI-assisted cataloging and metadata; automated knowledge extraction; digital preservation automation; open science infrastructure; knowledge lifecycle management.

---

## Division 19 — HCI and Human-Centered AI

**Known.** Trust calibration is a persistent problem — users over-trust or under-trust AI systems. Automation bias degrades human performance in oversight roles. Explainability doesn't always improve appropriate reliance. [ESTABLISHED]

**Uncertain.** Whether AI assistants improve or degrade learning and skill development; whether multimodal interfaces reduce cognitive load; whether accessibility gains from AI outweigh new barriers. [CONTESTED]

**Untested.** Long-term effects of AI-assisted work on expertise; appropriate reliance in high-stakes domains; inclusive design for AI systems across ability levels.

**Limitations.** Usability evaluation methods lag AI system complexity; trust is multidimensional and context-dependent; accessibility standards don't fully cover AI interactions.

**Research paths.** Trust calibration interfaces; human-AI teaming evaluation; accessible AI design; long-term skill impact studies; participatory design for AI.

---

## Division 20 — AI Infrastructure and Systems Engineering

**Known.** Inference costs are substantial and growing; energy consumption of large models is significant. MLOps practices are immature relative to software engineering. Model versioning and reproducibility remain challenging. [ESTABLISHED]

**Uncertain.** Whether edge AI will reduce cloud dependency; whether specialized hardware (TPUs, neuromorphic) will disrupt GPU dominance; whether inference optimization techniques generalize across model families. [EMERGING]

**Untested.** Carbon-aware scheduling; energy-proportional computing for ML; federated inference at scale; sustainable AI infrastructure.

**Limitations.** Vendor lock-in is common; debugging ML systems is hard; cost optimization trades off against quality unpredictably.

**Research paths.** Efficient architectures; carbon-aware scheduling; open-source inference stacks; energy-proportional AI; ML system observability.

---

## Division 21 — AI Evaluation, Reliability and Safety

**Known.** Benchmark saturation and contamination undermine evaluation validity; LLM-as-judge introduces its own biases; red-teaming is necessary but not sufficient for safety assurance. Formal verification scales poorly to large models. [ESTABLISHED]

**Uncertain.** Whether current safety techniques (RLHF, constitutional AI) scale to more capable systems; whether interpretability will yield actionable safety guarantees; whether evaluation can keep pace with deployment. [EMERGING]

**Untested.** Long-term safety of autonomous agents; specification gaming detection; deceptive alignment detection; safety cases for foundation models.

**Limitations.** Evaluation is expensive and slow; benchmarks don't measure real-world deployment safety; safety claims are often vendor-asserted.

**Research paths.** Scalable evaluation; mechanistic interpretability for safety; formal methods for ML; safety cases and assurance frameworks; adversarial robustness certification.

---

## Division 22 — AI Ethics, Law and Governance

**Known.** Algorithmic fairness criteria conflict with each other; privacy regulations (GDPR) constrain AI data practices; liability for AI harms is legally unsettled. AI Act implementation is ongoing with unresolved interpretive questions. [ESTABLISHED]

**Uncertain.** Whether self-regulation suffices for frontier AI; whether international governance cooperation is achievable; whether AI will automate bias at scale faster than detection. [CONTESTED]

**Untested.** Liability frameworks for autonomous agents; cross-border data governance; AI in criminal justice and immigration; algorithmic accountability mechanisms.

**Limitations.** Law lags technology; fairness metrics don't capture lived experience; governance frameworks are voluntary or regionally fragmented.

**Research paths.** Algorithmic accountability; privacy-preserving ML; AI impact assessment methods; international AI governance; algorithmic discrimination law.

---

## Division 23 — Applied AI and Domain Intelligence

**Known.** Medical AI shows lab-to-field generalization gaps; autonomous vehicles remain geographically constrained; educational AI shows mixed results on learning outcomes. Domain-specific AI succeeds where data is abundant and tasks are well-defined. [ESTABLISHED]

**Uncertain.** Whether AI will transform science (AlphaFold as precedent) or remain assistive; whether AI in education improves or harms learning; whether AI-driven drug discovery will deliver approved therapies at scale. [CONTESTED]

**Untested.** AI for climate modeling at operational scale; AI-driven materials discovery; AI in low-resource agricultural contexts; AI for public health surveillance.

**Limitations.** Domain expertise integration is often superficial; evaluation metrics don't capture domain-specific value; deployment contexts vary wildly.

**Research paths.** Domain-specific foundation models; human-AI collaboration in science; AI for global health; trustworthy AI in high-stakes domains; domain-adaptive evaluation.

---

## Division 24 — Research Frontiers and Future Directions

**Known.** AGI definitions and timelines are contested; current AI capabilities are narrow despite impressive benchmarks. Neuromorphic and quantum ML are early-stage with unclear timelines. [ESTABLISHED, CONTESTED]

**Uncertain.** Whether scaling continues to yield emergent capabilities; whether alternative paradigms will prove necessary; whether AI will automate AI research (recursive self-improvement). [HYPOTHESIS]

**Untested.** Artificial superintelligence (speculative); brain-computer interfaces for AI; artificial life and open-ended evolution; AI alignment for systems more capable than current models.

**Limitations.** Long-term predictions are inherently uncertain; safety concerns scale with capability; governance frameworks lag technical development.

**Research paths.** AGI evaluation and forecasting; AI safety and alignment for advanced systems; neuromorphic computing; quantum ML; AI governance for transformative AI; long-term AI impact assessment.

---

## Cross-Cutting Open Problems

These transcend individual divisions:

1. **Evaluation crisis** — benchmarks saturate, leak, and don't measure deployment-relevant capabilities; no consensus on what "good" means for general-purpose AI.
2. **Reliability and robustness** — adversarial vulnerability, distribution shift, and hallucination persist across all model classes.
3. **Interpretability vs. performance** — the most capable systems are the least interpretable; whether this tradeoff is fundamental is unresolved.
4. **Data quality and governance** — the bottleneck is increasingly data, not algorithms; provenance, quality, and rights management lag practice.
5. **Human-AI collaboration** — the optimal division of labor between humans and AI is task-dependent and poorly understood; automation bias and deskilling are documented risks.
6. **Energy and sustainability** — AI compute growth raises environmental concerns; efficiency gains are outpaced by demand growth.
7. **Concentration of power** — foundation-model development is concentrated in a few organizations; implications for competition, innovation, and governance are unresolved.
8. **Long-term safety** — alignment, control, and oversight for systems more capable than current models remain open research problems with no consensus solutions.

---

## How to Use This Document

- Each division section maps to corpus chapters; update as chapters mature with specific chapter references.
- Items marked `[CONTESTED]` require balanced treatment in chapters — present multiple positions with evidence.
- Items marked `[HYPOTHESIS]` should be clearly labeled as speculation, not established results.
- This is a living document — add new open problems as they emerge; remove resolved ones with citations.

---
domain_id: AIIS-24-117
title: Emerging AI Directions — AGI, ASI, World Models, Causal Reasoning, Neuro-Symbolic AI, and Self-Improvement
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div22-24-retry
keywords: [AGI, ASI, world models, causal inference, neuro-symbolic AI, self-improving AI, continual learning, autonomous research, reasoning architectures]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HYPOTHESIS]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/24_RESEARCH_FRONTIERS_HISTORY_FUTURE/CH117_EMERGING_AI_DIRECTIONS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Emerging AI Directions — AGI, ASI, World Models, Causal Reasoning, Neuro-Symbolic AI, and Self-Improvement

## Abstract

This chapter surveys the research frontiers most likely to determine AI's trajectory over the next decade: the contested paths toward **artificial general intelligence (AGI)** and **artificial superintelligence (ASI)**; the emergence of **world models** — systems that learn internal representations of environment dynamics for planning and imagination; **causal reasoning** — moving beyond correlation to intervention and counterfactual inference; **neuro-symbolic AI** — hybrid architectures combining neural pattern recognition with symbolic logic and reasoning; **self-improving AI** — systems that modify their own architectures, objectives, or training processes; and **autonomous AI research** — systems that conduct scientific research themselves. Each direction is assessed for its technical promise, current maturity, and the contested claims surrounding it. We distinguish clearly between established capabilities, emerging research directions, and speculative hypotheses — recognizing that the most transformative possibilities (recursive self-improvement, AGI timelines) are also the most uncertain [CONTESTED]. This chapter connects to Chapter 116 (history), Chapter 118 (information science frontiers), Chapter 119 (new computing paradigms), and Chapter 120 (open problems and future scenarios).

## Keywords

AGI, ASI, world models, causal inference, neuro-symbolic AI, self-improving AI, continual learning, autonomous research, reasoning architectures

## 1. Introduction: The Frontier Landscape

AI research in the 2020s is defined by a paradox: unprecedented capability gains alongside persistent fundamental limitations [ESTABLISHED]. Large language models exhibit remarkable reasoning, coding, and knowledge capabilities, yet fail at tasks requiring reliable multi-step logic, physical intuition, causal understanding, and sustained goal-directed behavior [ESTABLISHED]. The research frontiers surveyed in this chapter represent different bets on how to close this gap — through scale, architecture, embodiment, or fundamentally new approaches [CONTESTED].

We organize the frontiers into six clusters: (1) AGI/ASI paths and timelines; (2) world models and embodied intelligence; (3) causal reasoning and counterfactual inference; (4) neuro-symbolic hybrid architectures; (5) self-improving and self-modifying systems; and (6) autonomous AI research. Each is assessed for technical maturity, theoretical foundations, and contested claims [ESTABLISHED as framework].

## 2. Paths to AGI and the ASI Question

### 2.1 Defining AGI

"Artificial general intelligence" lacks a consensus definition [CONTESTED]. Candidate definitions include: human-level performance across all cognitive tasks; the ability to learn any task given appropriate data and compute; economic usefulness across domains; or the capacity for autonomous goal-setting and self-improvement [CONTESTED]. The definitional ambiguity matters because it determines what evidence would count as AGI — and whether current systems already exhibit partial AGI [CONTESTED].

### 2.2 Competing paths

Three broad paths to AGI are debated [CONTESTED]:

**Scale path.** The hypothesis that scaling current architectures (more parameters, data, compute) will eventually produce general intelligence. Evidence: scaling laws show predictable capability gains; emergent abilities appear at scale; foundation models exhibit broad competence [ESTABLISHED]. Counter-evidence: plateauing returns on some benchmarks; persistent failures on reasoning, planning, and physical tasks; the "stochastic parrot" critique that LLMs manipulate symbols without understanding [CONTESTED].

**Architecture path.** The hypothesis that new architectures — world models, causal models, neuro-symbolic systems, or entirely novel paradigms — are needed beyond transformers and scaling [EMERGING]. Evidence: transformers excel at sequence modeling but struggle with planning, causality, and embodiment; alternative architectures (SSMs, RWKV, neural algorithmic reasoning) show promise for specific tasks [EMERGING].

**Embodiment path.** The hypothesis that intelligence requires physical interaction with the world — the embodied cognition thesis — and that purely disembodied systems will plateau [CONTESTED]. Evidence: human intelligence evolved in physical contexts; robotics foundation models are emerging; simulation-to-real transfer is improving [EMERGING]. Counter-evidence: LLMs demonstrate significant capability without embodiment; virtual environments may suffice for many cognitive tasks [CONTESTED].

### 2.3 ASI and recursive self-improvement

Artificial superintelligence — intelligence exceeding human capability across all domains — is a more speculative concept [HYPOTHESIS]. The key mechanism is **recursive self-improvement (RSI)**: an AI system that improves its own intelligence, leading to accelerating capability gains [HYPOTHESIS]. Current evidence for RSI is absent — no AI system can autonomously improve its own architecture or objectives [ESTABLISHED as of 2025]. The scenarios range from gradual augmentation (AI tools making humans smarter) to rapid takeoff (an AI recursively improving itself beyond human control) — the latter is contested and potentially catastrophic [CONTESTED]. Bostrom's *Superintelligence* (2014) and Russell's *Human Compatible* (2019) frame the debate; the technical feasibility of RSI remains an open question [HYPOTHESIS].

## 3. World Models and Embodied Intelligence

### 3.1 World models

World models are internal representations of environment dynamics that enable prediction, planning, and imagination [EMERGING]. The concept has roots in cognitive science (mental models, forward models) and control theory (model-predictive control) [ESTABLISHED]. Recent advances: **Ha & Schmidhuber's World Models** (2018) learned compressed environment representations for RL; **Dreamer** agents learned to "imagine" trajectories in latent space for planning; **Genie** (DeepMind, 2024) learned to generate interactive environments from video; and **Sora** (OpenAI, 2024) demonstrated large-scale video generation that implicitly learns physical dynamics [EMERGING/ESTABLISHED].

The significance of world models: they could enable **model-based RL** (planning in imagination rather than trial-and-error), **sample efficiency** (learning from imagined experience), and **causal understanding** (predicting consequences of actions) [EMERGING]. The limitation: current world models learn correlations, not causation — they can predict what happens but not reliably predict what *would* happen under intervention [CONTESTED].

### 3.2 Embodied foundation models

Embodied AI — systems that perceive, act, and learn through physical interaction — is advancing rapidly: RT-2 (Google, 2023) trained vision-language-action models on web data and robot demonstrations; π0 (Physical Intelligence, 2024) demonstrated generalist robot policies; and humanoid robots (Figure, Tesla Optimus, Unitree) are approaching deployment readiness [EMERGING]. The "embodied foundation model" hypothesis — that a single model can control diverse robots across tasks — is contested but gaining evidence [CONTESTED].

## 4. Causal Reasoning and Counterfactual Inference

### 4.1 The causal turn

Current AI excels at pattern recognition but struggles with causal reasoning — understanding *why* events occur, predicting effects of interventions, and reasoning counterfactually [ESTABLISHED]. Causal inference provides the mathematical framework: structural causal models (SCMs), do-calculus, and counterfactual logic [ESTABLISHED]. The integration of causal methods with deep learning — causal representation learning, causal discovery from observational data, and counterfactual generation — is an active research frontier [EMERGING].

### 4.2 Applications and challenges

Causal AI applications span: treatment-effect estimation in medicine (beyond prediction to "what would happen if we intervene"), policy evaluation (estimating effects of interventions from observational data), fairness (counterfactual fairness — see Chapter 107), and robust decision-making under distribution shift [EMERGING]. The fundamental challenge: causal discovery from observational data is underdetermined — multiple causal structures can generate the same observational distribution — requiring assumptions or experimental intervention [ESTABLISHED]. The integration of LLMs with causal reasoning (using LLMs to propose causal hypotheses or reason about counterfactuals) is emerging [EMERGING].

## 5. Neuro-Symbolic AI: Hybrid Architectures

### 5.1 The neuro-symbolic thesis

Pure neural networks excel at pattern recognition but struggle with logical reasoning, systematic generalization, and interpretability; pure symbolic systems excel at reasoning but struggle with perception, learning, and scaling [ESTABLISHED]. **Neuro-symbolic AI** seeks to combine their strengths: neural networks for perception and learning, symbolic systems for reasoning and explanation [EMERGING].

### 5.2 Approaches and evidence

Key approaches: **neural theorem proving** (GPT-f, LeanDojo — using transformers to guide symbolic proof search); **differentiable logic** (embedding logical constraints in neural networks); **neuro-symbolic concept learners** (learning concepts from few examples with symbolic structure); and **LLM-symbolic hybrids** (AlphaGeometry — LLM proposes, symbolic engine verifies) [EMERGING/ESTABLISHED]. The evidence suggests neuro-symbolic systems outperform pure neural approaches on tasks requiring systematic reasoning and compositional generalization [EMERGING], though they lag on perception-heavy tasks [CONTESTED].

### 5.2 Other neuro-symbolic directions

Beyond theorem proving and concept learning, neuro-symbolic research includes: **differentiable inductive logic programming** (learning logic programs from examples), **neural algorithmic reasoning** (learning to execute algorithms), **semantic parsing** (translating natural language to formal representations), and **knowledge-enhanced language models** (integrating KG facts into LLMs) [EMERGING]. The common thread: using symbolic structure to constrain and guide neural learning, addressing the brittleness and opacity of pure neural approaches [EMERGING].

## 6. Self-Improving AI and Autonomous Research

### 6.1 Self-improvement mechanisms

Current AI systems improve through external retraining, not self-modification [ESTABLISHED]. Emerging directions toward self-improvement: **automated machine learning (AutoML)** — systems that design their own architectures and hyperparameters; **neural architecture search (NAS)** — discovering optimal network structures; **self-play and curriculum learning** — systems that generate their own training tasks; and **recursive reward modeling** — AI systems that improve their own reward functions [EMERGING].

### 6.2 Autonomous AI research

The most ambitious frontier is **AI scientists** — systems that autonomously conduct research: generating hypotheses, designing experiments, analyzing data, and writing papers [EMERGING]. Early systems (Sakana AI's "AI Scientist," 2024; Google DeepMind's "FunSearch," 2023) demonstrate partial capabilities: generating research ideas, writing code, and discovering mathematical results [ESTABLISHED/EMERGING]. The limitations: current systems cannot reliably assess novelty, recognize genuinely surprising results, or exercise the judgment that characterizes expert science [CONTESTED]. The question of whether AI can conduct *creative* research — not just incremental optimization — is unresolved [CONTESTED].

### 6.3 Recursive self-improvement: the contested frontier

The most speculative frontier is **recursive self-improvement (RSI)**: AI systems that improve their own capabilities, potentially leading to accelerating progress [HYPOTHESIS]. Current AI cannot self-improve in this sense — improvements require external retraining by humans [ESTABLISHED]. However, emerging directions — automated ML, neural architecture search, self-play, and AI research agents — represent partial steps toward automated capability improvement [EMERGING]. Whether these converge toward true RSI, and whether RSI would be beneficial or catastrophic, is deeply contested [CONTESTED]. The "intelligence explosion" scenario — rapid recursive improvement leading to superintelligence — is theoretically possible but lacks empirical precedent [HYPOTHESIS].

## 7. Other Emerging Directions

Several additional frontiers merit mention [EMERGING]: **continual/lifelong learning** — systems that learn continuously without catastrophic forgetting; **mixture-of-experts and sparse models** — scaling efficiently through conditional computation; **multimodal foundation models** — unified models across text, image, audio, video; **AI for mathematics and formal verification** — systems producing machine-checkable proofs; **AI for code** — systems that write, debug, and verify software; and **AI agents** — systems that plan, use tools, and act autonomously over long horizons [EMERGING].

## 8. Assessment: Promise, Risk, and Uncertainty

The emerging directions surveyed here represent the field's best current bets for overcoming current limitations, but they are not guaranteed to succeed [CONTESTED]. The scale path may plateau; world models may not achieve causal understanding; neuro-symbolic systems may not scale; self-improvement may prove elusive; and autonomous research may remain beyond reach [HYPOTHESIS]. Conversely, any of these directions could prove transformative — the history of AI is replete with surprises [ESTABLISHED]. The honest assessment is deep uncertainty about which paths will succeed and when — a conclusion that connects directly to Chapter 120's open problems and future scenarios.

## 9. The Evaluation and Measurement Problem for Emerging Directions

### 9.1 The benchmark treadmill

A distinctive methodological problem for emerging directions is that evaluation benchmarks lag capability: each new capability class (reasoning, coding, multimodal understanding, agentic task completion) requires new benchmarks, and benchmarks saturate faster than they are replaced [ESTABLISHED]. The MMLU benchmark, introduced in 2020, was saturated by frontier models within roughly three years; GPQA, designed to be "Google-proof," began saturating within months of release as models improved [ESTABLISHED]. The result is a measurement ecosystem that systematically overstates progress on old benchmarks while understating it on new, harder tasks — a "moving goalpost" problem that complicates cross-era comparison [ESTABLISHED].

The deeper issue is *construct validity*: does benchmark performance measure the capability it claims to? Chain-of-thought prompting improved benchmark scores dramatically, but subsequent analysis showed models often produce plausible-looking reasoning that is not causally connected to their answers — "reasoning theater" rather than genuine inference [CONTESTED]. Similarly, agentic benchmarks measure task completion but not the safety properties (irreversibility, error recovery, appropriate escalation) that matter for deployment [CONTESTED]. The emerging response — process-based evaluation, mechanistic interpretability as an evaluation tool, and human-expert assessment — attempts to measure what benchmarks cannot [EMERGING].

### 9.2 The scaling-uncertainty problem

The empirical foundation of the scaling path — that capability improves predictably with compute, data, and parameters — is well established for pretraining [ESTABLISHED]. What remains uncertain is whether scaling continues to deliver the *kinds* of capabilities that matter: reasoning, causal understanding, robust generalization, and alignment [CONTESTED]. The evidence is genuinely mixed: scaling has delivered dramatic improvements in pattern recognition, language fluency, and narrow reasoning, but plateaus are emerging on some reasoning benchmarks, and emergent capabilities (abilities appearing suddenly at scale thresholds) remain poorly understood [CONTESTED]. The "bitter lesson" hypothesis — that general methods leveraging computation will eventually dominate hand-crafted approaches — is supported by history but not guaranteed to hold for the hardest problems [CONTESTED].

### 9.3 The interpretability–capability trade-off

A distinctive tension for emerging directions is the trade-off between capability and interpretability: the techniques that produce the most capable systems (larger models, more layers, more parameters, less architectural constraint) tend to be the least interpretable [CONTESTED]. This creates a research dilemma: pursue interpretability (which may constrain capability) or pursue capability (which may foreclose understanding) [CONTESTED]. The emerging resolution — mechanistic interpretability as a research program aimed at reverse-engineering model internals without constraining architecture — attempts to have both, but its scalability to frontier models remains unproven [EMERGING]. The safety implications are treated in Chapter 104; here we note the methodological connection: evaluation of emerging capabilities requires interpretability tools that are themselves emerging [EMERGING].

### 9.4 The reproducibility and access problem

Frontier AI research is increasingly concentrated in a handful of well-resourced labs, creating a reproducibility and access problem: independent researchers cannot replicate training runs, cannot audit model internals, and cannot test safety claims at scale [CONTESTED]. The open-weights movement (Llama, Mistral, Qwen, DeepSeek) partially addresses this by releasing model weights, but the compute and data required to train frontier systems remain beyond academic reach [ESTABLISHED]. The resulting epistemic asymmetry — a small group of labs knows what their systems can do, while the broader research community and public must take their word — is a governance challenge as much as a scientific one [CONTESTED]. The International AI Safety Report (2024) and third-party evaluations (UK AISI, US CAISI) are partial responses, but their access depends on voluntary cooperation [EMERGING].

### 9.5 Synthesis: what would constitute progress

For the emerging directions surveyed in this chapter, progress is best measured not by capability claims but by *deployed reliability*: systems that perform consistently across distribution shift, fail gracefully, and remain controllable under adversarial pressure [ESTABLISHED]. The historical pattern — each AI winter followed by renewed investment driven by demonstrated progress — suggests that the field will continue regardless of which specific directions succeed [HISTORICAL]. The open question is whether the current wave of investment produces durable scientific advances or another cycle of hype and disappointment [CONTESTED]. This connects to Chapter 120's analysis of trajectories and Chapter 116's historical patterns.

### 9.6 The talent and institutional-capacity problem

A frequently overlooked constraint on emerging directions is human capital: the research programs surveyed in this chapter — world models, neuro-symbolic systems, mechanistic interpretability, scalable oversight — require expertise that is scarce and unevenly distributed [ESTABLISHED]. The talent concentration in a handful of frontier labs and elite universities creates a bottleneck: the most important safety and capability research is done by the smallest community, and the pipeline for training the next generation of researchers is narrow [CONTESTED]. The institutional response — expanded graduate programs, industry-academic partnerships, open research collaborations, and international research networks — is partially effective but cannot keep pace with the field's growth [EMERGING]. The geopolitical dimension — export controls and talent restrictions that impede international collaboration — further constrains the research ecosystem [CONTESTED]. This connects to Chapter 116's institutional analysis and Chapter 120's governance scenarios.

### 9.7 The epistemic problem: how do we know what we don't know?

The deepest methodological challenge for emerging directions is epistemic: how can we evaluate capabilities that are, by definition, beyond current human expertise? [CONTESTED] The "unknown unknowns" problem — capabilities or risks that emerge only at scales or in contexts we cannot yet test — is structural, not incidental [CONTESTED]. The emerging response — red-teaming, capability evaluations, third-party audits, and "pre-mortem" analysis — attempts to surface unknowns before deployment, but the fundamental limitation remains: we cannot fully evaluate systems more capable than their evaluators [CONTESTED]. This is the scalable-oversight problem treated in Chapter 104; here we note its connection to the evaluation methodology: the better our evaluation tools, the more we can trust our assessments of emerging capabilities [EMERGING].

### 9.8 The adoption and deployment gap for emerging directions

A pragmatic constraint on all emerging directions is the gap between research capability and deployed reliability: even if world models, neuro-symbolic systems, or self-improving AI achieve research milestones, the path to production deployment requires solving integration, robustness, and governance problems that are orthogonal to the core research [ESTABLISHED]. The historical pattern — that AI capabilities take years to move from lab to market even after proof-of-concept — suggests that the bottleneck for emerging directions is increasingly deployment rather than discovery [ESTABLISHED]. The emerging response — "research-to-deployment" pipelines, industry-academic partnerships focused on translation, and regulatory frameworks that accommodate iterative improvement — attempts to compress this gap, but the fundamental tension between research pace and deployment caution remains [CONTESTED]. This connects to Chapter 115's deployment analysis and Chapter 120's trajectories.

For the corpus reader, the emerging-directions landscape is best understood as a portfolio of bets under deep uncertainty: some directions (better reasoning, continual learning, multimodal integration) are likely incremental; others (world models, neuro-symbolic systems, self-improvement) are potentially transformative but unproven; and the most speculative (AGI, ASI) remain beyond empirical evaluation [CONTESTED]. The honest assessment is that the field's trajectory will be determined as much by which bets pay off as by the choices made about safety, governance, and deployment along the way [ESTABLISHED].

## 10. Conclusion

The emerging AI directions represent a research portfolio spanning incremental advances (better reasoning, continual learning) to speculative leaps (AGI, ASI, autonomous science). The field's trajectory will be determined by which of these bets pay off — and by choices about safety, governance, and deployment that are as consequential as the technical research itself. This chapter connects to Chapters 116 (history), 118 (information science frontiers), 119 (new computing paradigms), and 120 (open problems and future scenarios).

## Cross-References

- Chapter 116 (Research History; AIIS-24-116) — historical context for current directions
- Chapter 118 (Emerging Information Science Directions; AIIS-24-118) — knowledge infrastructure for emerging AI
- Chapter 119 (New Computing Paradigms; AIIS-24-119) — hardware and architectural alternatives
- Chapter 120 (Open Problems and Future Scenarios; AIIS-24-120) — long-term implications
- Chapter 104 (AI Safety, Alignment; AIIS-21-104) — safety of advanced AI systems
- Chapter 105 (AI Security; AIIS-21-105) — security of self-improving systems
- Chapter 15 (Constraint Reasoning, Neuro-Symbolic; AIIS-03-015) — neuro-symbolic foundations
- Chapter 10 (Autonomous Agents; AIIS-10-051–055) — agent architectures for autonomous research

## References / Further Reading

- Bostrom, N. (2014). *Superintelligence: Paths, Dangers, Strategies*. Oxford University Press.
- Russell, S. (2019). *Human Compatible: Artificial Intelligence and the Problem of Control*. Viking.
- Pearl, J. (2009). *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press.
- Peters, J., Janzing, D., & Schölkopf, B. (2017). *Elements of Causal Inference*. MIT Press.
- Ha, D. & Schmidhuber, J. (2018). "World models." *NeurIPS*.
- Hafner, D. et al. (2020). "Dream to control: Learning behaviors by latent imagination." *ICLR*.
- Bruce, J. et al. (2024). "Genie: Generative interactive environments." *ICML*.
- OpenAI (2024). "Sora." Technical report.
- Brohan, A. et al. (2023). "RT-2: Vision-language-action models." *arXiv*.
- Black, K. et al. (2024). "π0: A vision-language-action flow model." *arXiv*.
- Trinh, T. H. et al. (2024). "AlphaGeometry." *Nature*.
- Romera-Paredes, B. et al. (2024). "Mathematical discoveries from program search with large language models." *Nature*.
- Lu, C. et al. (2024). "The AI Scientist." *arXiv*.
- Weng, Y. et al. (2023). "Large language models are better reasoners with self-verification." *EMNLP*.
- Yao, S. et al. (2023). "Tree of thoughts: Deliberate problem solving with large language models." *NeurIPS*.
- Wei, J. et al. (2022). "Chain-of-thought prompting elicits reasoning." *NeurIPS*.
- Bommasani, R. et al. (2021). "On the opportunities and risks of foundation models." *arXiv*.
- Kaplan, J. et al. (2020). "Scaling laws for neural language models." *arXiv*.
- Hoffmann, J. et al. (2022). "Training compute-optimal large language models." *NeurIPS*.
- Amodei, D. & Hernandez, D. (2018). "AI and compute." *OpenAI Blog*.
- Sevilla, J. et al. (2022). "Compute trends across three eras of machine learning." *arXiv*.
- Hendrycks, D. et al. (2021). "Measuring progress on scalable oversight." *arXiv*.
- Irving, G., Christiano, P., & Amodei, D. (2018). "AI safety via debate." *arXiv*.
- Christiano, P. et al. (2017). "Deep reinforcement learning from human preferences." *NeurIPS*.
- Ouyang, L. et al. (2022). "Training language models to follow instructions." *NeurIPS*.
- Bai, Y. et al. (2022). "Constitutional AI." *arXiv*.
- Anthropic (2023). "Claude's constitution." Published document.
- Hubinger, E. et al. (2024). "Sleeper agents." *arXiv*.
- Greenblatt, R. et al. (2024). "Alignment faking in large language models." *Anthropic*.
- Carlini, N. et al. (2023). "Are aligned neural networks adversarially aligned?" *NeurIPS*.
- Shah, R. et al. (2022). "Goal misgeneralization in reinforcement learning." *ICML*.
- Krakovna, V. et al. (2020). "Specification gaming: The flip side of AI ingenuity." *DeepMind Blog*.
- Amodei, D. et al. (2016). "Concrete problems in AI safety." *arXiv*.
- Hendrycks, D. et al. (2023). "Overview of catastrophic AI risks." *arXiv*.
- Ord, T. (2020). *The Precipice*. Hachette Books.
- Turchin, A. & Denkenberger, D. C. (2018). "Mapping the landscape of existential risk." *Foresight*.
- Sotala, K. & Yampolskiy, R. V. (2015). "Responses to catastrophic AGI risk." *AI & Society*.
- Yudkowsky, E. (2008). "Artificial intelligence as a positive and negative factor in global risk." *Global Catastrophic Risks*.
- MIRI publications on AGI risk.
- Open Philanthropy AI safety grants.
- AI Impacts surveys on AGI timelines.
- Grace, K. et al. (2018). "Thousands of AI authors on the future of AI." *arXiv*.
- Metaculus AGI prediction community.
- Epoch AI compute and capability trends.
- Our World in Data AI dataset.
- Stanford HAI AI Index (annual).
- NIST AI RMF and GenAI Profile.
- UK AI Safety Institute technical reports.
- US AISI (now CAISI) evaluations.
- International AI Safety Report (2024).
- Bletchley Declaration (2023).
- Seoul AI Safety Summit (2024).
- Paris AI Action Summit (2025).
- Bowman, S. R. (2022). "The dangers of underclaiming: Reasons for caution when reporting how NLP systems fail." *arXiv*.
- Raji, I. D. et al. (2021). "Closing the AI accountability gap: Defining an end-to-end framework for internal algorithmic auditing." *FAT*.
- Bommasani, R. et al. (2023). "Foundation model transparency reports." *arXiv*.
- Stanford CRFM Foundation Model Transparency Index (2023–2025).
- Ganguli, D. et al. (2022). "Predictability and surprise in large generative models." *arXiv* (emergent capabilities analysis).
- Schaeffer, R. et al. (2023). "Are emergent abilities of large language models a mirage?" *NeurIPS*.
- Kaplan, J. et al. (2020). "Scaling laws for neural language models" (already cited); Hoffmann et al. (2022) Chinchilla scaling.

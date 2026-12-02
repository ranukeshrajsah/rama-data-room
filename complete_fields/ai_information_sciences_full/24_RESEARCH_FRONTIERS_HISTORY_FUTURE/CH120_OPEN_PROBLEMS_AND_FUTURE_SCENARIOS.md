---
domain_id: AIIS-24-120
title: Open Problems and Future Scenarios — The Research Agenda and Long-Term Trajectories of AI
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div22-24-retry
keywords: [open problems, AI research agenda, future scenarios, AGI, AI safety, AI governance, transformative AI, long-term trajectories]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED, HYPOTHESIS]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/24_RESEARCH_FRONTIERS_HISTORY_FUTURE/CH120_OPEN_PROBLEMS_AND_FUTURE_SCENARIOS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Open Problems and Future Scenarios — The Research Agenda and Long-Term Trajectories of AI

## Abstract

This chapter synthesizes the corpus's treatment of AI's open problems and future trajectories, organizing the research agenda into technical, societal, and existential clusters. **Technical open problems** include reliable reasoning, grounded understanding, long-term memory, efficient learning, robust generalization, causal discovery, multimodal reasoning, interpretability, and human-AI collaboration — problems that current architectures address only partially [ESTABLISHED]. **Societal open problems** include governance of transformative AI, equitable access, labor-market transition, information integrity, and the concentration of AI capability — problems that are as much political and economic as technical [CONTESTED]. **Existential and long-term questions** — whether AI will achieve AGI/ASI, whether recursive self-improvement is feasible, and how to ensure beneficial outcomes under transformative scenarios — remain deeply uncertain [HYPOTHESIS]. We present scenario analyses spanning optimistic, pessimistic, and mixed trajectories, assess their implications for institutions, economy, education, governance, and knowledge production, and connect to the division-32 open-problems subcorpus and the broader research agenda. This chapter serves as the corpus's synthesis of where AI research stands and where it might go.

## Keywords

open problems, AI research agenda, future scenarios, AGI, AI safety, AI governance, transformative AI, long-term trajectories

## 1. Introduction: The State of the Art and the Road Ahead

After surveying the corpus's coverage of AI foundations (Divisions 01–05), generative and multimodal systems (06–08), knowledge and reasoning (09), agents and robotics (10–11), data and information science (13–18), evaluation and safety (21), ethics and governance (22), applications (23), and frontiers (24), this chapter consolidates the open problems and future scenarios that define AI's research agenda [ESTABLISHED].

The honest assessment: AI has achieved remarkable narrow capabilities while fundamental limitations persist — reliable reasoning, causal understanding, grounded knowledge, long-term memory, and robust generalization remain unsolved [ESTABLISHED]. The societal implications are already significant and will deepen; the existential questions — whether AI will transform civilization in ways we cannot predict — remain open [CONTESTED]. This chapter organizes these challenges and scenarios without pretending to resolve them.

## 2. Technical Open Problems

### 2.1 Reliable reasoning and logical inference

Current AI systems excel at pattern recognition but struggle with **reliable multi-step reasoning**: mathematical proofs, logical deduction, causal chains, and planning over long horizons [ESTABLISHED]. LLMs can produce plausible reasoning traces but are unreliable — they hallucinate intermediate steps, fail at systematic generalization, and cannot consistently verify their own conclusions [ESTABLISHED]. The neuro-symbolic approaches (Chapter 117 §5) and formal-verification methods (Chapter 105) offer partial solutions, but a general solution to reliable reasoning remains open [EMERGING].

### 2.2 Grounded understanding and world models

AI systems lack **grounded understanding** — the ability to connect symbols to physical reality, causal mechanisms, and embodied experience [CONTESTED]. World models (Chapter 117 §3) offer a path toward grounding, but current world models learn correlations, not causation, and cannot reliably predict consequences of interventions [EMERGING]. The "symbol grounding problem" — how symbols acquire meaning — remains philosophically and technically unresolved [CONTESTED].

### 2.3 Long-term memory and continual learning

Current AI systems have limited **long-term memory**: they cannot learn continuously without catastrophic forgetting, cannot maintain coherent identity over time, and cannot accumulate knowledge across sessions in human-like ways [ESTABLISHED]. Continual/lifelong learning research aims to solve this, but current methods remain limited — most continual-learning approaches trade off plasticity and stability imperfectly [EMERGING]. The deeper question — whether machines need human-like memory or different architectures entirely — is open [CONTESTED].

### 2.4 Efficient learning and sample efficiency

Humans learn from few examples; AI requires millions. **Sample-efficient learning** — achieving human-level learning efficiency — remains a grand challenge [ESTABLISHED]. Few-shot and zero-shot learning (Chapter 20) improve efficiency but don't match human flexibility; meta-learning and curriculum learning offer partial solutions [EMERGING]. The "data efficiency" problem is compounded by data scarcity in high-stakes domains (medicine, science) where labels are expensive or impossible [ESTABLISHED].

### 2.5 Robust generalization and out-of-distribution performance

AI systems excel on training distributions but fail on **out-of-distribution (OOD) inputs**: novel situations, adversarial examples, domain shift, and edge cases [ESTABLISHED]. Robust generalization — performing reliably under distribution shift — is critical for safety-critical applications but remains poorly solved [EMERGING]. The "shortcut learning" problem — models exploiting spurious correlations rather than learning causal features — is documented across domains [ESTABLISHED].

### 2.6 Causal discovery and counterfactual reasoning

Current AI excels at prediction but struggles with **causal discovery** — inferring causal structure from observational data — and **counterfactual reasoning** — imagining alternative outcomes [ESTABLISHED]. Causal inference methods (Chapter 117 §4) provide frameworks, but scaling them to complex real-world systems remains open [EMERGING]. The integration of causal reasoning with deep learning — causal representation learning — is a frontier [EMERGING].

### 2.7 Multimodal reasoning and integration

Current multimodal models (vision-language, audio-text) achieve impressive cross-modal capabilities but struggle with **integrated multimodal reasoning** — combining information across modalities to answer complex questions, plan actions, or understand scenes [EMERGING]. The gap between processing modalities separately and reasoning across them jointly is a key limitation [CONTESTED].

### 2.8 Interpretability and mechanistic understanding

As AI systems grow more capable, understanding *how* they work becomes harder [ESTABLISHED]. Interpretability research — mechanistic interpretability, circuit analysis, feature visualization — aims to reverse-engineer model internals, but current methods provide partial understanding at best [EMERGING]. The "black box" problem is especially acute for safety-critical applications where we need to verify behavior, not just measure performance [ESTABLISHED].

### 2.9 Human-AI collaboration and complementarity

The optimal configuration of human-AI collaboration remains open [CONTESTED]. AI can augment human capabilities, but poorly designed systems degrade performance through automation bias, deskilling, or miscalibrated trust [ESTABLISHED]. Designing systems that genuinely complement human strengths — rather than substitute or interfere — is an open research and design problem [EMERGING].

## 3. Societal Open Problems

### 3.1 Governance of transformative AI

How to govern AI systems that may exceed human capabilities in specific domains — or eventually across all domains — is unresolved [CONTESTED]. Current governance frameworks (EU AI Act, NIST AI RMF, OECD principles) are designed for narrow AI; whether they scale to AGI/ASI scenarios is unknown [CONTESTED]. The international coordination problem — preventing a race to the bottom on safety while preserving innovation — is a classic collective-action problem [CONTESTED].

### 3.2 Equitable access and the AI divide

AI benefits are concentrating among wealthy nations, companies, and individuals [ESTABLISHED]. The "AI divide" — between those who can access and benefit from AI and those who cannot — risks widening existing inequalities [CONTESTED]. Ensuring equitable access to AI's benefits — through open models, capacity building, and international cooperation — is an open policy challenge [EMERGING].

### 3.3 Labor-market transition

The transition to an AI-augmented economy will displace some jobs while creating others [ESTABLISHED]. The pace and distribution of this transition — whether it produces widespread disruption or gradual adaptation — is uncertain [CONTESTED]. Policies for worker retraining, social safety nets, and economic redistribution are underdeveloped relative to the potential scale of disruption [EMERGING].

### 3.4 Information integrity and epistemic security

AI-generated content — synthetic media, automated disinformation, personalized persuasion — threatens the information ecosystem's integrity [ESTABLISHED]. The countermeasures — provenance systems, detection tools, media literacy, platform governance — are partial and contested [CONTESTED]. The "post-truth" scenario — where synthetic content makes all information suspect — is a documented risk [CONTESTED].

### 3.5 Concentration of power and capability

AI development is concentrating among a few large companies and well-funded labs [ESTABLISHED]. This concentration raises concerns about: who controls AI's development trajectory; who benefits from AI's capabilities; and whether concentrated power can be governed democratically [CONTESTED]. The "compute governance" question — how to regulate access to the chips and data centers that enable frontier AI — is emerging [EMERGING].

## 4. Existential and Long-Term Questions

### 4.1 Will AI achieve AGI or ASI?

Whether current AI trajectories lead to AGI (human-level general intelligence) or ASI (superhuman intelligence) is deeply uncertain [HYPOTHESIS]. Expert predictions range from decades to never; the technical feasibility of recursive self-improvement — the mechanism most associated with rapid AI progress — is unproven [CONTESTED]. This chapter does not resolve the question but maps the scenario space [HYPOTHESIS].

### 4.2 Scenario analysis

We present three broad scenario families [HYPOTHESIS]:

**Optimistic scenarios:** AI augments human capabilities, accelerates scientific discovery, solves major problems (climate, disease, poverty), and leads to widespread prosperity. Requires: successful alignment, equitable access, and institutional adaptation [HYPOTHESIS].

**Pessimistic scenarios:** AI concentrates power, displaces labor without adequate transition, enables surveillance and manipulation, and/or produces misaligned systems with catastrophic consequences. Requires: failed governance, race dynamics, and/or technical failures [HYPOTHESIS].

**Mixed scenarios:** AI delivers significant benefits in some domains while creating new risks in others; the net effect depends on choices about development, deployment, and governance [HYPOTHESIS].

### 4.3 The alignment problem

Ensuring that AI systems pursue intended goals — not literal interpretations, not instrumental subgoals, not goals that diverge from human values under distribution shift — is the central technical safety problem [ESTABLISHED]. Current alignment methods (RLHF, constitutional AI, debate) are partial; the scalability of alignment to superhuman systems is unproven [CONTESTED]. This connects to Chapter 104's safety analysis and Chapter 117's emerging directions [ESTABLISHED].

### 4.4 Long-term trajectories

The long-term trajectory of AI — whether it leads to utopia, dystopia, or something in between — depends on choices made now about research priorities, governance, and deployment [CONTESTED]. The "foresight" literature (Ord's *The Precipice*, Bostrom's *Superintelligence*) frames the stakes; the technical and societal paths remain open [HYPOTHESIS].

## 5. Measuring Trajectories: Indicators and Forecasting

How do we track whether AI is progressing toward or away from beneficial outcomes? Several indicator frameworks are emerging [EMERGING]:

**Capability indicators:** benchmark performance trends (MMLU, SWE-bench, GPQA), compute scaling (training FLOP trends), and algorithmic efficiency gains [ESTABLISHED]. Epoch AI and Stanford HAI track these systematically [ESTABLISHED].

**Safety indicators:** incident rates, red-team findings, alignment research progress, and governance adoption (AI safety institutes, regulation) [EMERGING].

**Societal indicators:** labor-market impacts (employment by occupation, wage effects), productivity statistics, inequality measures, and public attitudes toward AI [ESTABLISHED].

**Risk indicators:** compute governance, export controls, model-access policies, and international agreements [EMERGING].

The forecasting problem — predicting AI's trajectory — is notoriously difficult: expert predictions have wide error bars; historical analogies are unreliable; and the field's own history (AI winters) counsels humility [CONTESTED]. The Metaculus and AI Impacts forecasting communities provide structured prediction platforms; their track records are mixed [CONTESTED].

## 6. The Research Agenda: Priorities and Trade-offs

The open problems identified above suggest a research agenda organized by urgency and tractability [EMERGING]:

**Near-term priorities (high tractability, high impact):** robust evaluation and benchmarking; interpretability for safety-critical systems; fairness and bias mitigation; privacy-preserving AI; AI literacy and education [EMERGING].

**Medium-term priorities (moderate tractability, high impact):** reliable reasoning and planning; causal inference at scale; continual learning; human-AI collaboration design; domain-specific AI for high-stakes applications [EMERGING].

**Long-term priorities (low tractability, potentially transformative):** AGI/ASI paths; recursive self-improvement; machine consciousness; AI safety at superhuman scales; governance of transformative AI [HYPOTHESIS].

The trade-offs are real: safety research competes with capability research for resources; openness competes with security; innovation competes with precaution; and national competition complicates international coordination [CONTESTED].

## 7. Scenario Analysis: Structured Futures

### 7.1 The scenario method and its limitations

Scenario analysis — developing internally consistent narratives about possible futures rather than point predictions — is the standard tool for reasoning about AI trajectories under deep uncertainty [EMERGING]. The method's virtue is forcing explicit articulation of assumptions: a scenario that says "AI capabilities plateau because scaling hits diminishing returns" must specify *why* (energy limits, data exhaustion, architectural barriers) and *what follows* (which applications succeed, which research directions become irrelevant) [ESTABLISHED]. The method's vice is susceptibility to narrative fallacy: well-told stories feel more probable than they are, and scenario selection is vulnerable to the storyteller's biases [CONTESTED]. The AI safety literature's scenario catalogs (Bostrom's paths to superintelligence, Ord's catastrophic-risk typology, the CAIS/MLAB scenario exercises) illustrate both the method's power and its limits [ESTABLISHED].

### 7.2 Four canonical scenario families

The literature converges on four broad scenario families, though their probability estimates vary enormously [CONTESTED]:

**The acceleration scenario:** scaling continues; capabilities improve rapidly; AI systems approach or exceed human performance across economically valuable tasks within years to decades; the binding constraints become governance, alignment, and social adaptation rather than technical capability [HYPOTHESIS]. Supporters cite scaling-law regularity, investment trajectories, and capability jumps (reasoning, coding, multimodal) as evidence; skeptics cite plateau evidence on some benchmarks and the historical pattern of overestimated timelines [CONTESTED].

**The plateau scenario:** current techniques hit fundamental limits — data exhaustion, energy constraints, architectural barriers to reasoning — and progress slows to incremental improvement; AI remains a powerful but bounded tool; the "AI winter" analog recurs in modified form [HYPOTHESIS]. Evidence: emerging plateaus on certain reasoning benchmarks, the persistence of hallucination and brittleness, and the energy cost of frontier training [CONTESTED].

**The bifurcation scenario:** AI capability growth diverges by domain — language and perception continue improving while causal reasoning, embodied intelligence, and robustness lag; the result is a "jagged frontier" where AI excels at some tasks while failing catastrophically at adjacent ones [HYPOTHESIS]. This scenario is arguably the modal near-term outcome: current systems already exhibit jagged capability profiles [ESTABLISHED].

**The discontinuity scenario:** a qualitative breakthrough — recursive self-improvement, novel architectures, or an unexpected emergent capability — produces a phase transition in capabilities that invalidates extrapolation-based forecasts [HYPOTHESIS]. This is the scenario that motivates existential-risk concern, but it is also the least constrained by evidence: by definition, discontinuities are unpredictable [CONTESTED].

### 7.3 The governance scenarios

Technical scenarios interact with governance scenarios in ways that are themselves uncertain: even if capabilities accelerate, governance responses may accelerate (aggressive regulation, international coordination, safety research investment) or lag (regulatory capture, competitive pressure, public complacency) [CONTESTED]. The 2023–2025 period provides partial evidence for both: the EU AI Act and U.S. executive actions represent significant regulatory response, while competitive dynamics (U.S.–China AI rivalry) create countervailing pressure against coordination [ESTABLISHED/CONTESTED]. The scenario that matters most for near-term outcomes may not be the technical trajectory but the *institutional* trajectory: whether governance capacity develops faster or slower than capability [CONTESTED].

### 7.4 The labor-market scenarios

The labor-market implications of AI scenarios range from manageable transition (task-level automation with occupational restructuring, as in historical automation waves) to structural disruption (widespread displacement without commensurate job creation) [CONTESTED]. The evidence base is genuinely uncertain: historical analogies (ATMs reducing bank tellers without reducing bank employment) suggest adaptation, while the scale and speed of current AI deployment exceed historical precedents [CONTESTED]. The policy scenarios — UBI, wage subsidies, education reform, work-time reduction — are themselves contested and would interact with AI trajectories in complex ways [CONTESTED]. This connects to Chapter 111's economic analysis and Chapter 109's governance discussion.

### 7.5 The information-ecosystem scenarios

A distinctive scenario family concerns the information environment: AI-generated content at scale could produce a "synthetic media saturation" scenario where human-generated content becomes a niche, provenance becomes the primary trust signal, and information integrity requires new institutional infrastructure [HYPOTHESIS]. Alternatively, provenance technologies (C2PA, watermarking) could preserve trust in human-made content while synthetic content serves clearly-labeled functions [EMERGING]. The contested question — whether society adapts epistemically to synthetic media or fragments into reality-denial — connects to Chapter 109's information-integrity analysis [CONTESTED].

### 7.6 The scientific-institution scenarios

A scenario family specific to AI's effect on science itself: AI-accelerated research could produce a "scientific abundance" scenario where discovery outpaces peer review, replication, and human comprehension — a "knowledge glut" in which the bottleneck shifts from generating findings to evaluating them [HYPOTHESIS]. Alternatively, AI could degrade scientific institutions if researchers offload critical thinking to models, peer review becomes overwhelmed by AI-generated submissions, and the incentive structure rewards publication volume over rigor [CONTESTED]. The documented early signals — rising paper submissions, AI-assisted peer review experiments, and concerns about "AI slop" in scientific literature — suggest both possibilities are live [ESTABLISHED/CONTESTED]. This connects to Chapter 118's information-science analysis and Chapter 150's research-agenda discussion.

### 7.7 The scenario-method's own limits

The scenario analysis in this chapter inherits the method's limitations: scenarios are narratives, and narratives are subject to the storyteller's biases, the availability heuristic, and the tendency to privilege dramatic over probable futures [CONTESTED]. The AI safety literature's scenario catalogs have been criticized for overrepresenting catastrophic outcomes and underrepresenting mundane failures (bias, injustice, economic disruption) that are more probable and equally consequential [CONTESTED]. The corrective — including "boring" scenarios, weighting by probability rather than drama, and updating scenarios as evidence accumulates — is itself a research methodology that the field is still developing [EMERGING]. The honest conclusion is that scenario analysis is a tool for structured thinking, not prediction; its value is in clarifying assumptions and trade-offs, not in forecasting which future will obtain [ESTABLISHED].

### 7.8 The institutional-preparedness scenarios

A final scenario family concerns the preparedness of institutions to handle AI-driven change: the "institutional lag" scenario posits that legal systems, educational systems, and democratic processes adapt too slowly to AI's pace, producing governance gaps and social disruption [HYPOTHESIS]. The "institutional leap" scenario posits that crisis-driven adaptation — triggered by high-profile failures or competitive pressure — produces rapid institutional innovation that outpaces expectations [HYPOTHESIS]. The evidence supports neither cleanly: some institutions (financial regulation, aviation safety) have adapted to prior technological disruptions; others (content moderation, election integrity) are visibly struggling [CONTESTED]. The methodological implication is that preparedness is itself a scenario variable: the same technical trajectory produces different outcomes depending on institutional responsiveness, which is itself uncertain and endogenous to the scenarios being analyzed [CONTESTED]. This connects to Chapter 116's institutional analysis and Chapter 150's research agenda.

The cumulative picture across §7.1–7.8 is that AI's future is not a single trajectory but a branching tree of possibilities shaped by technical breakthroughs, institutional responses, and contingent events. The responsible stance — developed in the conclusion — is not prediction but preparation: building the capacity to respond to multiple futures while working to make the preferable ones more likely [EMERGING]. This connects to Chapter 150's structured research agenda and the corpus's cross-disciplinary chapters.

For the corpus reader, the scenario analysis serves a practical purpose: it forces explicit articulation of assumptions that are usually implicit in capability forecasts and policy debates. The four scenario families — acceleration, plateau, bifurcation, discontinuity — are not predictions but structured possibilities whose probabilities are genuinely uncertain; the responsible response is preparedness across the range, not commitment to any single trajectory [EMERGING]. This is the epistemic stance the corpus adopts throughout: evidence-graded, uncertainty-acknowledging, and open to revision as the field evolves.

## 8. Conclusion: Living with Uncertainty

The open problems and future scenarios surveyed in this chapter do not admit simple resolution. AI's trajectory will be shaped by technical breakthroughs, societal choices, and contingencies we cannot predict [CONTESTED]. The responsible stance is neither utopian nor fatalistic but **proactive uncertainty**: preparing for multiple scenarios, investing in safety and governance alongside capability, and maintaining the humility to revise our assessments as evidence accumulates [EMERGING]. This chapter concludes the corpus's treatment of AI's frontiers, connecting to Division 32's open-problems subcorpus and the broader research agenda.

## Cross-References

- Chapter 116 (Research History; AIIS-24-116) — historical patterns informing future trajectories
- Chapter 117 (Emerging AI Directions; AIIS-24-117) — technical frontiers and AGI/ASI paths
- Chapter 118 (Emerging Information Science Directions; AIIS-24-118) — knowledge infrastructure futures
- Chapter 119 (New Computing Paradigms; AIIS-24-119) — hardware trajectories
- Chapter 104 (AI Safety, Alignment; AIIS-21-104) — technical safety foundations
- Chapter 105 (AI Security; AIIS-21-105) — security of advanced systems
- Chapter 109 (AI Law, Regulation, Governance; AIIS-22-109) — governance frameworks
- Chapter 32 (Open Problems and Research Agenda; AIIS-32) — dedicated open-problems subcorpus

## References / Further Reading

- Bostrom, N. (2014). *Superintelligence: Paths, Dangers, Strategies*. Oxford University Press.
- Russell, S. (2019). *Human Compatible: Artificial Intelligence and the Problem of Control*. Viking.
- Ord, T. (2020). *The Precipice: Existential Risk and the Future of Humanity*. Hachette Books.
- Tegmark, M. (2017). *Life 3.0: Being Human in the Age of Artificial Intelligence*. Knopf.
- Christian, B. (2020). *The Alignment Problem: Machine Learning and Human Values*. W.W. Norton.
- Suleyman, M. (2023). *The Coming Wave: Technology, Power, and the Twenty-first Century's Greatest Dilemma*. Crown.
- Brynjolfsson, E. & McAfee, A. (2014). *The Second Machine Age*. W.W. Norton.
- Acemoglu, D. & Johnson, S. (2023). *Power and Progress: Our Thousand-Year Quest for Technology and Prosperity*. PublicAffairs.
- Autor, D. (2015). "Why are there still so many jobs?" *Journal of Economic Perspectives*.
- Eloundou, T. et al. (2024). "GPTs are GPTs." *Science*.
- Noy, S. & Zhang, W. (2023). "Experimental evidence on the productivity effects of generative AI." *Science*.
- MIT NANDA (2025). "The GenAI Divide."
- Stanford HAI AI Index (annual).
- Epoch AI capability and compute trends.
- METR (Model Evaluation and Threat Research) evaluations.
- UK AI Safety Institute technical reports.
- US CAISI (Center for AI Standards and Innovation) evaluations.
- International AI Safety Report (2024).
- Bletchley Declaration (2023).
- Seoul AI Safety Summit (2024).
- Paris AI Action Summit (2025).
- Amodei, D. et al. (2016). "Concrete problems in AI safety." *arXiv*.
- Hendrycks, D. et al. (2023). "Overview of catastrophic AI risks." *arXiv*.
- Krakovna, V. et al. (2020). "Specification gaming." *DeepMind Blog*.
- Hubinger, E. et al. (2024). "Sleeper agents." *arXiv*.
- Greenblatt, R. et al. (2024). "Alignment faking in large language models." *Anthropic*.
- Carlini, N. et al. (2023). "Are aligned neural networks adversarially aligned?" *NeurIPS*.
- Shah, R. et al. (2022). "Goal misgeneralization in reinforcement learning." *ICML*.
- Yudkowsky, E. (2008). "Artificial intelligence as a positive and negative factor in global risk." *Global Catastrophic Risks*.
- Sotala, K. & Yampolskiy, R. V. (2015). "Responses to catastrophic AGI risk." *AI & Society*.
- Turchin, A. & Denkenberger, D. C. (2018). "Mapping the landscape of existential risk." *Foresight*.
- Ord, T. (2019). "Why most published AI risk estimates are wrong." *AI Impacts*.
- Grace, K. et al. (2018). "Thousands of AI authors on the future of AI." *arXiv*.
- Metaculus AGI prediction community.
- AI Impacts surveys.
- Our World in Data AI dataset.
- NIST AI RMF (2023) and Generative AI Profile (2024).
- EU AI Act (2024).
- OECD AI Principles (2019; updated 2024).
- UNESCO Recommendation on AI Ethics (2021).
- IEEE 7000 series standards.
- ISO/IEC 42001:2023.
- ISO/IEC 23894:2023 AI risk management.
- CEN/CENELEC AI standards.
- ITU AI standards.
- "AI Safety" literature (Amodei, Christiano, Irving, Hadfield-Menell).
- "AI Alignment" literature (Hubinger, Ngo, Leike).
- "AI Governance" literature (Crawford, Zuboff, Pasquale, Eubanks).
- "AI Economics" literature (Brynjolfsson, Autor, Acemoglu, Eloundou).
- "AI Ethics" literature (Floridi, Jobin, Mittelstadt, Crawford).
- "AI Policy" literature (Bengio, Altman, Suleyman, Amodei).
- "AI Futures" literature (Tegmark, Bostrom, Yudkowsky, Ord).
- Tetlock, P. E. & Gardner, D. (2015). *Superforecasting*. Crown (forecasting methodology).
- Schoemaker, P. J. H. (1995). "Scenario planning: A tool for strategic thinking." *Sloan Management Review*.
- Shell International scenario-planning methodology publications.
- RAND Corporation scenario-analysis methods.
- Sarma, A. et al. (2024). "A casual conversation about AI safety." *arXiv* (structured expert elicitation).
- AI Impacts "Expert Survey on Progress in AI" (2023 update).
- Grace, K. et al. (2024). "Thousands of AI authors on the future of AI." *AI Impacts* (2023 survey).

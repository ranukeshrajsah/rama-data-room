---
domain_id: AIIS-25-126
title: Scientific AI — AI for Discovery, Hypothesis Generation and Research Acceleration
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-subcorpora
keywords: [scientific AI, AI for science, AlphaFold, hypothesis generation, neural surrogates, AI scientists, automated discovery, materials discovery, drug discovery]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/25_SPECIALIZED_SUBCORPORA/scientific_ai/CH126_SCIENTIFIC_AI_DISCOVERY_HYPOTHESIS_RESEARCH_ACCELERATION.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Scientific AI — AI for Discovery, Hypothesis Generation and Research Acceleration

## Abstract

Scientific AI applies machine learning and AI systems to accelerate scientific discovery — predicting molecular structures, discovering materials, solving mathematical conjectures, simulating physical systems, generating hypotheses and even conducting parts of the research process itself. Landmark successes include AlphaFold's protein-structure prediction (Jumper et al., 2021; widely regarded as solving a 50-year grand challenge), GNoME's discovery of 2.2 million new crystals (Merchant et al., 2023), FunSearch's discovery of new mathematical constructions via LLM-evolutionary search (Romera-Paredes et al., 2024), and AlphaGeometry/AlphaProof's achievement of IMO silver-medal-level geometry proving (Trinh et al., 2024). The field spans neural surrogates for expensive simulations (climate, fluid dynamics, quantum chemistry), generative models for molecular and materials design, LLM-based agents for literature review and hypothesis generation, and automated laboratories combining AI with robotics. The evidence base is [ESTABLISHED] for narrow, well-defined scientific tasks (structure prediction, surrogate modeling); it is [EMERGING] for AI-driven hypothesis generation and autonomous research; and claims of "AI scientists" conducting end-to-end research are [CONTESTED] — current systems generate plausible-sounding but often flawed outputs requiring human validation. Open problems include scientific validity of AI-generated hypotheses, evaluation of discovery quality, reproducibility, and the epistemic status of AI contributions to knowledge.

## Keywords

scientific AI, AI for science, AlphaFold, hypothesis generation, neural surrogates, AI scientist, materials discovery, drug discovery, automated laboratories, AI for mathematics

## 1. Motivation and Scope

Scientific discovery is bottlenecked by expensive computation, scarce experimental capacity and the slow pace of human literature review [ESTABLISHED]. AI offers three modes of acceleration: (1) *prediction* — learning surrogates for expensive simulations or experiments (e.g., predicting protein structure instead of crystallography); (2) *generation* — proposing novel candidates (molecules, materials, mathematical constructions) for experimental validation; and (3) *process automation* — accelerating research workflows (literature search, experiment design, data analysis) [ESTABLISHED]. The scope spans physics, chemistry, biology, materials science, climate science, mathematics and increasingly the social sciences and humanities [ESTABLISHED].

The [ESTABLISHED] successes are striking: AlphaFold reduced protein-structure prediction from months to seconds with accuracy competitive with experimental methods; GNoME expanded the known materials space by an order of magnitude; FunSearch discovered new mathematical objects. These are not incremental improvements but qualitative shifts in capability for specific tasks [ESTABLISHED]. However, the translation from "AI solves benchmark X" to "AI accelerates discovery Y" is uneven — many scientific problems resist the data-hungry, pattern-matching approaches that dominate ML [CONTESTED].

## 2. AI for Structural Biology and Drug Discovery

AlphaFold (Jumper et al., 2021; Abramson et al., 2024 for AlphaFold 3) represents the canonical scientific-AI success: predicting 3D protein structures from amino-acid sequences with near-experimental accuracy, recognized with the 2024 Nobel Prize in Chemistry [ESTABLISHED]. AlphaFold DB provides predicted structures for ~200 million proteins, transforming structural biology [ESTABLISHED]. AlphaFold 3 extends to complexes of proteins, DNA, RNA and small molecules, enabling drug-target interaction prediction [EMERGING].

Drug discovery pipelines combine AI at multiple stages: *target identification* (genomics, literature mining), *hit generation* (generative models proposing candidate molecules — e.g., Insilico Medicine's generative chemistry, AtomNet's CNN-based binding prediction — Wallach et al., 2015), *lead optimization* (property prediction, synthetic accessibility), and *clinical trial prediction* [ESTABLISHED]. Despite progress, AI-designed molecules face high attrition rates in clinical trials — the translation from computational prediction to clinical efficacy remains the bottleneck [CONTESTED]. Recent LLM-driven approaches (e.g., TxGemma for therapy prediction) extend AI to clinical data [EMERGING].

## 3. AI for Materials and Chemistry Discovery

Materials discovery is a natural fit for AI: the search space of possible compounds is astronomically large, and property prediction from composition/structure is learnable [ESTABLISHED]. GNoME (Merchant et al., 2023, Nature) used graph neural networks to predict stable crystal structures, discovering 2.2 million new materials — an order-of-magnitude expansion of the known materials space [ESTABLISHED]. Follow-up work (e.g., A-Lab, Szymanski et al., 2023) demonstrated autonomous laboratories that synthesize and characterize predicted materials, closing the loop from prediction to experimental validation [EMERGING].

For chemistry, AI accelerates reaction prediction (forward and retrosynthesis — e.g., ASKCOS, Segler et al., 2018), molecular property prediction, catalyst design and reaction optimization [ESTABLISHED]. *Generative models* (VAEs, GANs, diffusion models, flow matching) propose novel molecules with desired properties; *active learning* prioritizes experiments to maximize information gain [ESTABLISHED]. Self-driving laboratories — robotic platforms guided by AI for experiment selection — are an emerging paradigm combining AI with automated experimentation [EMERGING].

## 4. AI for Physics, Climate and Simulation

Neural surrogates replace expensive physics simulations with fast learned approximations [ESTABLISHED]. *Climate/weather*: GraphCast (Lam et al., 2023) and GenCast (Price et al., 2024) use graph neural networks and diffusion models to forecast weather at unprecedented accuracy and speed — GraphCast outperformed operational forecasts on many metrics [ESTABLISHED]. *Fluid dynamics*: neural operators (Fourier Neural Operator, Li et al., 2020) learn mappings between function spaces, enabling fast PDE solving; DeepMind's GNS and NVIDIA's physics-ML tools accelerate simulations [ESTABLISHED]. *Quantum chemistry*: ML-accelerated DFT, neural wavefunction methods and ML potentials (e.g., MACE, NequIP) approximate quantum calculations at classical-chemistry speed [EMERGING]. *Materials simulation*: ML interatomic potentials (e.g., M3GNet, CHGNet) enable molecular dynamics at near-DFT accuracy [EMERGING].

The key advantage is *speed*: simulations that took hours or days run in milliseconds, enabling exploration of parameter spaces impossible by brute force [ESTABLISHED]. The risk is *surrogate validity* — learned approximations may fail outside training distribution, requiring uncertainty quantification and validation against ground truth [CONTESTED].

## 5. AI for Mathematics and Formal Reasoning

AI for mathematics spans theorem proving, conjecture generation and mathematical discovery [ESTABLISHED]. *Theorem proving*: AlphaGeometry (Trinh et al., 2024, Nature) achieved IMO silver-medal-level geometry problem solving by combining a language model with a symbolic deduction engine; AlphaProof (DeepMind, 2024) solved IMO problems at silver-medal level using RL-trained formal provers in Lean; GPT-f (Zheng et al., 2022) pioneered neural theorem proving with language models; LeanDojo (Yang et al., 2024) provides open infrastructure for neural theorem proving [ESTABLISHED]. *Conjecture generation*: FunSearch (Romera-Paredes et al., 2024) combined a pretrained LLM with evolutionary search to discover new constructions for the cap set problem and bin-packing — the first AI-discovered mathematical results published in Nature [ESTABLISHED]. *Autoformalization* translates informal mathematics to formal proofs, enabling machine verification of human proofs [EMERGING].

The boundary between "AI assists mathematicians" and "AI discovers mathematics" is actively debated [CONTESTED]: current systems excel at formal verification and search but lack the intuition and creativity for frontier research [EMERGING]. Benchmarks (miniF2F, ProofNet, PutnamBench) measure progress but may not capture research-level capability [CONTESTED].

## 6. AI Agents for Scientific Research

The most ambitious frontier is AI systems that conduct research autonomously — the "AI scientist" paradigm [EMERGING]. Components include: *literature review* (searching, summarizing, synthesizing papers); *hypothesis generation* (proposing novel research questions or explanations); *experiment design* (selecting informative experiments); *data analysis* (statistical analysis, visualization); *paper writing* (drafting manuscripts); and *peer review* (evaluating others' work) [EMERGING]. Systems like the "AI Scientist" (Weng et al., 2024), "Agent Laboratory" (Schmidgall et al., 2025) and various LLM-based research agents demonstrate end-to-end pipelines, but generated papers contain plausible-sounding but often incorrect claims requiring human validation [CONTESTED].

The epistemic status of AI-generated research is contested: AI can generate hypotheses faster than humans can evaluate them, creating a bottleneck not in generation but in *validation* — the scientific method's core bottleneck shifts from ideation to verification [EMERGING]. Whether AI-generated hypotheses are *novel* (not just recombinations of training data) and *correct* (not just plausible) remains an open empirical question [CONTESTED].

## 7. Automated Laboratories and Self-Driving Science

The convergence of AI and robotics enables *self-driving laboratories*: automated platforms that design, execute and analyze experiments with minimal human intervention [EMERGING]. Examples include A-Lab (materials synthesis, Szymanski et al., 2023), cloud labs (Strateos, Emerald Cloud Lab) providing remote robotic experimentation, and autonomous chemistry platforms optimizing reactions [EMERGING]. These systems close the loop: AI proposes hypotheses → robots execute experiments → AI analyzes results → iterate [EMERGING].

The vision is *autonomous discovery* — AI systems that identify research questions, design experiments, execute them and publish results [HYPOTHESIS]. Current systems handle narrow, well-defined workflows; general scientific autonomy remains far off [CONTESTED]. The bottleneck is not robotics but *scientific judgment* — knowing which experiments are worth doing, which results are surprising, and which conclusions are warranted [EMERGING].

## 8. Evaluation, Validation and the Reproducibility Challenge

Scientific AI faces unique evaluation challenges [ESTABLISHED]. *Predictive accuracy* is necessary but insufficient — a model can predict well on benchmarks but fail to capture underlying mechanisms. *Scientific validity* requires that AI outputs correspond to real phenomena, not artifacts of training data or evaluation design [CONTESTED]. *Discovery quality* — whether AI finds genuinely novel and correct results — is hard to measure; benchmarks may reward recombination over innovation [CONTESTED].

*Reproducibility* is a major concern: AI models are stochastic, training data may be proprietary, and computational experiments may not replicate across hardware/software versions [ESTABLISHED]. The scientific community is developing standards: FAIR principles for scientific data, model cards for scientific AI, and journals requiring AI-assisted research disclosure [EMERGING]. A deeper issue is *epistemic trust*: when AI generates a hypothesis, how do we know it's worth testing? The answer may be that AI accelerates the *search* but humans remain responsible for *judgment* [CONTESTED].

## 9. Applications Across Scientific Domains

Scientific AI spans virtually all disciplines [ESTABLISHED]. *Biology*: protein structure (AlphaFold), gene regulatory networks, single-cell analysis, evolutionary modeling. *Chemistry*: reaction prediction, materials discovery, drug design. *Physics*: neural operators for PDEs, lattice field theory acceleration, particle physics event reconstruction. *Climate*: weather forecasting, climate modeling, extreme event prediction. *Astronomy*: transient classification, exoplanet detection, galaxy morphology. *Medicine*: diagnostic imaging, drug repurposing, clinical trial optimization. *Social sciences*: computational social science, economic modeling, policy simulation. *Humanities*: digital humanities text analysis, historical document processing, cultural heritage preservation [ESTABLISHED].

The pattern is consistent: AI excels at *pattern recognition*, *surrogate modeling* and *search*; it struggles with *causal understanding*, *theoretical insight* and *paradigm-shifting creativity* [CONTESTED]. Scientific AI is most transformative where the bottleneck is computation or data volume, least transformative where the bottleneck is conceptual understanding [EMERGING].

## 10. Algorithmic Approaches: Surrogates, Generative Models and Active Learning

Scientific AI employs a distinctive toolkit. *Neural surrogates* approximate expensive simulators: given inputs (parameters, initial conditions), predict outputs (trajectories, fields, properties) — trained on simulation or experimental data [ESTABLISHED]. Architectures include MLPs for tabular data, CNNs for spatial fields, GNNs for molecular/crystal graphs, transformers for sequential scientific data, and neural operators for function-to-function mappings (e.g., Fourier Neural Operator learning solution operators for PDE families) [ESTABLISHED].

*Generative models* propose novel scientific candidates: VAEs and GANs for molecules/materials, diffusion models for 3D structures (e.g., DiffDock for molecular docking, RFDiffusion for protein design), and flow matching for materials generation [ESTABLISHED]. *Active learning* and *Bayesian optimization* prioritize experiments: select the candidate most likely to improve the model or maximize information gain — crucial when experiments are expensive [ESTABLISHED]. *Physics-informed neural networks* (PINNs) embed physical laws (PDEs, conservation laws) as loss terms, enabling data-efficient learning that respects known physics [ESTABLISHED]. *Symbolic regression* (e.g., PySR, Cranmer et al.) discovers interpretable equations from data — a bridge between ML and scientific theory [ESTABLISHED].

## 11. Scientific Data, Knowledge and Infrastructure

Scientific AI depends on scientific data infrastructure [ESTABLISHED]. *Databases*: Protein Data Bank (PDB), Materials Project, ChEMBL, PubChem, GenBank, astronomical catalogs (SDSS, Gaia) — providing training data at scale [ESTABLISHED]. *Literature*: PubMed, arXiv, Semantic Scholar — mined for knowledge extraction, hypothesis generation and retrieval-augmented generation [EMERGING]. *Simulations*: high-performance computing generates training data for surrogates — the "simulation-to-real" gap requires careful validation [CONTESTED]. *Ontologies and knowledge graphs*: domain ontologies (e.g., Gene Ontology, Materials Ontology) provide structured semantics enabling reasoning over scientific knowledge [ESTABLISHED]. *FAIR principles* (Findable, Accessible, Interoperable, Reusable) guide scientific data management [ESTABLISHED].

The data challenge is that scientific data is often *small*, *noisy*, *heterogeneous* and *expensive* — unlike web-scale internet data. Transfer learning from foundation models pretrained on broad scientific corpora (e.g., molecular LLMs, scientific language models) is an emerging strategy to overcome data scarcity [EMERGING].

## 12. Benchmarks and Evaluation Methodology

Scientific AI evaluation requires domain-specific benchmarks [ESTABLISHED]. *Predictive tasks*: protein structure (CASP competition — the historical gold standard), molecule property prediction (MoleculeNet, TDC), materials property prediction (MatBench), weather forecasting (WeatherBench), PDE solving (PDEBench) [ESTABLISHED]. *Discovery tasks*: novelty of generated candidates (measured by distance from training set), experimental validation rates, and downstream utility (e.g., does a predicted material actually synthesize?) [EMERGING]. *Reasoning tasks*: mathematical proving (miniF2F, PutnamBench), scientific question answering (SciQ, GPQA, Humanity's Last Exam) [ESTABLISHED].

A persistent [CONTESTED] issue is *benchmark saturation and gaming*: models may exploit benchmark artifacts rather than learn underlying science; leaderboard rankings may not reflect real discovery capability. The CASP competition historically provided rigorous blind evaluation for protein structure — a model for how scientific AI benchmarks should work [HISTORICAL]. *Reproducibility* requires releasing code, data and trained models; journals increasingly mandate this for AI-assisted research [EMERGING].

## 13. Historical Development and Comparative Positioning

Scientific AI has deep roots: expert systems for medical diagnosis (MYCIN, 1970s), AI for chess/go demonstrating search+learning, and computational chemistry's long ML tradition [HISTORICAL]. The deep-learning era (2012+) brought CNNs to imaging, GNNs to molecules, and transformers to scientific text; the foundation-model era (2020+) brought large pretrained models to scientific domains [HISTORICAL]. AlphaFold (2020/2021) marked an inflection point — demonstrating that AI could solve a grand challenge previously thought to require decades [HISTORICAL].

Comparatively, scientific AI differs from general AI in its *evaluation standards* (experimental validation, peer review), *data characteristics* (small, noisy, expensive), and *risk profile* (errors can have physical/biological consequences) [ESTABLISHED]. It is more conservative than consumer AI — slower adoption, higher validation requirements — reflecting science's epistemic norms [ESTABLISHED].

## 14. Ethical, Social and Epistemic Considerations

Scientific AI raises unique ethical questions [EMERGING]. *Attribution*: who gets credit when AI contributes to a discovery — the AI developer, the user, or the AI itself? Journals are developing disclosure norms [CONTESTED]. *Bias*: training data may encode historical biases (e.g., underrepresentation of certain diseases, populations, research areas) leading to skewed discoveries [ESTABLISHED]. *Dual use*: AI for drug discovery could be repurposed for harmful purposes; AI for materials could accelerate weapons development [CONTESTED]. *Automation bias*: scientists may over-trust AI outputs, reducing critical scrutiny [ESTABLISHED].

The deepest question is epistemic: does AI-generated science constitute *knowledge* in the same sense as human science? Some argue AI outputs are *simulations* requiring human interpretation; others argue that if predictions are accurate and experimentally validated, the source doesn't matter [CONTESTED]. This connects to philosophy of science (Division 27) and the broader question of machine understanding (Chapter 5; AIIS-01-005).

## 15. Open Problems and Research Agenda

Open problems [EMERGING] include: scientific validity of AI-generated hypotheses; evaluation of discovery quality beyond benchmarks; uncertainty quantification for surrogate models; AI systems that can *explain* why predictions work mechanistically; integration of AI with formal verification for mathematical claims; autonomous laboratories that generalize beyond narrow domains; and the epistemology of AI-generated knowledge — when is an AI output a "discovery" vs. a recombination? A [HYPOTHESIS] frontier is *causal scientific AI* — systems that discover causal mechanisms, not just correlations, enabling genuine theoretical insight [EMERGING]. Another is *multimodal scientific AI* — integrating text, images, spectra and simulation data for holistic understanding [EMERGING].

## 16. Scientific AI Systems and Tooling

The scientific AI ecosystem includes major platforms and tools [ESTABLISHED]. *DeepMind*: AlphaFold, AlphaGeometry, GNoME, GraphCast, AlphaProof — representing the most prominent scientific-AI achievements [ESTABLISHED]. *Academic/open-source*: Hugging Face models for scientific NLP, DeepChem for molecular ML, RDKit for cheminformatics, PyTorch Geometric for GNNs, NVIDIA Modulus/PhysicsNeMo for physics-ML, Astropy ecosystem for astronomy [ESTABLISHED]. *Cloud platforms*: AWS SageMaker, Google Vertex AI, Microsoft Azure offer scientific-AI infrastructure; specialized platforms like Schrödinger (drug discovery), Insilico Medicine, and Recursion provide domain-specific AI tools [ESTABLISHED]. *Literature tools*: Elicit, Consensus, Semantic Scholar, Connected Papers accelerate literature review; scite.ai tracks citation contexts [ESTABLISHED]. *Automated labs*: Emerald Cloud Lab, Strateos, and academic self-driving lab platforms provide robotic experimentation [EMERGING].

The tooling landscape is fragmented — no single platform covers the full scientific-AI pipeline from literature review through hypothesis generation, experiment design, execution and publication [EMERGING]. Integration efforts (e.g., "AI co-scientist" systems combining multiple tools) are emerging [EMERGING].

## 17. Relation to Other Corpus Areas

Scientific AI intersects Domain Intelligence (Division 23), Foundation Models (Division 6), Agents (Division 10), Robotics (automated labs — Chapter 132), Causal AI (Chapter 122; AIIS-25-122), and Knowledge Representation (scientific ontologies — Chapter 47). It is the applied face of AI research, translating general capabilities into domain-specific discovery tools.

## 18. Synthesis and Implications for Practice

For scientific practitioners, AI is most valuable as an *accelerant* for well-defined tasks — structure prediction, surrogate modeling, literature search — rather than a replacement for scientific judgment [ESTABLISHED]. Teams should treat AI outputs as hypotheses requiring experimental validation, not conclusions [ESTABLISHED]. Integration with domain expertise is essential: AI systems that lack scientific context produce plausible-sounding but often incorrect results [CONTESTED]. Investment in data infrastructure — clean datasets, metadata standards, FAIR compliance — pays dividends in model quality [ESTABLISHED].

For research institutions, scientific AI raises governance questions: attribution for AI-assisted discoveries, verification standards for AI-generated results, and training researchers to use AI tools effectively [EMERGING]. Journals are developing policies requiring disclosure of AI contributions and verification of AI-generated content [EMERGING]. Funding agencies increasingly support AI-for-science initiatives — recognizing that AI could accelerate discovery across disciplines [EMERGING].

The deepest implication is epistemic: scientific AI challenges traditional notions of discovery, authorship, and knowledge production — requiring the scientific community to renegotiate its norms in the age of automated research [CONTESTED].

## Conclusion / Synthesis

Scientific AI has achieved [ESTABLISHED] breakthroughs in specific domains — protein structure, materials discovery, weather forecasting, mathematical proving — demonstrating that AI can solve grand challenges when the problem is well-defined and data-rich. Its [EMERGING] frontier is autonomous research — AI systems conducting end-to-end scientific workflows. Its [CONTESTED] question is whether AI-generated hypotheses constitute genuine discovery or sophisticated recombination, and whether the scientific method can be automated without losing its epistemic rigor. For the corpus, scientific AI represents AI's most direct path to accelerating human knowledge production.

Looking ahead, the trajectory points toward increasingly autonomous research workflows — AI systems that identify questions, design experiments, execute them and draft results with diminishing human intervention [HYPOTHESIS]. The bottleneck will shift from generation to validation: as AI produces hypotheses faster than humans can evaluate them, the scientific community must develop new mechanisms for quality control, reproducibility, and epistemic trust [CONTESTED]. Whether this accelerates science or floods it with plausible-sounding mediocrity depends on whether validation infrastructure keeps pace with generation capability [CONTESTED]. For the corpus, scientific AI represents AI's most direct path to expanding human knowledge — and its most profound test of whether machine-generated insights can constitute genuine discovery.

## Cross-References

- Chapter 34 (Multimodal Foundation Models; AIIS-06-034) — multimodal scientific models
- Chapter 53 (Tool-Using Agents; AIIS-10-053) — AI agents for research workflows
- Chapter 131 (AI for Mathematics; AIIS-25-131) — theorem proving and mathematical discovery
- Chapter 132 (AI for Robotics; AIIS-25-132) — automated laboratories
- Chapter 122 (Causal AI; AIIS-25-122) — causal discovery in science
- Chapter 126 itself integrates scientific computing, domain knowledge and AI capabilities

## References / Further Reading

- Jumper, J. et al. (2021). "Highly accurate protein structure prediction with AlphaFold." Nature 596, 583–589.
- Abramson, J. et al. (2024). "Accurate structure prediction of biomolecular interactions with AlphaFold 3." Nature 630, 493–500.
- Merchant, A. et al. (2023). "Scaling deep learning for materials discovery." Nature 624, 80–85.
- Romera-Paredes, B. et al. (2024). "Mathematical discoveries from program search with large language models." Nature 625, 468–475.
- Trinh, T. H. et al. (2024). "Solving olympiad geometry without human demonstrations." Nature 625, 476–482.
- Lam, R. et al. (2023). "GraphCast: Learning skillful medium-range global weather forecasting." Science 382, 1416–1421.
- Price, I. et al. (2024). "Probabilistic weather forecasting with machine learning." Nature 637, 84–90.
- Li, Z. et al. (2020). "Fourier neural operator for parametric partial differential equations." ICLR 2021.
- Wallach, I. et al. (2015). "AtomNet: A deep convolutional neural network for bioactivity prediction." arXiv:1510.02855.
- Szymanski, N. J. et al. (2023). "An autonomous laboratory for the accelerated synthesis of inorganic materials." Nature 624, 86–91.
- Zheng, K. et al. (2022). "GPT-f: Generative pre-trained transformer for autoformalization in Lean." arXiv:2109.00110.
- Yang, K. et al. (2024). "LeanDojo: Theorem proving with retrieval-augmented language models." NeurIPS 2024.
- Weng, Y. et al. (2024). "The AI Scientist: Towards fully automated open-ended scientific discovery." arXiv:2408.06292.
- Schmidgall, S. et al. (2025). "Agent Laboratory: Using LLM agents as research assistants." arXiv:2501.04227.
- Segler, M. H. S., Preuss, M. & Waller, M. P. (2018). "Planning chemical syntheses with deep neural networks and symbolic AI." Nature 555, 604–610.
- Taylor, R. et al. (2023). "AI for Science Report." The Alan Turing Institute.

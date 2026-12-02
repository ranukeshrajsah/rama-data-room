---
title: "AIIS Corpus — Design Specification (authoritative for all agents)"
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/00_CORPUS_ARCHITECTURE/SPECIFICATION.md
document_type: document
last_reviewed: 2026-11-29
---
# AIIS Corpus — Design Specification (authoritative for all agents)

Canonical name: `Artificial_Intelligence_and_Information_Sciences` (AIIS).
Two connected domains: **AI** (perceive, learn, reason, generate, decide, act) and **Information Sciences** (create, organize, represent, store, discover, evaluate, communicate, govern, preserve, use information). Intelligent systems are built on information infrastructures; information infrastructures increasingly use intelligent systems.

## Structure

- 24 numbered divisions (folders `01_` … `24_`), plus support dirs `25_SPECIALIZED_SUBCORPORA`, `26_REFERENCE_COLLECTIONS`, `27_CROSS_DISCIPLINARY_INTEGRATION`, `28_KNOWLEDGE_GRAPH`, `29_GLOSSARIES_DICTIONARIES`, `30_RESEARCH_ARCHIVE`, `31_CASE_STUDIES_APPLICATIONS`, `32_OPEN_PROBLEMS_RESEARCH_AGENDA`, `99_CORPUS_ADMINISTRATION`.
- Chapter files: `CH###_TOPIC_NAME.md` inside the division folder. `###` is a globally unique zero-padded number assigned by the orchestrator (see MASTER_INDEX chapter ranges). Never reuse a number.
- Target: ~500,000 words total across ~150 chapters (~3,300–4,500 words each).

## Chapter format (mandatory)

Every chapter file:

```markdown
---
domain_id: AIIS-<DIV2>-<CH3>     # e.g. AIIS-04-016 ; DIV = division number, CH = chapter number
title: <title>
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: <agent-name>
keywords: [kw1, kw2, kw3]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
---

# <Title>

## Abstract
<150–300 words>

## Keywords
<comma-separated>

## 1. <Section>
... numbered sections covering L1–L5 depth levels ...

## N. Conclusion / Synthesis
## Cross-References
- Chapter ### (Title; AIIS-XX-###) — why relevant
## References / Further Reading
- real, verifiable sources (papers, books, docs, standards)
```

- Evidence labels `[ESTABLISHED]`, `[EMERGING]`, `[HYPOTHESIS]`, `[CONTESTED]`, `[HISTORICAL]` must appear inline on non-trivial claims.
- Distinguish established results from speculation; do not present contested claims as settled.
- Include formal definitions, math where appropriate (LaTeX-style or plain), algorithms/pseudocode where relevant, comparisons, limitations, open problems.
- Cross-references use `Chapter N (Title; AIIS-XX-NNN)`; only reference IDs that exist in MASTER_INDEX ranges (your own assigned range or earlier completed ranges — do not invent IDs outside assigned ranges; prefer referencing your own chapters and well-known division topics by name when unsure).

## Knowledge model (for graph/docs work)

Entities: Concept, Theory, Principle, Definition, Algorithm, Method, Model, Architecture, System, Dataset, Benchmark, ResearchPaper, Researcher, Institution, Standard, Protocol, Software, Application, Experiment, Finding, Hypothesis, Problem, Limitation, Risk, Regulation, CaseStudy.
Relationships (sample): is_a, part_of, subfield_of, based_on, implements, uses, requires, extends, improves, competes_with, contrasts_with, evaluated_by, trained_on, depends_on, developed_by, published_by, applied_to, measured_by, supports, contradicts, explains, causes, associated_with, related_to.

## Division map (24 divisions — write chapters ONLY for your assigned divisions)

### 01 Foundations of AI and Intelligence
Concepts/definitions of AI; natural/artificial/biological/machine/collective intelligence; intelligence vs computation/processing; general vs narrow intelligence; rationality, adaptation, autonomy, agency; learning/reasoning/perception/planning/action; historical development (philosophical ideas, logic, automata, symbolic era, expert systems, statistical ML, neural nets, deep learning, foundation models, hype cycles); theories of intelligence (rational-agent, computational mind, symbolic, connectionist, predictive processing, embodied/situated, distributed, evolutionary, swarm); intelligent-agent foundations (agents/environments, sensors/actuators, goals/utility, state/action/observation, rational/reactive/deliberative/learning agents, partial observability, architectures); philosophy (can machines think, understanding, consciousness, intentionality, meaning/semantics, knowledge/belief, agency/responsibility, limits of computation, strong vs weak AI, AGI debates); core distinctions (intelligence vs consciousness/competence, knowledge vs data, learning vs memorization, reasoning vs pattern matching, prediction vs explanation, optimization vs understanding, autonomy vs automation).

### 02 Mathematical and Computational Foundations
Linear algebra (vectors, matrices, tensors, transformations, eigen, SVD, orthogonality, projections, norms, tensor ops, matrix calculus); calculus & optimization math (derivatives, gradients, Jacobians, Hessians, constrained opt, Lagrange, convexity, numerical/stochastic optimization); probability & statistics (spaces, conditional prob, Bayes, random variables, distributions, expectation/variance, estimation, hypothesis testing, Bayesian inference, Markov processes, decision theory); information mathematics (entropy, conditional entropy, MI, KL, cross-entropy, info gain, MDL, rate-distortion, information bottleneck, information geometry); discrete math & logic (sets, relations, graphs, combinatorics, Boolean/propositional/predicate/modal/temporal logic, proof systems); algorithms & complexity (analysis, P/NP, approximation, randomized, search, graph, parallel, online, distributed); numerical & scientific computing (precision, floating point, stability, autodiff, simulation, Monte Carlo, sampling, numerical LA, reproducibility); ML math (ERM, regularization, generalization, bias-variance, SLT, PAC, VC dim, kernels, concentration, optimization landscapes).

### 03 Classical and Symbolic AI
Problem solving & search (state-space, BFS/DFS, UCS, IDA*, best-first, A*, heuristics, local/beam search, adversarial/game-tree search, CSP); logic-based AI (propositional, FOL, resolution, unification, ATP, logic programming, ASP, description logics, non-monotonic); rule-based systems (production systems, if-then, rule engines, forward/backward chaining, conflict resolution, knowledge acquisition, expert-system construction); planning & scheduling (classical, STRIPS, partial-order, HTN, temporal, resource-constrained, probabilistic, scheduling); constraint reasoning (CSP, propagation, backtracking, arc consistency, SAT, SMT, optimization-based); expert systems (KB, inference engines, explanation, domain expertise, medical/industrial, decision support, maintenance, limitations); hybrid symbolic (neuro-symbolic, differentiable reasoning, neural theorem proving, learned heuristics, symbolic constraints in NNs, LLM-assisted symbolic reasoning).

### 04 Machine Learning
Foundations (definitions, train/val/test, features/labels, models/hypotheses/params, loss, generalization, over/underfitting, regularization, model selection, learning curves); supervised (classification, regression, binary/multiclass/multilabel, ordinal, structured prediction, ranking, cost-sensitive, calibration); unsupervised (clustering, density estimation, latent-variable, dimensionality reduction, manifold, anomaly detection, association rules, representation discovery, topic modeling); semi/weakly supervised (pseudo-labeling, consistency reg, label propagation, weak supervision, noisy/distant labels, incomplete labels); self-supervised (contrastive, masked prediction, autoregressive, predictive, multimodal, pretext tasks, augmentation); reinforcement learning (agents/envs, rewards/returns, MDPs, policies/value, DP, MC, TD, Q-learning, SARSA, policy gradients, actor-critic, deep RL, model-based, offline, safe RL); specialized paradigms (transfer, domain adaptation, multi-task, meta-, few/zero-shot, continual, online, active, federated, distributed, lifelong, causal ML); classical algorithms (lin/log regression, trees, RF, GBM, SVM, kNN, Naive Bayes, GP, k-means, hierarchical, DBSCAN, PCA, HMM); SLT (ERM, generalization bounds, sample complexity, regularization, capacity, inductive bias, distribution shift, OOD); ML engineering (datasets, features, pipelines, HPO, tracking, selection, packaging, monitoring, retraining, lifecycle).

### 05 Deep Learning and Neural Networks
NN foundations (bio inspiration, neurons, perceptrons, activations, layers, feedforward, backprop, gradient descent, init, normalization, regularization); architectures (MLP, CNN, RNN, LSTM/GRU, autoencoders, VAE, ResNet, DenseNet, GNN, transformers, state-space); training (batching, optimizers, LR schedules, clipping, mixed precision, distributed, accumulation, checkpointing, fine-tuning, distillation); representation learning (embeddings, latent spaces, feature hierarchies, distributed/invariant/disentangled reps, collapse, alignment); advanced (scaling, NAS, sparse, MoE, modular, neural memory, associative memory, energy-based, neural ODEs, spiking); interpretability (activation analysis, feature viz, saliency, mechanistic interp, circuits, attribution, representation geometry, internal models).

### 06 Generative AI and Foundation Models
Generative foundations (gen vs disc, distributions, latent-variable, likelihood, sampling, approximate inference, mode collapse, evaluation); architectures (autoregressive, transformer LMs, VAE, GAN, diffusion, score-based, flows, energy-based, hybrids); LLMs (tokenization, embeddings, transformer blocks, attention, pretraining objectives, context windows, scaling laws, instruction tuning, SFT, preference opt, alignment, decoding, quantization, compression, model families); multimodal foundation models (text-image, image-text, audio-text, speech-language, video-language, spatial/action, cross-modal embeddings, fusion, unified reps, multimodal reasoning); RAG (pipelines, ingestion, extraction, chunking, embeddings, vector search, hybrid, reranking, context construction, grounded gen, citations, evaluation, freshness, query transform, graph RAG, agentic retrieval); capabilities (text gen, summarization, translation, code gen, structured output, math, IE, conversation, creative, research, tool use, planning); prompting (design, instruction hierarchy, few-shot, structured, context engineering, optimization, tool-calling, constraints, injection, adversarial, evaluation); agents on foundation models (tool-use, planning, research, coding, browser, workflow, multi-agent orchestration, memory, reflection, decomposition, long-horizon, evaluation); limitations (hallucination, inconsistency, reasoning limits, context sensitivity, data dependence, memorization, bias, calibration, uncertainty, robustness, model collapse, synthetic feedback); open/specialized FMs (open-weight, proprietary, domain-specific, small LMs, on-device, multilingual, scientific, adaptation).

### 07 Natural Language and Speech Intelligence
Linguistic foundations (phonetics/phonology, morphology, syntax, semantics, pragmatics, discourse, variation, multilingualism, typology); NLP (tokenization, POS, parsing, NER, coreference, IE, relation extraction, SRL, sentiment, classification, summarization, QA, MT, generation); language representation (word/subword/contextual/sentence/document embeddings, similarity, cross-lingual, LM reps); speech (ASR, TTS, speaker ID/diarization, enhancement, VAD, emotion/prosody, spoken dialogue, speech translation); dialogue systems (DST, intent, management, context, memory, grounding, mixed-initiative, turn-taking, assistants, conversational search); low-resource/multilingual (documentation, corpora, scripts, transliteration, morphology, low-resource MT, cross-lingual transfer, code-switching, dialects, evaluation).

### 08 Computer Vision and Perception
Foundations (image formation, representation, color, filtering, transforms, features, geometry, camera models); image understanding (classification, detection, segmentation variants, captioning, VQA, retrieval, similarity, scenes); video (classification, action, temporal, tracking, events, summarization, generation, VQA); 3D perception (depth, stereo, point clouds, reconstruction, NeRF, Gaussian splatting, mapping, scene graphs, 3D recognition); visual generation/editing (generation, img2img, inpainting, outpainting, super-res, style transfer, restoration, scenes); hard conditions (occlusion, low light, blur, adversarial, domain shift, sensor fusion, uncertainty, robustness).

### 09 Knowledge Representation and Reasoning
Representation foundations (symbols/referents, concepts/categories, properties/relations, attributes/constraints, entities/identity, events/processes, time/space, context/provenance); ontologies (theory, upper/domain, engineering, alignment, merging, validation, description logics, OWL); knowledge graphs (ER models, RDF, triples/quads, property graphs, schemas, construction, entity resolution/linking, relation extraction, completion, embeddings, reasoning, temporal, provenance); reasoning (deductive/inductive/abductive/probabilistic/causal/temporal/spatial/commonsense/default/non-monotonic/counterfactual); uncertainty (Bayesian/Markov nets, probabilistic/fuzzy/possibility logic, belief revision, evidence combination, confidence, inconsistency); knowledge acquisition (elicitation, extraction, automated, HITL, validation, reconciliation, maintenance); explainable reasoning (explanations, proof traces, rule/graph/causal explanations, evidence-linked answers, quality).

### 10 Autonomous Agents and Multi-Agent Systems
Agent architectures (reactive, deliberative, hybrid, goal/utility-based, learning, cognitive, memory); planning/execution (decomposition, goals, hierarchical, action/tool selection, monitoring, revision, failure recovery, long-horizon); tool-using agents (function calling, APIs, browser, code exec, DB, integration, discovery, reliability, permissions); multi-agent (communication, coordination, cooperation, competition, negotiation, distributed solving, allocation, consensus, collective intelligence, emergence); agent memory/state (working/episodic/semantic/procedural, external, retrieval, consolidation, persistence, editing/forgetting); governance/safety (authority, delegation, approval, verification, audit, sandboxing, constraints, failure propagation).

### 11 Robotics and Embodied Intelligence
Robotics foundations (kinematics, dynamics, actuation, sensors, control, motion planning, manipulation, localization, mapping); intelligent robotics (perception-action, navigation, learning, imitation, RL for robotics, task planning, HRI, collaborative); embodied intelligence (embodied cognition, sensorimotor, interaction, physical reasoning, affordances, morphological computation, developmental); platforms (industrial, mobile, humanoid, quadruped, drones, AVs, surgical, service, agri); simulation (robot sim, digital twins, synthetic envs, sim2real, domain randomization, virtual testing, HIL).

### 12 Computational Intelligence and Optimization
Evolutionary computation (GA, GP, ES, EP, DE, multi-objective); swarm (PSO, ACO, ABC, collective behavior, swarm robotics); fuzzy systems (sets, membership, inference, control, neuro-fuzzy, decisions); nature-inspired/unconventional (immune systems, artificial life, cellular automata, memetic, bio-inspired, reservoir, neuromorphic); optimization (LP, NLP, IP, combinatorial, multi-objective, Bayesian opt, metaheuristics, HPO, AutoML).

### 13 Data Science and Knowledge Discovery
Data foundations (data/info/knowledge, types/structures, structured/semi/unstructured, metadata, provenance, lineage, quality, uncertainty, semantics); acquisition (surveys, sensors, transactions, web, APIs, extraction, scraping, streaming, scientific, synthetic); preparation (cleaning, missing values, dedup, normalization, transformation, integration, entity resolution, labeling, annotation, validation); data mining (patterns, association, classification, clustering, sequential, itemsets, anomaly/outlier, predictive, graph/text/web/process mining); EDA (descriptive, distributions, correlation, multivariate, dim-red, features, visual, hypotheses); visualization (statistical/scientific/info/geospatial/network viz, dashboards, visual analytics, explanation, uncertainty); methods (experiment design, observational, predictive, causal inference, SL, reproducibility, notebooks, docs, communication); governance (ownership, stewardship, access, licensing, retention, sharing, privacy, accountability, frameworks); specialized domains (scientific, geospatial, time-series, graph, text, image/video, audio, biomedical, financial, public-sector).

### 14 Information Theory and Information Science
Foundations (definitions, info vs data/knowledge, measurable quantity, meaning, social resource, physical concept, computational); classical IT (communication systems, source/channel coding, entropy, conditional entropy, MI, capacity, noisy-channel, rate-distortion, compression limits); transmission (signals/messages, channels, encoding/decoding, noise, error correction, loss, redundancy, reliability); algorithmic IT (Kolmogorov complexity, randomness, MDL, compression/model selection, universal computation); semantic/pragmatic info (meaning/reference, semantic info, context, relevance, value, uncertainty, misleading, quality, asymmetry); cognitive info science (processing, attention, memory, perception, seeking, load, decisions, mental models, behavior); social info science (institutions, flows, networks, inequality, access, culture, policy, economies, ecosystems); physical/interdisciplinary (info physics, thermodynamics, Landauer, quantum info, biological info, complex systems, info & computation).

### 15 Information Organization and Knowledge Structures
KOS foundations (theory, conceptual organization, subject/domain analysis, classification principles, taxonomies, ontologies, structures, semantics); classification systems (hierarchical, faceted, enumerative, analytico-synthetic, DDC, UDC, LCC, domain systems); controlled vocabularies (subject headings, thesauri, authority files, synonym control, BT/NT/RT, maintenance); metadata (descriptive, structural, administrative, technical, preservation, rights, provenance, schemas, crosswalks); cataloging (bibliographic description, authority control, rules, FRBR, RDA, Dublin Core, MODS, MARC, identifiers, persistent IDs); semantic web/linked data (URI, RDF, RDFS, OWL, SPARQL, LOD, annotations, schema.org, interoperability, integration); quality (consistency, completeness, coverage, ambiguity, reliability, interoperability, versioning, governance).

### 16 Information Retrieval and Search
Foundations (needs, behavior, relevance, queries, doc representation, indexing, models, ranking, effectiveness); classical IR (Boolean, vector space, TF-IDF, BM25, probabilistic, LM approaches, feedback, expansion, reformulation); modern semantic (dense, neural IR, embeddings, ANN, vector indexes, hybrid, cross-encoders, reranking, similarity, multilingual); search engines (crawling, processing, indexes, inverted indexes, queries, ranking pipelines, presentation, personalization, quality, infrastructure); specialized (enterprise, academic, legal, medical, patent, code, image/video/audio, geo, temporal, CLIR); conversational/generative (QA, RAG, conversational, contextual, multi-hop, agents, citations, synthesis, verification, grounding); evaluation (precision, recall, F1, MAP, MRR, NDCG, hit rate, recall@K, latency, diversity, judgments, satisfaction).

### 17 Databases, Data Engineering and Information Systems
DB foundations (models, relational, algebra, SQL, normalization, transactions, ACID, optimization, indexing, concurrency); architectures (row, columnar, document, KV, graph, time-series, spatial, search, vector, multimodel); distributed (replication, sharding, partitioning, consistency, CAP, consensus, fault tolerance, transactions, streaming); data engineering (ETL/ELT, pipelines, batch, streaming, lakes, warehouses, lakehouses, marts, orchestration, contracts, observability); information systems (theory, transaction processing, MIS, DSS, enterprise, knowledge-based, GIS, health, scientific, public-sector); cloud/edge (cloud, storage, serverless, edge, fog, containers, distributed compute, economics); interoperability (exchange, APIs, schemas, protocols, serialization, semantics, integration, event-driven).

### 18 Knowledge Management and Digital Libraries
KM foundations (explicit/tacit, individual/organizational/collective, creation, acquisition, sharing, transfer, retention); KM systems (knowledge bases, portals, DMS, collaboration, expertise directories, wikis, lessons-learned, DSS); knowledge engineering (acquisition, elicitation, modeling, formalization, validation, maintenance, integration, reuse); digital libraries (collections, repositories, institutional, scholarly comms, preservation, access, full-text, harvesting, interoperability, open access); archives/records (records mgmt, description, digital records, EDM, preservation, authenticity, integrity, chain of custody, accessibility); scientific info infra (repositories, data repos, preprints, databases, RIMs, PIDs, metadata, open science); knowledge lifecycle (creation→retirement).

### 19 Human–Computer Interaction and Human-Centered AI
HCI foundations (human factors, interaction design, UX, usability, accessibility, cognition, perception, mental models, paradigms); interface design (GUI, conversational, voice, multimodal, NUI, adaptive, collaborative, visualization, feedback, patterns); human-AI interaction (AI-assisted work, collaboration, HITL, HOTL, oversight, trust calibration, explainable interfaces, uncertainty, recommendations, control); generative interaction (prompting, continuity, context, multimodal, co-creation, AI-assisted research/programming, mediated decisions, refinement, feedback); accessibility/inclusion (assistive tech, universal design, screen readers, speech, multilingual, low-bandwidth, inclusive/disability-centered, digital divide); evaluation (usability testing, studies, workload, efficiency, satisfaction, trust, performance, error recovery, adoption).

### 20 AI Infrastructure and Systems Engineering
Architecture (serving, inference services, gateways, routing, orchestration, agent runtimes, retrieval, multimodal pipelines, event-driven, integration); model infra (training/inference infra, GPUs, TPUs, distributed training, parallelism types, sharding, checkpoints); optimization (quantization, pruning, distillation, sparse, compilation, kernels, batching, caching, speculative decoding, memory); app engineering (APIs, integration, structured gen, function calling, orchestration, streaming, state, multimodal, errors, observability); MLOps/LLMOps (experiments, registries, versioning, pipelines, eval, monitoring, drift, retraining, rollback); distributed/scalable (inference, clusters, balancing, scaling, fault tolerance, multi-tenant, scheduling, latency, throughput); cost/sustainability (training/inference cost, efficiency, energy, utilization, carbon, sustainable, perf-per-cost); engineering practices (requirements, architecture, contracts, testing, integration, reliability, deployment, incidents, docs, tech debt).

### 21 AI Evaluation, Reliability and Safety
Eval foundations (objectives, benchmarks, datasets, validation, reproducibility, baselines, significance, leakage, contamination); ML eval (classification/regression/ranking metrics, calibration, generalization, robustness, fairness, shift, OOD, uncertainty); foundation-model eval (understanding, reasoning, knowledge, math, coding, factuality, instruction following, multilingual, multimodal, tool use); agent eval (completion, planning, tool selection, execution, recovery, long-horizon, efficiency, intervention, coordination, env-based); reliability (failure analysis, fault tolerance, degradation, redundancy, monitoring, anomaly, incidents, recovery, metrics); AI safety (misspecification, reward hacking, shift, unintended behavior, control/oversight, robustness, interpretability, alignment, misuse, deployment, authority, risk); AI security (adversarial, poisoning, extraction, inversion, membership inference, injection, jailbreaks, tool abuse, compromise, supply chain, model/dataset security); verification/assurance (formal, property, metamorphic, red teaming, stress, safety cases, auditability, independent eval, continuous).

### 22 AI Ethics, Law, Governance and Society
Ethics (moral agency, responsibility, accountability, beneficence, non-maleficence, justice, autonomy, transparency, dignity, decisions); fairness/discrimination (algorithmic/historical/representation/measurement/sampling bias, fairness defs/metrics, mitigation, intersectional, disparate impact); privacy/rights (personal data, protection, consent, minimization, purpose limitation, PPML, differential privacy, federated, anonymization, re-identification); law/regulation (liability, IP, copyright/training data, data protection, automated decisions, consumer protection, product safety, public sector, international governance, compliance); AI governance (institutional/model/data governance, risk mgmt, impact assessment, auditing, documentation, transparency, procurement, accountability); social consequences (employment, productivity, education, public services, media, politics, research, culture, inequality, dependence, power); information integrity (misinformation, disinformation, synthetic media, deepfakes, manipulation, provenance, authentication, fact-checking, literacy, trust); global/geopolitical (competition, strategies, cooperation, sovereignty, dependency, inequality, standards, cross-border data).

### 23 Applied AI and Domain Intelligence
Scientific AI (math, physics, chemistry, biology, materials, astronomy, earth, discovery, hypothesis gen, surrogates); medicine/health (imaging, CDS, NLP, drug discovery, protein/molecular, personalized, HIS, biomed KGs, workflows, eval); business/economics (analytics, financial modeling, fraud, risk, recommendations, customer intel, supply chain, automation, markets, decision intel); education (tutoring, adaptive, assessment, analytics, recommendation, teaching, content gen, personalized); government (automation, decision support, retrieval, analytics, urban, digital infra, responsible); agriculture/environment (precision, crops, soil, pests, monitoring, climate, biodiversity, resources, disaster); industry/manufacturing (predictive maintenance, industrial CV, optimization, quality, robotics, digital twins, planning, knowledge); media/arts/comms (generative art, music, creative, recommendation, journalism, understanding, synthetic media, preservation); transport/infra (AVs, traffic, routing, logistics, monitoring, smart grids, planning); defense/security/emergency (awareness, decision support, disaster, intel analysis, cyber defense, critical infra, oversight).

### 24 Research Frontiers, History and Future Directions
History/intellectual dev (milestones, schools, paradigm shifts, debates, breakthroughs, failures, reproducibility crises, institutions); emerging AI (AGI, ASI as concept, continual/lifelong, autonomous research, reasoning archs, world models, causal, embodied FMs, neuro-symbolic, self-improving); emerging info science (semantic infra, KGs at scale, personal knowledge, machine-readable science, automated KO, intelligent libraries, autonomous discovery, provenance, evolving KBs); new paradigms (neuromorphic, quantum ML, analog, optical, biological, in-memory, brain-inspired, hybrid quantum-classical); open problems (reliable reasoning, grounded understanding, long-term memory, efficient learning, generalization, causal discovery, robust autonomy, multimodal reasoning, validity, HAI collab, interpretability, info integrity); future scenarios (institutions, economy, education, governance, knowledge production, access, cognition, social org, concentration, risks/opportunities).

## Support directories

- `25_SPECIALIZED_SUBCORPORA`: Explainable AI, Causal AI, Trustworthy AI, Federated AI, Edge AI, Scientific AI, Neuro-symbolic AI, Agentic AI, Multimodal AI, AI-for-code, AI-for-math, AI-for-robotics, AI-for-cybersecurity, AI-for-low-resource-languages, AI-for-accessibility, AI-hardware; plus info-science subcorpora (KO, IA, IR, Semantic Web, KG Science, Digital Libraries, Archival Science, Bibliometrics, Information Behavior, KM, Info Governance, Info Viz, Web Science, Digital Curation, Scientific Info Infra) and intersections (AI×neuroscience/cog-sci/linguistics/philosophy/epistemology/methodology/complexity/evolution/info-theory/quantum/bioinformatics/digital-humanities/social-science/info-economics/public-knowledge-infra).
- `26_REFERENCE_COLLECTIONS`: Algorithms, Models, Architectures, Datasets, Benchmarks, Software/Tools, Standards/Protocols, Researchers, Institutions, Research Papers — structured records per Section 7 entity types.
- `27_CROSS_DISCIPLINARY_INTEGRATION`: AI↔Math/Stats/Physics/Bio/Neuro/Psych/Philosophy/Econ/Medicine; InfoSci↔History/Sociology/Linguistics/Library Science.
- `28_KNOWLEDGE_GRAPH`: entity/relationship registries (JSON/YAML), graph exports, validation.
- `29_GLOSSARIES_DICTIONARIES`: Master Glossary, Technical Terminology, Acronyms, Math Notation.
- `30_RESEARCH_ARCHIVE`: primary sources, foundational papers, reviews, standards, reports.
- `31_CASE_STUDIES_APPLICATIONS`: real-world system case studies per division.
- `32_OPEN_PROBLEMS_RESEARCH_AGENDA`: open problems and research opportunities.
- `99_CORPUS_ADMINISTRATION`: progress reports, source registry, version history, change log, quality/coverage reports.

## Cross-cutting layers (apply within chapters)

Historical development · theoretical foundations · algorithms/methods (name, origin, problem, math, mechanism, pseudocode, complexity, I/O, assumptions, strengths, weaknesses, failure modes, variants, comparisons, applications, implementation, evaluation, references) · architectures/systems · datasets/benchmarks · evidence & debate (established vs emerging vs contested vs speculative) · practical implementation · comparative analysis · case studies · open questions.

## Source policy

Prefer Tier-1/2 sources (peer-reviewed papers, foundational works, official specs/standards, official docs). Cite real, verifiable references — author/title/venue/year/DOI-or-URL where known. Never fabricate citations; if unsure of a detail, cite the well-known canonical source (e.g., "Russell & Norvig, AIMA") rather than inventing specifics.

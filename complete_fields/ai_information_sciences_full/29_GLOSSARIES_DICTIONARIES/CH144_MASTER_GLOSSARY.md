---
domain_id: AIIS-29-144
title: Master Glossary — Core Terms of Artificial Intelligence and Information Sciences
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-refcollections
keywords: [glossary, terminology, definitions, AIIS terms, master glossary, controlled vocabulary]
evidence_labels: [ESTABLISHED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/29_GLOSSARIES_DICTIONARIES/CH144_MASTER_GLOSSARY.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Master Glossary — Core Terms of Artificial Intelligence and Information Sciences

## Abstract

This chapter provides the corpus's master glossary: concise definitions of core terms spanning both AIIS domains — Artificial Intelligence (perceive, learn, reason, generate, decide, act) and Information Sciences (create, organize, represent, store, discover, evaluate, communicate, govern, preserve, use information). Terms are organized alphabetically in thematic groups rather than as a single flat list, each with a one-sentence definition, the primary division(s) where the term is developed, and cross-references to related terms. The glossary is selective — covering terms that recur across multiple chapters — and defers deep technical treatment to the division chapters and the companion glossaries (Technical Terminology, Chapter 145; Acronyms, Chapter 146; Mathematical Notation, Chapter 147). Where a term has contested or evolving usage, the entry notes the ambiguity. This glossary serves as the corpus's controlled vocabulary anchor for consistent terminology across all twenty-four divisions.

## Keywords

master glossary, terminology, definitions, controlled vocabulary, AIIS terms, cross-domain vocabulary

## 1. Purpose and Conventions

Each entry follows the format **Term** — definition; primary division(s). Definitions are operational rather than etymological: they state how the corpus uses the term, not every historical sense. Terms marked † have contested or rapidly evolving usage; terms marked ‡ are domain-specific to one division and included because of cross-domain relevance. Where a term is an acronym, the expansion appears in Chapter 146. The glossary is alphabetical within thematic groups to balance scanability with conceptual clustering.

## 2. Core Concepts — Intelligence and AI

**Agent** — An entity that perceives its environment through sensors and acts upon it through actuators to pursue goals; the fundamental unit of AI analysis (Division 01/10). † Whether software systems qualify as "agents" in the philosophical sense is contested.

**Artificial Intelligence (AI)** — The broad field concerned with building systems that perceive, learn, reason, generate, decide and act; encompasses both narrow task-specific systems and the aspiration toward general intelligence (Division 01).

**Autonomy** — The capacity of a system to operate independently of continuous human control; distinct from automation (rule-following without judgment) though the boundary is contested †.

**Benchmark** — A standardized evaluation protocol comprising dataset(s), metric(s) and task definition used to compare systems; see Chapter 139 catalog.

**Black-box model** — A model whose internal mechanisms are not interpretable to humans; contrasted with interpretable/glass-box models (Chapter 121).

**Dataset** — A structured collection of data for training, validation or testing; see Chapter 139.

**Deep learning** — Machine learning using multi-layer neural networks trained by gradient-based optimization (Division 05).

**Foundation model** — A large pretrained model (typically transformer-based) adaptable to many downstream tasks via fine-tuning or prompting (Division 06).

**General intelligence / AGI** — Intelligence applicable across arbitrary domains; whether current systems approach AGI is contested †.

**Hallucination** — The generation of fluent but factually incorrect or unsupported content by generative models (Division 06).

**Intelligence** — The capacity to perceive, learn, reason and act; definitions vary across disciplines †.

**Machine learning (ML)** — Systems that improve performance on a task through experience (data) rather than explicit programming (Division 04).

**Model** — A parameterized function learned from data that maps inputs to outputs; see Chapter 137 catalog.

**Narrow AI / Weak AI** — AI specialized for particular tasks rather than general intelligence; the dominant form of deployed AI (Division 01).

**Overfitting** — Model performance degrading on unseen data due to memorization of training noise; contrasted with underfitting (Division 04).

**Pretraining** — Initial large-scale training of a model on broad data before task-specific adaptation (Division 06).

**Reasoning** — The process of drawing inferences from premises or evidence; spans logical, probabilistic, causal and commonsense varieties (Division 03/09).

**Reinforcement learning (RL)** — Learning through trial-and-error interaction with an environment guided by rewards (Division 04).

**Supervised learning** — Learning from labeled examples mapping inputs to outputs (Division 04).

**Unsupervised learning** — Learning structure from unlabeled data (clustering, density estimation, representation learning) (Division 04).

## 3. Information Concepts — Data, Knowledge, Information

**Data** — Raw observations, measurements or records before interpretation; the substrate from which information is extracted (Division 13).

**Information** — Data endowed with meaning or context; in Shannon's sense, a measurable quantity reducing uncertainty (Division 14).

**Knowledge** — Justified true belief or structured understanding enabling action; distinct from information by its organized, applicable character †.

**Metadata** — Data describing other data (who, what, when, where, how); essential for discovery, preservation and interoperability (Division 15/18).

**Ontology** — A formal specification of concepts and their relationships in a domain; basis of knowledge representation (Division 09/15).

**Provenance** — The documented origin and history of data or content; critical for trust and preservation (Divisions 13/18).

**Schema** — A formal description of the structure, constraints and semantics of data or knowledge (Divisions 15/17).

**Semantic web** — The W3C vision of a web of machine-readable linked data using RDF, RDFS and OWL (Divisions 09/15).

**Taxonomy** — A hierarchical classification scheme organizing concepts into parent–child relationships (Division 15).

**Thesaurus** — A controlled vocabulary with equivalence, hierarchical and associative relationships for indexing and retrieval (Division 15).

**Controlled vocabulary** — A predefined set of authorized terms controlling indexing and retrieval vocabulary (Division 15).

## 4. Machine Learning and Deep Learning Terms

**Activation function** — Nonlinear function applied to neuron outputs enabling deep networks to learn complex mappings (Division 05).

**Attention mechanism** — Learned weighting of input relevance; the core of transformers (Divisions 05/07).

**Backpropagation** — Algorithm computing gradients through a network via the chain rule for training (Division 05).

**Batch normalization** — Normalizing layer inputs during training to stabilize and accelerate convergence (Division 05).

**Convolutional neural network (CNN)** — Architecture using convolution operations exploiting spatial locality; dominant for images (Division 08).

**Dropout** — Randomly deactivating units during training as regularization (Division 05).

**Embedding** — A dense vector representation of discrete objects (words, items, nodes) in continuous space (Divisions 07/16).

**Epoch** — One full pass through the training dataset during model training (Division 04).

**Fine-tuning** — Adapting a pretrained model to a specific task via additional training (Divisions 06/20).

**Gradient descent** — Iterative parameter optimization following the negative gradient of a loss function (Divisions 04/05).

**Hyperparameter** — Configuration parameter set before training (learning rate, architecture size) unlike learned parameters (Division 04).

**Latent space** — Compressed internal representation learned by generative or embedding models (Divisions 05/06).

**Loss function** — Scalar objective measuring model error, minimized during training (Division 04).

**Overfitting / Underfitting** — See Section 2; model capacity mismatches to data complexity (Division 04).

**Regularization** — Techniques (L1/L2, dropout, early stopping) constraining model complexity to improve generalization (Division 04).

**Token** — Atomic unit of text processing (word, subword or character) in NLP models (Division 07).

**Transformer** — Attention-based architecture processing sequences in parallel; foundation of modern LLMs (Divisions 05/06/07).

**Transfer learning** — Leveraging knowledge from one task/domain to improve performance on another (Division 04).

**Vector database** — Specialized store for similarity search over embeddings powering RAG and semantic search (Divisions 16/20).

## 5. NLP, IR and Speech Terms

**Coreference resolution** — Identifying expressions referring to the same entity across a text (Division 07).

**Dialogue system** — Interactive system managing conversational turns, intents and context (Division 07).

**Entity linking** — Connecting text mentions to canonical knowledge-base entities (Division 16/09).

**Information retrieval (IR)** — Finding relevant documents or information in response to queries (Division 16).

**Inverted index** — Data structure mapping terms to document lists enabling efficient search (Division 16).

**Named entity recognition (NER)** — Identifying and classifying entities (persons, organizations, locations) in text (Division 07).

**Part-of-speech tagging** — Assigning grammatical categories to words (Division 07).

**Query** — A user's information need expressed in natural or formal language (Division 16).

**Ranking** — Ordering retrieved documents by estimated relevance (Division 16).

**Relevance** — The degree to which a document satisfies a user's information need; judgment-dependent †.

**RAG (retrieval-augmented generation)** — Generating answers grounded in retrieved documents (Divisions 06/16).

**Semantic search** — Retrieval based on meaning/embeddings rather than lexical matching (Division 16).

**Speech recognition** — Converting spoken audio to text (Division 07).

**Summarization** — Producing condensed representations of documents (extractive or abstractive) (Division 07).

## 6. Knowledge, Reasoning and Agents Terms

**Belief** — An agent's internal representation of world state; may be uncertain or incorrect (Divisions 01/09).

**Causal inference** — Reasoning about cause–effect relationships distinguishing correlation from causation (Division 22/cross-disciplinary).

**Commonsense reasoning** — Reasoning using everyday implicit knowledge absent from formal rules (Division 03/09).

**Knowledge graph** — Graph-structured knowledge base of entities and relations queryable via graph queries (Divisions 09/15/16).

**Multi-agent system** — Multiple interacting agents coordinating, cooperating or competing (Division 10).

**Planning** — Decomposing goals into action sequences under constraints (Divisions 03/10).

**Reasoning engine** — System component performing inference over a knowledge base (Divisions 03/09).

**State** — An agent's current condition/world representation; action changes state (Division 01/10).

**Utility** — A measure of preference over outcomes guiding rational choice (Divisions 01/12).

## 7. Information Systems and Infrastructure Terms

**API** — Application programming interface enabling software components to interact (Division 17/20).

**Database** — Organized collection of structured data managed by a DBMS (Division 17).

**Data warehouse** — Centralized repository for analytical querying of structured data (Division 17).

**Data lake / Lakehouse** — Storage architectures separating raw storage from analytical compute (Division 17).

**Digital library** — Organized collection of digital resources with cataloging, access and preservation services (Division 18).

**ETL/ELT** — Extract-transform-load/load-transform-extract data integration pipelines (Division 17).

**Index** — Data structure enabling efficient lookup/retrieval (Divisions 16/17).

**Interoperability** — The ability of systems to exchange and use information across boundaries (Divisions 15/17).

**Linked data** — The practice of publishing data as interlinked RDF resources on the web (Division 15).

**Metadata** — See Section 3; structured description of resources (Divisions 15/18).

**MLOps** — Practices for operationalizing ML systems: versioning, monitoring, deployment, retraining (Division 20).

**Ontology** — See Section 3 (Divisions 09/15).

**Open access** — Making research outputs freely available; a movement and infrastructure (Division 18).

**Pipeline** — Sequenced data processing stages from ingestion to output (Divisions 16/17/20).

**Repository** — Organized store for managing and preserving digital assets (Divisions 17/18).

**Streaming** — Continuous real-time data processing versus batch (Division 17).

## 8. Evaluation, Safety and Ethics Terms

**Adversarial example** — Input crafted to cause model misclassification while appearing normal (Divisions 21/22).

**Algorithmic bias** — Systematic unfairness in algorithmic outcomes across groups (Division 22).

**Calibration** — How well predicted probabilities match observed frequencies (Division 21).

**Fairness** — Normative and measurable properties of equitable algorithmic treatment; definitions contested † (Division 22).

**Hallucination** — See Section 2 (Division 06).

**Interpretability** — The degree to which model mechanisms are understandable to humans (Chapter 121).

**Privacy** — Protection of personal information; includes differential privacy, federated learning (Divisions 21/22).

**Robustness** — Model stability under perturbations, distribution shift and adversarial conditions (Division 21).

**Trustworthy AI** — Umbrella term for AI meeting requirements of lawfulness, ethics and robustness (Chapter 123).

## 9. Cross-Domain Bridge Terms

**Intelligent system** — Any system exhibiting learning, reasoning or autonomous behavior; the unifying object of AIIS (Division 01).

**Information infrastructure** — The technical, institutional and human systems enabling information creation, flow and use (Divisions 14–18).

**Knowledge discovery** — Extracting patterns, models and insights from data (Division 13).

**Semantic gap** — The mismatch between low-level data representations and high-level human meaning; central problem of information science (Divisions 08/14/15).

**Socio-technical system** — Systems where technical and social components co-determine outcomes; framing for governance (Divisions 19/22).

## 10. Vision, Robotics and Multimodal Terms

**Bounding box** — Rectangular region localizing an object in an image (Division 08).

**Computer vision** — AI subfield enabling machines to interpret visual information (Division 08).

**Diffusion model** — Generative model learning to reverse a noise-adding process (Divisions 06/08).

**Embodied AI** — Intelligence manifest through physical bodies interacting with environments (Division 11).

**GAN** — Generative adversarial network; generator–discriminator framework for synthesis (Division 06).

**Instance segmentation** — Pixel-level classification distinguishing individual object instances (Division 08).

**Object detection** — Locating and classifying objects within images (Division 08).

**Point cloud** — Set of 3D points representing object/environment surfaces (Division 08/11).

**Robotics** — Design of machines that sense, plan and act in physical environments (Division 11).

**SLAM** — Simultaneous localization and mapping; robot pose estimation and map building (Division 11).

**VAE** — Variational autoencoder; probabilistic latent-variable generative model (Division 06).

**Vision-language model (VLM)** — Model jointly processing images and text for understanding or generation (Divisions 06/08).

## 11. Generative AI and Alignment Terms

**Alignment** — Effort to ensure AI systems pursue intended goals/values (Divisions 06/22).

**Chain-of-thought** — Prompting technique eliciting step-by-step reasoning traces (Division 06).

**Context window** — Maximum token span a model can process in one inference (Division 06).

**Decoding** — Method converting model outputs into tokens/text (greedy, sampling, beam) (Division 07).

**Diffusion** — See Section 10; noise-reversal generation (Division 06).

**Fine-tuning** — See Section 4; task adaptation of pretrained models.

**Instruction tuning** — Fine-tuning on instruction–response pairs to follow commands (Division 06).

**LLM** — Large language model; transformer pretrained on massive text corpora (Division 06).

**MoE** — Mixture-of-experts; sparse activation of expert subnetworks (Division 05/06).

**Multimodal** — Processing multiple data types (text, image, audio, video) jointly (Division 06).

**Prompt** — Input instruction/context given to a generative model (Division 06).

**RLHF** — Reinforcement learning from human feedback; preference-based alignment method (Division 06).

**Tokenization** — Segmenting text into subword units for model input (Division 07).

## 12. Infrastructure, Evaluation and Governance Terms

**Benchmark** — See Section 2; standardized evaluation protocol (Chapter 139).

**Container** — Isolated software package with dependencies for portable deployment (Division 20).

**Drift** — Performance degradation as data/model environments change over time (Division 20/21).

**Edge AI** — AI inference on local/edge devices rather than cloud (Chapter 125).

**Federated learning** — Distributed training keeping data on client devices (Chapter 124).

**Inference** — Using a trained model to produce outputs on new inputs (Division 20).

**Interpretability** — See Section 8; model transparency methods (Chapter 121).

**MCP** — Model Context Protocol; standard for tool/resource access by agents (Division 20).

**Monitoring** — Continuous observation of system behavior, drift and failures (Division 20/21).

**ONNX** — Open Neural Network Exchange; model interchange format (Division 20).

**Quantization** — Reducing model precision (e.g., FP16→INT8) for efficiency (Division 20).

**RAG** — See Section 5; retrieval-augmented generation pipeline (Divisions 06/16).

**Red teaming** — Adversarial testing of systems for vulnerabilities (Division 21/22).

## 12. Data Engineering, Scientific and Domain Terms

**Anomaly detection** — Identifying rare/outlying instances deviating from norms (Division 13).

**Association rules** — Mining co-occurrence patterns (market basket analysis) (Division 13).

**Batch vs streaming** — Periodic vs continuous data processing paradigms (Division 17).

**Data cleaning** — Correcting errors, missing values, duplicates in datasets (Division 13).

**Data lineage** — Tracking data's origin, transformations and dependencies (Division 17).

**Data mart** — Subject-specific subset of a data warehouse (Division 17).

**Data quality** — Fitness-for-purpose dimensions: accuracy, completeness, consistency, timeliness (Division 13).

**Denormalization** — Intentionally duplicating data for query performance (Division 17).

**Entity resolution** — Determining whether records refer to the same real-world entity (Divisions 13/15).

**Feature engineering** — Constructing informative input representations from raw data (Division 13/04).

**Index** — Data structure enabling efficient lookup; inverted, vector, spatial (Divisions 16/17).

**Materialized view** — Precomputed query result stored for fast retrieval (Division 17).

**OLAP cube** — Multi-dimensional analytical aggregation structure (Division 17).

**Normalization (database)** — Structuring data to reduce redundancy via normal forms (Division 17).

**Sharding** — Horizontal partitioning of data across nodes (Division 17).

** Slowly changing dimension** — Handling temporal attribute changes in warehouses (Division 17).

**Time series** — Data points indexed by time; forecasting and anomaly detection (Divisions 13/23).

**Geospatial data** — Location-referenced data; GIS, spatial indexing, coordinates (Division 23).

**Biomedical NLP** — Clinical text processing: de-identification, coding, phenotyping (Division 23).

**Digital twin** — Virtual replica of physical system for simulation/monitoring (Division 20/23).

## 13. Conclusion and Usage Notes

This glossary anchors the corpus's vocabulary; the companion glossaries provide depth (CH145), compression (CH146) and formal notation (CH147). Terms evolve — readers should treat definitions as corpus-conventional rather than universal, and consult division chapters for operational detail. Contested terms are flagged † throughout to maintain the corpus's evidence-labeling discipline.

## Cross-References

- Chapter 145 (Technical Terminology; AIIS-29-145) — ML/DL/NLP/IR depth
- Chapter 146 (Acronyms; AIIS-29-146) — abbreviations
- Chapter 147 (Mathematical Notation; AIIS-29-147) — formal symbols
- Chapter 136–140 (Reference catalogs; AIIS-26-136–140) — concrete entities for abstract terms

## References / Further Further Reading

- Russell, S. & Norvig, P. (2021). *AIMA* (4th ed.). Pearson. — agent and AI terminology.
- Jurafsky, D. & Martin, J. H. (2024). *Speech and Language Processing*. — NLP terminology.
- Manning, C. D., Raghavan, P. & Schütze, H. (2008). *Introduction to Information Retrieval*. — IR terminology.
- Borko, H. (1968). "Information Science: What Is It?" *American Documentation* 19(1). — field-defining terminology.
- Hjorland, B. (2005). "Library and Information Science: Does the Field Exist?" *JASIST* 56(5). — IS terminology.

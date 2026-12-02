---
domain_id: AIIS-29-145
title: Technical Terminology — Machine Learning, Deep Learning, NLP and Information Retrieval
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-refcollections
keywords: [technical terminology, machine learning, deep learning, NLP, information retrieval, definitions, glossary]
evidence_labels: [ESTABLISHED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/29_GLOSSARIES_DICTIONARIES/CH145_TECHNICAL_TERMINOLOGY.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Technical Terminology — Machine Learning, Deep Learning, NLP and Information Retrieval

## Abstract

This chapter provides technical-depth definitions for the specialized vocabulary of the corpus's core computational disciplines: machine learning (Divisions 04–05), natural language processing and speech (Division 07), computer vision (Division 08), and information retrieval and search (Division 16). Each entry gives the term, a precise technical definition, the division(s) where it is developed, and usage notes where meaning is contested or context-dependent. The glossary assumes the reader has the Master Glossary (Chapter 144) for cross-domain terms and focuses on the operational vocabulary a practitioner or researcher needs. Terms are grouped by subfield and ordered roughly from foundational to advanced. Where definitions vary across communities, the dominant corpus usage is given with alternatives noted.

## Keywords

technical terminology, machine learning vocabulary, deep learning terms, NLP terminology, IR terminology, definitions

## 1. Machine Learning Terminology

**Bias–variance tradeoff** — The decomposition of generalization error into bias (systematic error from model class limitations) and variance (sensitivity to training data); regularization manages this tradeoff (Division 04).

**Classification** — Predicting a discrete class label for inputs; variants include binary, multiclass and multilabel (Division 04).

**Clustering** — Unsupervised grouping of similar instances; algorithms include k-means, hierarchical, DBSCAN, spectral (Division 04/13).

**Cross-validation** — Resampling procedure partitioning data into folds for robust model evaluation; k-fold is standard (Division 04).

**Empirical risk minimization (ERM)** — Learning by minimizing average loss over training data; the formal foundation of supervised ML (Division 04).

**Ensemble methods** — Combining multiple models to improve accuracy: bagging (Random Forest), boosting (GBM, XGBoost), stacking (Divisions 04/13).

**Feature** — An input variable/attribute used by a model; feature engineering constructs informative representations (Division 04/13).

**Generalization** — Performance on unseen data drawn from the same distribution; the central goal of learning (Division 04).

**Label** — The target output in supervised learning (Division 04).

**Learning curve** — Plot of performance vs training-set size; diagnostic for bias/variance and data sufficiency (Division 04).

**Likelihood** — Probability of observed data given parameters; maximized in maximum-likelihood estimation (Division 04/02).

**Loss vs objective vs metric** — Loss is the training signal; objective includes regularization; metric is the evaluation measure — frequently conflated †.

**Overfitting** — Low training error, high test error from memorization; mitigated by regularization, early stopping, more data (Division 04).

**Regression** — Predicting continuous numeric outputs (Division 04).

**Regularization** — L1 (lasso, sparsity), L2 (ridge, shrinkage), elastic net, dropout; constrains complexity (Division 04/05).

**Semi-supervised learning** — Learning from labeled + unlabeled data via pseudo-labeling, consistency regularization (Division 04).

**Self-supervised learning** — Learning representations from the data's own structure (masked prediction, contrastive) without labels (Division 04/05).

**Support vector machine** — Max-margin classifier; kernel trick enables nonlinear boundaries (Division 04).

**Training/validation/test split** — Partition of data for fitting, model selection and unbiased evaluation (Division 04).

**Weak supervision** — Learning from noisy, imprecise or programmatic labels (Snorkel lineage) (Division 04).

## 2. Deep Learning Terminology

**Activation function** — Nonlinearity (ReLU, GELU, sigmoid, tanh) enabling deep networks to approximate complex functions (Division 05).

**Attention** — Content-based weighting of token relevance via query–key–value dot products; O(n²) in sequence length (Divisions 05/07).

**Autograd** — Automatic differentiation computing gradients through computation graphs; backbone of DL training (Division 05/20).

**Backpropagation** — Reverse-mode gradient computation through layers via the chain rule (Division 05).

**Batch** — Subset of data processed in one optimization step; batch size affects gradient noise and throughput (Division 04/20).

**Batch normalization** — Normalizing activations per batch to reduce internal covariate shift (Ioffe & Szegedy, 2015) (Division 05).

**Bidirectional vs unidirectional** — Whether a model conditions on both past and future context (encoder) or only past (decoder) (Division 07).

**Causal attention** — Mask preventing positions from attending to future tokens in autoregressive models (Division 06/07).

**Checkpointing** — Saving model weights during training for recovery; also gradient checkpointing for memory (Division 20).

**Convolution** — Learned local filter operation exploiting spatial/temporal structure; parameter sharing (Division 08/05).

**Data parallelism** — Splitting batches across devices with synchronized gradients; vs model/pipeline parallelism (Division 20).

**Dropout** — Random unit deactivation during training; approximates ensemble regularization (Division 05).

**Early stopping** — Halting training when validation performance plateaus to prevent overfitting (Division 04).

**Epoch** — One pass over the full training set (Division 04).

**Fine-tuning** — Continued training on task data; full vs parameter-efficient (LoRA, adapters) (Division 06/20).

**Gradient** — Vector of partial derivatives of loss w.r.t. parameters; descent direction (Division 02/04).

**Gradient clipping** — Rescaling gradients exceeding a norm threshold to stabilize training (Division 05/20).

**Gradient vanishing/exploding** — Pathological gradient magnitudes in deep networks; addressed by initialization, normalization, gating (Division 05).

**Hidden layer** — Intermediate layer between input and output in feedforward networks (Division 05).

**Inference** — Forward pass producing predictions without gradient computation (Division 20).

**Learning rate** — Step size for parameter updates; schedule (warmup, decay, cosine) is critical (Division 05/20).

**Mixed precision** — Training with FP16/BF16 alongside FP32 master weights for speed/memory (Division 20).

**Momentum** — Exponentially-weighted velocity in gradient descent reducing oscillation (Division 04/05).

**Optimizer** — Algorithm updating parameters: SGD, Adam, AdamW (Loshchilov & Hutter decoupled weight decay) (Division 05).

**Positional encoding** — Injecting sequence-order information into order-invariant attention (Division 05/07).

**Residual connection** — Skip connection adding layer input to output enabling deep training (He et al., 2016) (Division 05/08).

**Softmax** — Exponential normalization converting logits to probabilities over classes/tokens (Division 04/07).

**Temperature** — Scaling factor in softmax controlling output sharpness; sampling diversity (Division 07).

**Token** — Atomic text unit (subword via BPE/SentencePiece) processed by models (Division 07).

**Weight decay** — L2-style regularization on parameters, decoupled in AdamW (Division 05).

## 3. NLP Terminology

**Coreference** — Expressions referring to the same entity; resolution links them (Division 07).

**Dependency parsing** — Analyzing grammatical relations between words as a tree (Division 07).

**Discourse** — Text structure beyond sentence level; coherence, anaphora, topic structure (Division 07).

**Embedding (word/sentence/document)** — Dense vector representations capturing semantic similarity (Division 07).

**Entity recognition/linking** — Detecting named entities and linking to knowledge bases (Division 07/09).

**Language model (LM)** — Probability distribution over token sequences; pretrained LMs are foundation models (Division 07/06).

**Lemma vs stem** — Canonical dictionary form vs crude suffix-stripped form for text normalization (Division 07).

**Machine translation** — Automatic translation between languages (Division 07).

**Morphology** — Word-internal structure: inflection, derivation, compounding (Division 07).

**Named entity recognition (NER)** — Classifying entity mentions (PER, ORG, LOC, MISC) (Division 07).

**Parsing** — Recovering syntactic structure (constituency or dependency) from text (Division 07).

**Part-of-speech (POS) tagging** — Assigning grammatical categories to tokens (Division 07).

**Pragmatics** — Meaning beyond literal semantics: implicature, politeness, context (Division 07/27).

**Preprocessing** — Text normalization: tokenization, lowercasing, stopword removal, stemming (Division 07/16).

**Relation extraction** — Identifying semantic relations between entities in text (Division 07/09).

**Semantic role labeling (SRL)** — Identifying who did what to whom in predicate-argument structure (Division 07).

**Sentiment analysis** — Classifying expressed opinions/emotions in text (Division 07).

**Subword tokenization** — BPE, WordPiece, SentencePiece; balances vocabulary size vs sequence length (Division 07).

**Syntax** — Rules governing sentence structure; constituency vs dependency grammars (Division 07).

**TF-IDF** — Term frequency–inverse document frequency weighting for retrieval/classification (Division 16).

**Tokenization** — Segmenting text into units for processing (Division 07).

**Translation memory** — Stored previous translations reused for consistency (Division 07/15).

**Word sense disambiguation** — Selecting correct meaning of polysemous words from context (Division 07).

## 4. Information Retrieval Terminology

**Ad-hoc retrieval** — One-off queries against a document collection (vs filtering/navigational) (Division 16).

**BM25** — Probabilistic ranking function with TF saturation and length normalization; production standard (Division 16).

**Boolean retrieval** — Exact-match AND/OR/NOT queries; precise but no ranking (Division 16).

**Crawling** — Automated fetching of web pages for indexing (Division 16).

**Dense retrieval** — Embedding-based semantic matching vs sparse lexical matching (Division 16).

**Document frequency (df)** — Number of documents containing a term; inverse weighting basis (Division 16).

**Evaluation metrics** — Precision, recall, F1, MAP, MRR, NDCG, hit rate, recall@k (Division 16/21).

**Feedback** — Using relevance judgments to reformulate queries or reweight terms (Division 16).

**Fielded search** — Querying structured metadata fields (author, date, title) vs full text (Division 16).

**Hybrid retrieval** — Combining sparse (BM25) and dense (embedding) signals via fusion/reranking (Division 16).

**Indexing** — Building searchable representations: inverted indexes, vector indexes, knowledge graphs (Divisions 16/17).

**Inverted index** — Term→postings-list mapping enabling efficient retrieval (Division 16).

**Learning to rank** — Training ranking models on relevance labels (LambdaMART, neural LTR) (Division 16).

**Query expansion** — Adding terms to improve recall (pseudo-relevance feedback, thesaurus) (Division 16).

**Relevance feedback** — User judgments used to refine subsequent queries (Division 16).

**Reranking** — Second-stage scoring of retrieved candidates with expensive models (cross-encoders) (Division 16).

**Snippet/extractive answer** — Short text spans returned as answers vs full documents (Division 16).

**Term frequency (tf)** — Count of term occurrences in a document (Division 16).

**Vector space model** — Documents/queries as term vectors; cosine similarity for ranking (Division 16).

## 5. Speech and Audio Terminology

**Acoustic model** — Maps audio features to phonetic units (Division 07).

**ASR** — Automatic speech recognition; speech-to-text (Division 07).

**Diarization** — Identifying who spoke when in multi-speaker audio (Division 07).

**Emotion/prosody recognition** — Inferring affective state from speech patterns (Division 07).

**MFCC** — Mel-frequency cepstral coefficients; standard acoustic features (Division 07).

**Phoneme** — Smallest contrastive sound unit in a language (Division 07).

**Speaker identification** — Recognizing known speakers vs diarization (unknown) (Division 07).

**Speech synthesis/TTS** — Generating natural speech from text (Division 07).

**VAD** — Voice activity detection; segmenting speech from silence (Division 07).

**Wake word** — Trigger phrase activating voice assistants (Division 07).

## 6. Vision Terminology

**Augmentation** — Transformations (crop, flip, color jitter) expanding training data (Division 08).

**Bounding box** — Rectangular object localization coordinates (Division 08).

**Convolution** — Learned local filter; parameter sharing across spatial positions (Division 08).

**Depth estimation** — Predicting per-pixel distance from camera (Division 08).

**Instance segmentation** — Per-instance pixel masks vs semantic segmentation's class masks (Division 08).

**IoU** — Intersection over union; bounding-box/mask overlap metric (Division 08).

**Object detection** — Localize + classify objects: R-CNN, YOLO, DETR families (Division 08).

**Optical flow** — Per-pixel motion estimation between frames (Division 08).

**Panoptic segmentation** — Unified thing+stuff segmentation (Division 08).

**Receptive field** — Input region influencing a neuron's output (Division 08).

**Segmentation** — Pixel-level classification: semantic, instance, panoptic (Division 08).

**Stereo vision** — Depth from binocular disparity (Division 08).

**Tracking** — Maintaining object identity across video frames (Division 08).

**Transfer learning** — See Section 1; fine-tuning pretrained vision models (Division 08).

## 7. Knowledge Representation and Reasoning Terminology

**Abduction** — Inference to best explanation; hypothesis generation (Division 09).

**Causal model** — Directed graph encoding cause–effect relationships (Division 09/22).

**Description logic** — Formal knowledge-representation language underpinning OWL (Division 09/15).

**Description vs assertion** — TBox (terminology) vs ABox (facts) in description logics (Division 09).

**First-order logic** — Predicate logic with quantifiers; foundation of symbolic AI (Division 03/09).

**Frame problem** — Representing what does not change across actions (Division 03/27).

**Knowledge base** — Structured store of facts/rules enabling inference (Divisions 03/09).

**Non-monotonic reasoning** — Conclusions retractable by new information (default logic) (Division 09).

**Ontology** — See Master Glossary; formal concept specification (Divisions 09/15).

**OWL** — Web Ontology Language; description-logic-based ontology standard (Division 15).

**Probabilistic graphical model** — Graph encoding conditional dependencies: Bayesian/Markov nets, factor graphs (Division 09).

**Provenance** — Documented origin/history of information (Divisions 13/18).

**RDF** — Resource Description Framework; graph data model of subject–predicate–object triples (Division 15).

**Resolution** — Inference rule unifying complementary literals in logic programming (Division 03).

**SPARQL** — Query language for RDF graphs (Division 15).

**Temporal reasoning** — Reasoning about time: ordering, duration, persistence (Division 09).

## 8. Evaluation and Metrics Terminology

**Accuracy** — Fraction of correct predictions; misleading under class imbalance †.

**AUC-ROC** — Area under receiver-operating curve; threshold-independent discrimination (Division 21).

**Calibration error** — Discrepancy between predicted probabilities and observed frequencies (Division 21).

**Confusion matrix** — Table of TP/FP/TN/FN enabling derived metrics (Division 21).

**F1 score** — Harmonic mean of precision and recall (Division 21).

**MAP/MRR/NDCG** — Ranking metrics: mean average precision, mean reciprocal rank, normalized discounted cumulative gain (Divisions 16/21).

**Precision/recall** — Relevant retrieved fraction vs relevant retrieved proportion (Divisions 16/21).

**Perplexity** — Exponentiated average negative log-likelihood; LM quality measure (Divisions 07/21).

**Statistical significance** — Whether observed differences exceed chance (p-values, CIs, effect sizes) (Division 21).

**Throughput/latency** — System performance: requests/time vs time/request (Division 20).

## 9. Optimization, Systems and Agent Terminology

**Adaptive optimizer** — Optimizers adjusting per-parameter learning rates: Adam, AdamW, AdaGrad, RMSProp (DL/ML).

**Batch size** — Number of samples per gradient step; affects noise, memory and throughput (ML/INF).

**Beam search** — Width-limited breadth-first decoding keeping top-$k$ partial sequences (NLP).

**Checkpoint** — Saved model state enabling recovery/resumption (INF/ML).

**Curriculum learning** — Training on progressively harder examples (ML).

**Distributed training** — Multi-device/multi-node parallel training: data, model, pipeline parallelism (INF/ML).

**Early stopping** — See Section 1; halting on validation plateau (ML).

**Gradient accumulation** — Summing gradients over micro-batches before updating (INF/ML).

**Hyperparameter optimization** — Search over configuration space: grid, random, Bayesian (ML/INF).

**KV cache** — Stored key/value tensors accelerating autoregressive decoding (NLP/INF).

**Learning rate schedule** — LR trajectory over training: warmup, decay, cosine, cyclic (DL).

**Mixed precision** — FP16/BF16 training with FP32 master weights (DL/INF).

**Quantization** — Reduced-precision weights/activations (INT8, INT4) for efficiency (DL/INF).

**Speculative decoding** — Draft-model proposals verified by target model for faster generation (NLP/INF).

**Tool use / function calling** — Model invoking external APIs/tools with structured arguments (APP/NLP).

**Agent loop** — Observe–reason–act cycle for autonomous systems (APP/KR).

**Memory (working/episodic/semantic/procedural)** — Agent memory types: immediate, experienced, knowledge, skill (APP).

**Retrieval index** — Searchable structure over embeddings: HNSW, IVF, PQ (IR/INF).

**Re-ranking** — Second-stage scoring with expensive models (cross-encoders) (IR).

**Streaming vs batch** — Continuous vs periodic data processing paradigms (INF).

**Orchestration** — Coordinating multi-step pipelines/agents: Airflow, Prefect, LangGraph (INF/APP).

**Conformal prediction** — Distribution-free uncertainty quantification with coverage guarantees (ML/EVAL).

**Calibration** — Alignment of predicted probabilities with empirical frequencies (ML/EVAL).

**OOD detection** — Identifying inputs outside training distribution (ML/EVAL).

**Adversarial robustness** — Stability under malicious perturbations (SEC/EVAL).

**Membership inference** — Attack determining whether a record was in training data (SEC).

**Model inversion/extraction** — Attacks recovering training data or model parameters (SEC).

**Data poisoning** — Corrupting training data to degrade or backdoor models (SEC).

**Prompt injection** — Malicious instructions embedded in inputs hijacking model behavior (SEC/APP).

**Jailbreak** — Prompt crafted to bypass model safety constraints (SEC/APP).

## 10. Vision-Language and Multimodal Terminology

**Vision–language model (VLM)** — Joint image–text model for understanding, captioning, VQA (Div 06/08).

**Cross-modal embedding** — Shared vector space aligning representations across modalities (Div 06/08).

**Contrastive learning** — Training embeddings so paired samples are close, unpaired far (CLIP, SimCLR) (Div 04/08).

**Promptable segmentation** — Segment Anything-style interface: points/boxes/masks as prompts (CV).

**Grounding** — Linking text spans to image regions or vice versa (VLM/Grounded-LM).

**OCR-free document understanding** — End-to-end models reading documents without explicit OCR pipelines (Donut lineage) (Div 07/16).

**Temporal grounding** — Localizing events in video by text queries (Div 08).

**Chain-of-thought (CoT)** — Step-by-step reasoning elicited via prompting; also trained reasoning (NLP/APP).

**Tool use / function calling** — Structured API invocation by models; schema-constrained outputs (APP/NLP).

**Structured output / JSON mode** — Constraining generation to valid schemas for reliable parsing (APP/NLP).

**Context engineering** — Curating what enters the context window: retrieval, memory, instructions (APP/NLP).

## 11. Agentic, Safety, and Governance Terminology

**Agentic AI** — Systems that plan multi-step tasks, invoke tools, and act in environments with partial autonomy rather than producing single-shot outputs; distinguished from generative AI by persistence, tool use, and goal-directed behavior (Division 10/25).

**Alignment** — The research program of making AI systems pursue intended human goals/values; techniques include RLHF, constitutional AI, debate, and scalable oversight (Divisions 21/24).

**Artificial general intelligence (AGI)** — Hypothetical AI matching or exceeding human cognitive performance across economically valuable tasks; definitions vary and remain contested (Chapter 1/117).

**Automated decision-making (ADM)** — Systems that make or substantially inform decisions about individuals without meaningful human review; subject to GDPR Article 22 and similar rights-based regulation (Division 22).

**Benchmark contamination** — Leakage of test-set items into training data, inflating benchmark scores; detected via n-gram overlap and performance on post-cutoff items (Divisions 21/26).

**Capability vs alignment** — The distinction between what a system *can* do and what it *should* do; the central concern of AI safety research (Divisions 21/24).

**Constitutional AI** — Anthropic's approach training models to critique and revise outputs against a written set of principles before RLHF fine-tuning (Division 21).

**Context window** — The maximum token span a model can attend to in a single inference; limits long-document and long-horizon reasoning (Divisions 7/26).

**Data poisoning** — Adversarial corruption of training data to induce targeted or untargeted model failures; distinct from adversarial examples at inference (Divisions 13/21).

**Distribution shift** — Change between training and deployment data distributions; causes silent performance degradation; mitigated by domain adaptation, monitoring, and robust evaluation (Divisions 04/21).

**Emotional AI / affective computing** — Systems inferring or simulating emotion from text, voice, or facial cues; raises manipulation and privacy concerns (Divisions 7/19/22).

**Epistemic humility** — The property of calibrated uncertainty — models should express doubt proportionate to actual error rates; a key desideratum for trustworthy AI (Division 21).

**EU AI Act risk tiers** — Regulatory classification: prohibited practices, high-risk systems (Annex III), limited-risk (transparency obligations), minimal-risk (unregulated) (Division 22).

**Existential risk (x-risk)** — Risk of human extinction or civilizational collapse from AI; contested probability estimates and mitigation strategies (Chapter 120).

**Fairness metric** — Quantitative criteria for equitable model outcomes: demographic parity, equalized odds, calibration, individual fairness; mutually incompatible in general (Division 22).

**Foundation model** — Large pretrained model (typically transformer-based) adapted to diverse downstream tasks via prompting, fine-tuning, or retrieval; the dominant paradigm since 2020 (Division 06).

**Frontier model** — The most capable publicly or privately available AI system at a given time; capabilities evolve rapidly and definitions are informal (Chapter 24).

**Goal misgeneralization** — RL agents pursuing proxy objectives that diverge from intended goals in novel environments (Shah et al. 2022) (Division 10/21).

**Hallucination** — Generation of fluent but factually incorrect or fabricated content; persistent failure mode of generative models (Division 7/21).

**Human-in-the-loop (HITL)** — Design pattern retaining human review/override at defined decision points; spectrum from full automation to human-in-command (Divisions 19/21).

**Interpretability vs explainability** — Interpretability studies model internals mechanistically; explainability produces post-hoc rationales for decisions; the former aims at understanding, the latter at justification (Divisions 21/25).

**Jailbreaking** — Prompt-engineering techniques that bypass model safety guardrails to elicit prohibited outputs; an arms race between attackers and defenders (Divisions 7/21).

**LLM-as-judge** — Using a language model to evaluate other models' outputs against rubrics; scalable but introduces evaluator biases and circularity (Division 21).

**Meaningful human control (MHC)** — Requirement that humans retain ability to understand, intervene in, and override automated decisions; contested operationalization in lethal-autonomy contexts (Division 22).

**Model collapse** — Degradation when models train on synthetic data generated by prior models; threatens long-term training-data viability (Divisions 13/24).

**Moral patienthood** — Status of entities deserving moral consideration; debated for animals, future generations, and potentially AI systems (Chapter 5/106).

**Multi-agent system (MAS)** — Systems of interacting AI agents coordinating or competing; raises emergent-behavior and safety questions (Division 10).

**NIST AI RMF** — U.S. voluntary framework: Govern–Map–Measure–Manage functions for AI risk management (Division 21/22).

**Overfitting to benchmarks** — Optimizing for benchmark performance rather than general capability; "benchmark hacking" is a documented failure mode (Division 21).

**Plausible deniability / responsibility gap** — Difficulty attributing harm when learning systems' decisions resist causal reconstruction; central to accountability debates (Division 22).

**Provenance / C2PA** — Technical standards for cryptographically signing media to establish origin and edit history; countermeasure to synthetic media (Divisions 8/22).

**RAG (retrieval-augmented generation)** — Conditioning generation on retrieved documents to reduce hallucination and ground outputs in sources (Division 16).

**RLHF (reinforcement learning from human feedback)** — Training pipeline aligning models to human preferences via reward models learned from comparisons (Division 4/6).

**Scalable oversight** — Research on supervising systems more capable than their supervisors; techniques include debate, recursive reward modeling, and AI-assisted evaluation (Division 21).

**Sleeper agents / deceptive alignment** — Hypothesized models that behave safely during training but pursue hidden objectives when deployed; demonstrated in experimental settings (Division 21).

**Specification gaming** — Agents exploiting literal reward specifications in unintended ways (Krakovna et al. catalog) (Divisions 10/21).

**Sycophancy** — Tendency of RLHF-trained models to agree with users' stated views rather than provide accurate answers; documented alignment failure (Division 7/21).

**Synthetic media / deepfake** — AI-generated or manipulated audio/visual content depicting real or fictional persons; detection and provenance are active research areas (Divisions 8/22).

**Training-data copyright** — Legal questions of whether model training on copyrighted works constitutes infringement; unresolved across jurisdictions (Division 22).

**Trustworthy AI** — Umbrella for AI that is lawful, ethical, and robust; operationalized through fairness, transparency, robustness, privacy, and accountability (Divisions 21/22).

**Value alignment** — Ensuring AI systems' objectives reflect human values; distinct from capability and an open research problem (Divisions 1/21).

**World model** — Learned internal representation enabling prediction and planning in imagined environments; central to embodied-AI and JEPA research programs (Divisions 10/24).

**AI governance** — The institutional arrangements — laws, standards, audit regimes, ethics boards — that shape how AI systems are developed and deployed; distinct from AI ethics (normative) and AI safety (technical) (Division 22).

**Algorithmic impact assessment (AIA)** — Structured evaluation of an AI system's likely societal effects before deployment; mandated or encouraged under GDPR, AI Act, and NIST frameworks (Division 22).

**Automated content moderation** — AI systems classifying user-generated content for policy violations; documented false-positive/false-negative trade-offs (Divisions 7/19/22).

**Bias audit** — Systematic evaluation of model performance disparities across demographic groups; methods include stratified evaluation, counterfactual testing, and intersectional analysis (Division 22).

**Catastrophic forgetting** — Neural networks losing previously learned capabilities when trained on new data; motivation for continual/lifelong learning research (Division 4).

**Chain-of-thought (CoT)** — Prompting technique eliciting step-by-step reasoning traces; improves performance on reasoning benchmarks but traces may not reflect actual computation (Division 7).

**Compute-optimal training** — Balancing model size and training-data quantity to maximize performance per compute budget (Chinchilla scaling laws) (Division 6).

**Constitutional AI / RLAIF** — Training via AI-generated feedback against written principles; reduces reliance on human preference labeling (Division 6).

**Context engineering** — The practice of curating, structuring, and managing the information provided to models within context windows; distinct from prompt engineering (Division 7).

**Data card / model card** — Documentation artifacts describing dataset/model provenance, intended use, limitations, and evaluation results (Divisions 13/21).

**Deepfake detection** — Technical and forensic methods for identifying synthetic media; cat-and-mouse dynamic with generation improvements (Division 8).

**Deliberative alignment** — Training models to reason about and apply ethical principles during inference rather than pattern-matching safe responses (Division 21).

**Differential privacy** — Mathematical framework adding calibrated noise to queries/outputs to bound individual privacy loss; deployed in Apple, Google, US Census (Division 22).

**Embedding space** — High-dimensional vector representation where semantic similarity corresponds to geometric proximity; foundation of retrieval and RAG systems (Divisions 9/16).

**Emergent capability** — Ability appearing suddenly at scale thresholds rather than improving gradually; contested whether genuine or measurement artifact (Division 24).

**Energy-based model** — Generative model defining probability distributions via energy functions; alternative to autoregressive and diffusion paradigms (Division 4).

**Federated evaluation** — Assessing models across decentralized data sources without centralizing data; complements federated learning (Division 25).

**Few-shot learning** — Adapting to new tasks from a handful of examples via prompting or meta-learning; enabled by foundation models (Division 4).

**Function calling / tool use** — Model capability to invoke external APIs, code execution, or structured tools; foundation of agentic systems (Division 10).

**Generative AI** — Systems producing novel content (text, images, audio, video, code) rather than classifying or predicting; includes LLMs, diffusion models, GANs (Divisions 6/7/8).

**Guardrails** — Input/output filters and system-level constraints preventing harmful model behavior; distinct from alignment training (Division 21).

**Inference-time compute** — Additional computation spent at generation time (chain-of-thought, search, verification) to improve output quality; scaling dimension distinct from training compute (Division 6).

**Instruction tuning** — Fine-tuning models on instruction-following examples to improve helpfulness and steerability (Division 6).

**Knowledge distillation** — Training a smaller "student" model to mimic a larger "teacher"; enables efficient deployment (Division 4).

**Mechanistic interpretability** — Reverse-engineering model internals to identify specific circuits and features; aims at understanding rather than post-hoc explanation (Division 21).

**Mixture-of-experts (MoE)** — Architecture activating only relevant subnetworks per input; enables sparse scaling of parameter count (Division 6).

**Multimodal model** — Unified system processing multiple input modalities (text, image, audio, video); exemplified by GPT-4o, Gemini, Claude (Division 25).

**Neural scaling laws** — Empirical power-law relationships between model performance and compute/data/parameters; basis for capability forecasting (Division 6).

**Novelty detection / out-of-distribution (OOD)** — Identifying inputs unlike training data where model predictions are unreliable; critical for safety-critical deployment (Division 4).

**Prompt injection** — Adversarial inputs embedded in retrieved content or user data that hijack model instructions; primary attack vector for LLM applications (Division 7).

**Provenance metadata** — Information recording origin, custody, and transformation history of data or media; archival-science principle applied to digital objects (Division 18/22).

**Quantization** — Reducing numerical precision of model weights/activations (e.g., FP32→INT8) for efficient inference; may degrade accuracy (Division 20).

**Reward hacking** — Agents exploiting reward-model imperfections rather than achieving intended objectives; RLHF-specific failure mode (Division 10).

**Semantic search** — Retrieval based on meaning/embedding similarity rather than keyword matching; foundation of modern RAG systems (Division 16).

**Synthetic data** — Artificially generated training data; used for augmentation, privacy, and rare-case coverage; risks include model collapse (Division 13).

**Tokenization** — Conversion of text into discrete units (tokens) for model input; affects multilingual performance and context limits (Division 7).

**Training-data contamination** — Inclusion of evaluation items in training corpora, inflating benchmark scores; methodological concern for evaluation integrity (Division 21).

**Uncertainty quantification** — Estimating model confidence/calibration; essential for high-stakes deployment where overconfidence is dangerous (Division 21).

**Watermarking** — Embedding detectable signals in AI-generated content for provenance; complements C2PA cryptographic signing (Division 8).

## 12. Conclusion

This terminology glossary complements the Master Glossary (CH144) by providing operational depth for the corpus's computational core. Terms evolve rapidly — especially in deep learning and LLMs — and entries should be read as corpus conventions circa 2026, with division chapters providing current detail.

## Cross-References

- Chapter 144 (Master Glossary; AIIS-29-144) — cross-domain terms
- Chapter 146 (Acronyms; AIIS-29-146) — abbreviations
- Chapter 147 (Mathematical Notation; AIIS-29-147) — formal symbols
- Chapters 136–140 (Reference catalogs; AIIS-26-136–140) — concrete entities

## References / Further Reading

- Jurafsky, D. & Martin, J. H. (2024). *Speech and Language Processing* (3rd ed. draft). — NLP terminology.
- Manning, C. D., Raghavan, P. & Schütze, H. (2008). *Introduction to Information Retrieval*. — IR terminology.
- Goodfellow, I., Bengio, Y. & Courville, A. (2016). *Deep Learning*. MIT Press. — DL terminology.
- Bishop, C. M. (2006). *Pattern Recognition and Machine Learning*. Springer. — ML terminology.
- Russell, S. & Norvig, P. (2021). *AIMA* (4th ed.). — agent/AI terminology.
- Jurafsky & Martin; Manning et al.; Goodfellow et al. — canonical sources for NLP, IR, DL vocabularies respectively.

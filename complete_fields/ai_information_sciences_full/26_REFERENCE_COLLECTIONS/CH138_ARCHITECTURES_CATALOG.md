---
domain_id: AIIS-26-138
title: Architectures Catalog — Neural, Symbolic, Agentic and Hybrid System Architectures
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-refcollections
keywords: [architectures catalog, neural architectures, transformer, CNN, RNN, diffusion, GNN, agent architectures, hybrid architectures, system architectures]
evidence_labels: [ESTABLISHED, EMERGING, HISTORICAL, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/26_REFERENCE_COLLECTIONS/CH138_ARCHITECTURES_CATALOG.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Architectures Catalog — Neural, Symbolic, Agentic and Hybrid System Architectures

## Abstract

This chapter catalogs canonical architectures across the AIIS corpus — the structural templates that organize computation, from feedforward neural networks and transformers to symbolic reasoning systems, agent architectures and information-system architectures. Each entry records the architecture's name, type, primary division, defining structural features, computational characteristics (parameter scaling, memory, complexity where established) and status. The catalog covers five strata: (1) neural architectures for perception and sequences, (2) generative and multimodal architectures, (3) alternative paradigms (graph, state-space, mixture-of-experts, energy-based, neuromorphic), (4) classical AI architectures (expert systems, logic engines, planners, semantic networks), and (5) agentic and system-level architectures (reactive/deliberative agents, RAG pipelines, multi-agent orchestration, MLOps serving stacks). Where architectures have become synonymous with model families (e.g., the transformer), the entry notes the overlap with Chapter 137. Only real, documented architectures are included; emerging designs are labeled [EMERGING] and disputed characterizations [CONTESTED].

## Keywords

architectures, transformer, convolutional neural network, recurrent network, diffusion architecture, graph neural network, agent architecture, RAG, serving architecture, hybrid neuro-symbolic

## 1. Purpose and Schema

The corpus distinguishes `Architecture` (a structural template or system organization) from `Model` (a trained instance) and `Algorithm` (a procedure). This catalog records architectures at both the layer level (an MLP block, an attention module) and the system level (a RAG pipeline, an agent loop). Entries follow: **Name**, **Type**, **Division(s)**, **Defining features**, **Complexity/scale notes**, **Status**. Complexity statements refer to standard analyses; where only empirical scaling is known, entries say so [ESTABLISHED].

## 2. Neural Network Architectures

**Multilayer Perceptron (MLP)** — Architecture; Division 05. Stacked fully connected layers with nonlinear activations; O(L·d²) parameters for L layers of width d; the universal-approximation baseline [ESTABLISHED] (Cybenko, 1989). Status: [ESTABLISHED].

**Convolutional Neural Networks (CNN)** — Architecture; Division 08. Convolution/pooling hierarchies exploiting translation equivariance; parameter count independent of input resolution; lineage LeNet→AlexNet→ResNet→EfficientNet [ESTABLISHED]. Status: [ESTABLISHED].

**Residual Networks (ResNet)** — Architecture; Division 08/05. Skip connections enabling gradient flow in very deep networks (He et al., 2016); the enabling architecture for >100-layer vision models [ESTABLISHED]. Status: [ESTABLISHED].

**DenseNet / WideResNet** — Architecture family; Division 08. Dense connectivity (Huang et al., 2017) and widened residual blocks (Zagoruyko & Komodakis, 2016) improving parameter efficiency [ESTABLISHED]. Status: [ESTABLISHED].

**Recurrent Neural Networks (RNN / LSTM / GRU)** — Architecture family; Division 07/05. Cyclic computation over sequences with gated memory (LSTM: Hochreiter & Schmidhuber, 1997); O(T) sequential compute, hard to parallelize [ESTABLISHED]. Status: [HISTORICAL] for mainstream sequence modeling, [ESTABLISHED] for structured tasks.

**Encoder–Decoder / Seq2Seq** — Architecture; Division 07. Encoder compresses input, decoder generates output autoregressively; basis of early NMT (Sutskever et al., 2014) [ESTABLISHED]. Status: [ESTABLISHED].

**Autoencoder / Variational Autoencoder** — Architecture; Division 05/06. Bottleneck reconstruction with optional probabilistic latent space (Kingma & Welling, 2014) [ESTABLISHED]. Status: [ESTABLISHED].

**Capsule Networks** — Architecture; Division 08. Grouped neurons with dynamic routing replacing max-pooling (Sabour, Frosst & Hinton, 2017); limited adoption relative to CNNs [EMERGING/HISTORICAL]. Status: [HISTORICAL] in mainstream adoption.

## 3. Transformer and Attention Architectures

**Transformer Encoder** — Architecture; Division 07. Self-attention + feedforward blocks producing contextual representations; basis of BERT-class encoders; O(n²d) self-attention cost [ESTABLISHED] (Vaswani et al., 2017). Status: [ESTABLISHED].

**Transformer Decoder (autoregressive)** — Architecture; Division 06/07. Causal (masked) self-attention enabling left-to-right generation; basis of GPT/LLaMA-class LMs; KV-cache makes inference O(n) per token amortized [ESTABLISHED]. Status: [ESTABLISHED].

**Encoder–Decoder Transformer** — Architecture; Division 07. Full attention between encoder outputs and decoder states; basis of T5 and translation models [ESTABLISHED]. Status: [ESTABLISHED].

**Vision Transformer (ViT) / Swin / ConvNeXt** — Architecture family; Division 08. Image patches treated as tokens (Dosovitskiy et al., 2021); hierarchical (Swin, Liu et al., 2021) and convolutional-MLP hybrids (ConvNeXt, Liu et al., 2022) adapt transformers to vision [ESTABLISHED]. Status: [ESTABLISHED].

**Multimodal Transformer (early-fusion / late-fusion)** — Architecture family; Division 06/08. Text+image+audio tokens processed in a shared transformer (e.g., Chameleon, GPT-4V-class systems); fusion strategy (early vs late) is an open design axis [EMERGING]. Status: [EMERGING].

**Efficient/Long-Context Variants (Longformer, BigBird, FlashAttention, linear attention)** — Architecture family; Division 05/07. Sparse, low-rank or IO-aware attention reducing O(n²) cost; FlashAttention (Dao et al., 2022) is a kernel optimization preserving exact attention [ESTABLISHED for FlashAttention]; linear/sparse variants trade exactness for length [EMERGING]. Status: mixed.

## 4. Generative Architectures

**GAN (Generator–Discriminator)** — Architecture; Division 06. Adversarial training of generator vs discriminator (Goodfellow et al., 2014); variants DCGAN, StyleGAN (Karras et al., 2019), CycleGAN, BigGAN [ESTABLISHED]. Status: [ESTABLISHED] historically, [EMERGING] niche vs diffusion.

**VAE** — Architecture; Division 06. Probabilistic encoder–decoder with reparameterization trick [ESTABLISHED]. Status: [ESTABLISHED].

**Diffusion Model (DDPM)** — Architecture; Division 06. Iterative denoising of Gaussian noise via learned score/epsilon prediction (Ho, Jain & Abbeel, 2020); DDIM (Song, Meng & Ermon, 2021) enables fewer-step sampling [ESTABLISHED]. Status: [ESTABLISHED].

**Latent Diffusion Model (LDM)** — Architecture; Division 06/08. Diffusion in a compressed latent space (Rombach et al., 2022); enables high-resolution text-to-image at tractable cost [ESTABLISHED]. Status: [ESTABLISHED].

**Rectified Flow / Flow Matching** — Architecture; Division 06. Continuous normalizing flows trained by regressing vector fields between distributions (Lipman et al., 2023); used by SD3/FLUX [EMERGING→ESTABLISHED]. Status: [EMERGING].

**Autoregressive Transformer (LM head)** — Architecture; Division 06. Decoder-only transformer with next-token prediction; the dominant text-generation architecture [ESTABLISHED]. Status: [ESTABLISHED].

**Retrieval-Augmented Generation (RAG) Architecture** — Architecture; Division 06/16. Retriever + generator pipeline grounding outputs in external corpora; variants include graph RAG, agentic retrieval and HyDE query transformation [EMERGING as named pattern]. Status: [EMERGING].

**Neural Radiance Fields / Gaussian Splatting** — Architecture family; Division 08. Scene representations enabling novel-view synthesis: NeRF (Mildenhall et al., 2020) implicit volumetric fields; 3D Gaussian Splatting (Kerbl et al., 2023) explicit anisotropic primitives [ESTABLISHED]. Status: [ESTABLISHED].

## 5. Alternative and Emerging Neural Paradigms

**Graph Neural Network (message passing)** — Architecture; Division 09/13. Node/edge updates by aggregating neighbor messages (GCN, GAT, GraphSAGE); O(E) per layer for E edges [ESTABLISHED]. Status: [ESTABLISHED].

**Mixture-of-Experts (MoE)** — Architecture; Division 05/06. Router activates k of N experts per token; reduces compute per token while scaling total parameters (Shazeer et al., 2017; Switch Transformer, Fedus et al., 2021) [ESTABLISHED/EMERGING]. Status: [EMERGING] at frontier scale.

**State-Space Model (S4 / Mamba)** — Architecture; Division 05. Structured state-space sequence model with linear-time recurrence and selective scanning (Gu et al., 2022; Gu & Dao, 2023) [EMERGING]. Status: [EMERGING].

**Energy-Based Model / Hopfield Networks** — Architecture; Division 05. Associative memory via energy minimization; modern Hopfield networks (Ramsauer et al., 2020) connect to attention as energy descent [ESTABLISHED/HISTORICAL]. Status: [HISTORICAL]/[EMERGING revival].

**Spiking Neural Networks / Neuromorphic Architectures** — Architecture; Division 05/11. Event-driven neuron models on neuromorphic hardware (Loihi, TrueNorth lineage); energy-efficient but limited accuracy vs ANNs [EMERGING]. Status: [EMERGING].

**Neural ODE / Continuous-Depth Networks** — Architecture; Division 05. ODE-defined hidden-state dynamics enabling adaptive computation depth (Chen et al., 2018) [EMERGING]. Status: [EMERGING].

**Reservoir Computing / Echo State Networks** — Architecture; Division 05/12. Fixed random recurrent reservoir with trained readout; efficient for temporal tasks [ESTABLISHED]. Origin: Jaeger (2001). Status: [ESTABLISHED] niche.

**PointNet / Point Transformer / 3D CNNs** — Architecture family; Division 08/11. Permutation-invariant architectures for point clouds (PointNet, Qi et al., 2017) and voxel/mesh convolutions for 3D understanding [ESTABLISHED]. Status: [ESTABLISHED].

**Siamese / Triplet / Contrastive Architectures** — Architecture family; Division 08/07/16. Twin-network designs learning similarity metrics via contrastive or triplet losses; basis of face verification, retrieval and self-supervised learning (SimCLR, MoCo) [ESTABLISHED]. Status: [ESTABLISHED].

**Mixture Density Networks / Normalizing Flows** — Architecture family; Division 05/06. Output-layer distributions beyond Gaussians: MDNs predict mixture parameters; normalizing flows (RealNVP, Glow) learn invertible density transforms [ESTABLISHED]. Status: [ESTABLISHED].

**Hypernetworks / Weight-Generating Networks** — Architecture; Division 05. Networks generating the weights of other networks, enabling dynamic architectures and continual learning [EMERGING]. Status: [EMERGING].

**Memory-Augmented Networks (NTM, DNC, kNN-LM)** — Architecture family; Division 05/09. Neural networks augmented with differentiable external memory (Graves et al., 2014; Santoro et al., 2016) or retrieval over stored contexts (kNN-LM, Khandelwal et al., 2020) [ESTABLISHED/EMERGING]. Status: mixed.

**Neural Algorithmic Reasoning** — Architecture; Division 05/03. Networks trained to execute classical algorithms (sorting, shortest path) on graph inputs, probing whether NNs learn algorithmic procedures (DeepMind CLRS benchmark, Velickovic & Blundell, 2021) [EMERGING]. Status: [EMERGING].

**Deep Equilibrium Models** — Architecture; Division 05. Implicit-depth networks solving fixed-point equations instead of stacking finite layers (Bai, Kolter & Koltun, 2019) [EMERGING]. Status: [EMERGING].

**Kolmogorov–Arnold Networks (KAN)** — Architecture; Division 05. Networks with learnable univariate functions on edges rather than fixed activations on nodes (Liu et al., 2024); claims of interpretability and parameter efficiency remain under independent verification [CONTESTED]. Status: [CONTESTED]/[EMERGING].

## 6. Classical and Symbolic Architectures

**Expert System Architecture** — Architecture; Division 03. Knowledge base + inference engine (forward/backward chaining) + explanation facility; MYCIN/DENDRAL lineage [HISTORICAL]. Status: [HISTORICAL].

**Production System / Blackboard Architecture** — Architecture; Division 03/10. Global working memory (blackboard) with independent knowledge sources posting hypotheses; HEARSAY-II lineage (Erman et al., 1980) [HISTORICAL]. Status: [HISTORICAL].

**Semantic Network / Frame / Script Architectures** — Architecture; Division 09. Structured knowledge representations: Quillian semantic nets (1966), Minsky frames (1974), Schank scripts [HISTORICAL]. Status: [HISTORICAL].

**Logic Programming Architecture** — Architecture; Division 03. Facts + rules + resolution engine (Prolog lineage) unifying representation and inference [ESTABLISHED in logic programming]. Status: [ESTABLISHED] niche.

**SOAR / ACT-R Cognitive Architectures** — Architecture; Division 01/03. Integrated cognitive architectures unifying perception, memory, reasoning and learning for human-like cognition (Laird et al., 1987; Anderson) [ESTABLISHED in cog-sci]. Status: [ESTABLISHED].

**Neuro-Symbolic Architectures** — Architecture family; Division 03/09/25. Systems combining neural perception with symbolic reasoning: Logic Tensor Networks, Neural Theorem Provers, differentiable theorem provers, LLM+symbolic tool use [EMERGING]. Status: [EMERGING].

## 7. Agent and System-Level Architectures

**Reactive Agent** — Architecture; Division 10. Condition→action mapping without internal world model; subsumption architectures (Brooks, 1986) organize layered behaviors [ESTABLISHED]. Status: [ESTABLISHED].

**Deliberative (BDI) Agent** — Architecture; Division 10. Belief–Desire–Intention practical reasoning (Rao & Georgeff, 1995); plans before acting [ESTABLISHED]. Status: [ESTABLISHED].

**Belief–Desire–Intention / Joint Intentions** — Architecture; Division 10. Formal agent theory for intention, commitment and teamwork (Cohen & Levesque, 1990) [ESTABLISHED]. Status: [ESTABLISHED].

**Cognitive / Hybrid Agent** — Architecture; Division 10. Deliberative planning + reactive execution layers; three-layer (perception–cognition–action) architectures [ESTABLISHED]. Status: [ESTABLISHED].

**LLM Agent Loop (ReAct, Toolformer-class)** — Architecture; Division 06/10. Reason–act loops interleaving language-model reasoning with tool calls and environment observation (Yao et al., 2023 ReAct; Schick et al., 2023 Toolformer) [EMERGING]. Status: [EMERGING].

**Multi-Agent Orchestration (hierarchical, market, swarm)** — Architecture family; Division 10. Coordinator–worker hierarchies, auction/market mechanisms, and emergent coordination protocols; frameworks LangGraph, AutoGen, CrewAI instantiate patterns [EMERGING]. Status: [EMERGING].

**RAG Serving Architecture** — Architecture; Division 06/16/20. Ingestion pipeline (extract→chunk→embed→index) + query pipeline (retrieve→rerank→augment→generate) + evaluation loop; the dominant grounded-generation pattern [EMERGING as named pattern]. Status: [EMERGING].

**Model Serving / Inference Stack** — Architecture; Division 20. Gateway + router + model server + KV-cache manager + batching scheduler; systems vLLM, TensorRT-LLM, Triton implement continuous batching and paged attention [ESTABLISHED]. Status: [ESTABLISHED].

**Training Infrastructure Architecture** — Architecture; Division 20. Distributed data/model/pipeline parallelism with checkpointing, mixed precision and fault tolerance (Megatron-LM, DeepSpeed, FSDP) [ESTABLISHED]. Status: [ESTABLISHED].

**Information System Architectures (data lake, lakehouse, medallion)** — Architecture family; Division 17. Storage/compute separation, bronze–silver–gold layering, ACID table formats (Delta, Iceberg, Hudi) [ESTABLISHED]. Status: [ESTABLISHED].

**Actor–Critic / Option-Critic Agent** — Architecture; Division 04/10. Reinforcement-learning agent architectures separating policy (actor) from value estimation (critic); standard in continuous control and robotics [ESTABLISHED]. Status: [ESTABLISHED].

**Hierarchical / Options-Framework Agent** — Architecture; Division 10. Temporal abstraction via options (Sutton, Precup & Singh, 1999) enabling long-horizon planning [ESTABLISHED]. Status: [ESTABLISHED].

**Generative-Agents / Memory-Reflection Architectures** — Architecture; Division 10. LLM-agent designs with episodic memory stores, reflection/summarization and planning loops (Park et al., 2023) [EMERGING]. Status: [EMERGING].

**Guardrailed / Constitutional Agent Architecture** — Architecture; Division 10/22. Agents with explicit constraint layers — input/output filters, permission systems, audit logs — implementing governance at the architecture level rather than the model level [EMERGING]. Status: [EMERGING].

**Digital Library / Repository Architecture (OAIS)** — Architecture; Division 18. Open Archival Information System reference model: ingest→archival storage→dissemination with preservation metadata (ISO 14721) [ESTABLISHED]. Status: [ESTABLISHED].

**Information Retrieval System Architecture** — Architecture; Division 16/17. Crawler → parser/normalizer → indexer (inverted index) → ranker → presentation; the canonical search-engine pipeline; hybrid lexical+dense variants add embedding indexes and rerankers [ESTABLISHED]. Status: [ESTABLISHED].

**Data Warehouse / Lakehouse Architecture** — Architecture; Division 17. Medallion (bronze–silver–gold) layers over open table formats (Delta Lake, Apache Iceberg, Hudi) separating storage from compute [ESTABLISHED]. Status: [ESTABLISHED].

**Microservices / Event-Driven AI Architecture** — Architecture; Division 17/20. Decomposition of AI pipelines into independently deployable services communicating via events (Kafka, NATS) and APIs; trade-offs among latency, consistency and operability [ESTABLISHED]. Status: [ESTABLISHED].

## 8. Comparison and Selection Notes

Neural architectures dominate perception and language but differ in inductive bias: CNNs encode translation equivariance, transformers encode permutation-equivariant attention with positional encodings, RNNs encode sequential recurrence, SSMs encode linear recurrence, and GNNs encode relational structure [ESTABLISHED]. Generative architectures trade sample quality against sampling cost and mode coverage: GANs are fast but unstable, VAEs tractable but blurry, diffusion high-quality but iterative, flows exact but restrictive [ESTABLISHED]. Agent architectures trade deliberation against reactivity: pure reactive systems are fast but brittle; BDI agents are principled but computationally heavy; LLM agent loops are flexible but unreliable without verification [ESTABLISHED]. System architectures (serving, RAG, MLOps) determine whether model capabilities translate into dependable products — a point developed in Chapter 100 (AIIS-20-100) and Chapter 103 (AIIS-21-103).

## 8a. Cross-Architecture Comparison Matrix

A compact comparison of the major neural architecture families clarifies trade-offs. **CNNs** offer translation equivariance, parameter efficiency on images and mature hardware support, but lack native sequence modeling and struggle with global context. **Transformers** offer content-based global attention, easy parallelism during training and a unified token interface across modalities, but pay O(n²) attention cost and require positional encoding hacks. **RNNs/LSTMs** offer natural sequential inductive bias and O(1) memory per step, but suffer vanishing gradients at long range and resist parallelization. **SSMs (Mamba)** offer linear-time sequence modeling with content-selective state, but have shorter track records and some evidence of weaker in-context retrieval than transformers [EMERGING]. **GNNs** offer relational inductive bias for graph data but scale poorly on dense graphs and lack the pretraining infrastructure of language models. **MoE** offers parameter-efficient scaling at inference cost via routing overhead and load-balancing challenges [ESTABLISHED]. **Diffusion** offers stable, high-quality generation with iterative sampling cost; **GANs** offer fast single-pass sampling with training instability; **VAEs/flows** offer tractable likelihoods with expressiveness limits [ESTABLISHED].

## 8b. Catalog Maintenance and Design-Tradition Notes

Architecture catalogs face two documentation hazards. First, *naming drift*: the same structural idea appears under different names across communities — self-attention is "transformer" in NLP, "perceiver" in multimodal contexts, "non-local blocks" in vision; mixture-of-experts appears as MoE, sparse expert models and conditional computation; the catalog groups by mechanism rather than community label. Second, *modularity ambiguity*: architectures compose — a "RAG architecture" contains a transformer encoder, a vector index and a generator; a "diffusion LLM" contains a transformer denoiser. The catalog therefore treats architectures as composable templates whose boundaries are conventions, not physical separations [ESTABLISHED]. A useful design-tradition distinction runs through the catalog: *engineering-driven* architectures (ResNet, EfficientNet, FlashAttention) optimize known constraints with measurable gains, while *science-driven* architectures (capsule networks, neural ODEs, active inference) test hypotheses about intelligence itself — the former dominate deployment, the latter dominate research agendas [ESTABLISHED as characterization].

## 9. Limitations and Open Problems

Architecture claims are frequently conflated with model performance — a ViT's architecture does not determine its accuracy without pretraining scale and data [ESTABLISHED as methodological caution]. Novel architectures (Mamba variants, deep equilibrium models, hypernetworks) face an adoption barrier: the compute and data required to demonstrate advantage at scale are prohibitive [CONTESTED]. The neuro-symbolic architecture space lacks a dominant design; integration points (where neural outputs feed symbolic reasoners) remain ad hoc [EMERGING]. At the system level, architectures for agent reliability, evaluation and governance are immature relative to model architectures [EMERGING].

## Conclusion / Synthesis

The architecture catalog reveals AIIS as a stack of nested structures: tensor-level operations inside neural architectures, model architectures inside systems, and agent architectures inside information infrastructures. Understanding which level a given architecture operates at — and its associated complexity, guarantees and failure modes — is essential for both research and engineering.

## Cross-References

- Chapter 136 (Algorithms Catalog; AIIS-26-136) — procedures implemented by these architectures
- Chapter 137 (Models Catalog; AIIS-26-137) — trained instances of these architectures
- Chapter 100 (MLOps/LLMOps and AI Economics; AIIS-20-100) — serving and training infrastructure
- Chapter 101 (AI Evaluation Foundations; AIIS-21-101) — evaluating architectural claims
- Chapter 121 (Explainable AI; AIIS-25-121) — interpretability of neural architectures

## References / Further Reading

- Vaswani, A. et al. (2017). "Attention Is All You Need." NeurIPS 2017.
- He, K. et al. (2016). "Deep Residual Learning for Image Recognition." CVPR 2016.
- Hochreiter, S. & Schmidhuber, J. (1997). "Long Short-Term Memory." Neural Computation 9(8).
- Dosovitskiy, A. et al. (2021). "An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale." ICLR 2021.
- Ho, J., Jain, A. & Abbeel, P. (2020). "Denoising Diffusion Probabilistic Models." NeurIPS 2020.
- Rombach, R. et al. (2022). "High-Resolution Image Synthesis with Latent Diffusion Models." CVPR 2022.
- Kipf, T. N. & Welling, M. (2017). "Semi-Supervised Classification with Graph Convolutional Networks." ICLR 2017.
- Gu, A. & Dao, T. (2023). "Mamba: Linear-Time Sequence Modeling with Selective State Spaces." arXiv:2312.00752.
- Rao, A. S. & Georgeff, M. P. (1995). "BDI Agents: From Theory to Practice." ICMAAMAS.
- Brooks, R. A. (1986). "A Robust Layered Control System for a Mobile Robot." IEEE JRA 2(1).
- ISO 14721:2012. *Space data and information transfer systems — Open archival information system (OAIS) reference model.*

---
domain_id: AIIS-20-097
title: Model Infrastructure — Accelerators, Distributed Training, and Parallelism
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div19-21
keywords: [GPU, TPU, accelerator, distributed training, data parallelism, tensor parallelism, pipeline parallelism, ZeRO, FSDP, mixed precision, interconnect, HBM]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/20_AI_INFRASTRUCTURE_SYSTEMS_ENGINEERING/CH097_MODEL_INFRASTRUCTURE_ACCELERATORS_DISTRIBUTED_TRAINING.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Model Infrastructure — Accelerators, Distributed Training, and Parallelism

## Abstract

Training modern AI models requires specialized hardware and sophisticated distributed systems. A single training run for a frontier model consumes tens of thousands of accelerator-hours across hundreds or thousands of chips, making infrastructure efficiency a first-order determinant of what models can be trained and at what cost. This chapter surveys the hardware and systems foundations of AI training: accelerator architectures (NVIDIA GPUs, Google TPUs, AMD Instinct, and emerging alternatives), their memory hierarchies and interconnects, and the parallelism strategies that scale training across them — data parallelism, tensor (intra-layer) parallelism, pipeline (inter-layer) parallelism, expert parallelism for MoE models, and sequence/context parallelism. We analyze memory optimization techniques (ZeRO, FSDP, gradient checkpointing, activation recomputation), communication-computation overlap, and the frameworks that orchestrate distributed training (PyTorch Distributed, DeepSpeed, Megatron-LM, JAX, Ray). We examine the economics of training infrastructure — cost per FLOP, utilization, and the trade-offs between scale and efficiency — and discuss emerging directions: disaggregated training, heterogeneous clusters, and specialized architectures. The chapter establishes that model infrastructure is not merely a support layer but a co-evolving discipline that shapes which models are feasible and how they are designed.

## Keywords

GPU, TPU, accelerator, distributed training, data parallelism, tensor parallelism, pipeline parallelism, ZeRO, FSDP, mixed precision, NVLink, InfiniBand, Megatron, DeepSpeed

## 1. Introduction

The compute requirements of modern AI training have grown exponentially: GPT-3 used ~3.6×10²³ FLOPs; GPT-4-class models are estimated at 10²⁵+ FLOPs; frontier training runs in 2024-2025 consume millions of GPU-hours [ESTABLISHED]. This scale makes infrastructure a primary research constraint: models are designed not just for capability but for trainability within available compute, memory, and time budgets [ESTABLISHED].

Training infrastructure has two components: **hardware** (accelerators and interconnects) and **software** (parallelism strategies, memory optimization, orchestration frameworks) [ESTABLISHED]. Both must be co-designed: the optimal parallelism strategy depends on model architecture, hardware topology, and network bandwidth; hardware choices depend on the workloads they must support [ESTABLISHED].

This chapter covers: accelerator architectures (§2); memory hierarchies and the memory wall (§3); parallelism strategies (§4); memory optimization (§5); communication and scaling (§6); training frameworks (§7); economics (§8); and open problems (§9).

## 2. Accelerator Architectures

### 2.1 The GPU as AI accelerator

NVIDIA GPUs dominate AI training, evolving from graphics processors to general-purpose accelerators through CUDA (Compute Unified Device Architecture) and specialized tensor cores [ESTABLISHED]. Modern datacenter GPUs (H100, H200, B200) feature: thousands of CUDA cores for general compute, dedicated tensor cores for matrix operations (the dominant operation in neural networks), high-bandwidth memory (HBM3/HBM3e, 3+ TB/s), and NVLink interconnects for multi-GPU communication [ESTABLISHED].

The key architectural insight is that neural network training is dominated by large matrix multiplications — operations that GPUs were already optimized for via graphics shading — and tensor cores provide orders-of-magnitude speedup for these operations in reduced precision (FP16, BF16, FP8, INT8) [ESTABLISHED]. This made GPUs the default AI accelerator despite being designed for graphics [ESTABLISHED].

### 2.2 TPUs and domain-specific accelerators

Google's TPUs (Tensor Processing Units) are domain-specific accelerators designed specifically for neural network training and inference [ESTABLISHED]. TPUs use systolic arrays — grids of processing elements that pass data through in a pipelined fashion — optimized for the regular, predictable computation patterns of neural networks [ESTABLISHED]. Advantages over GPUs: higher power efficiency (performance per watt), simpler programming model (JAX/XLA), and tight integration with Google's infrastructure [ESTABLISHED]. Disadvantages: less flexibility for non-standard workloads, vendor lock-in to Google's ecosystem, and less availability for external researchers [ESTABLISHED].

AMD's Instinct accelerators (MI300X) compete with NVIDIA in datacenter AI, offering high memory capacity and competitive performance at lower cost [ESTABLISHED]. Emerging alternatives include Cerebras (wafer-scale engine), Groq (deterministic LPU), SambaNova, and numerous startups — each with different architectural trade-offs [EMERGING].

### 2.3 CPU-GPU heterogeneity

Modern training clusters are heterogeneous: CPUs handle data loading, orchestration, and host-side computation; GPUs/TPUs handle the training loop; and specialized components (storage, networking) support data movement [ESTABLISHED]. The CPU is often the bottleneck for data loading — if the CPU cannot feed the GPU fast enough, the GPU idles ("data starvation") [ESTABLISHED]. High-performance data loading (DALI, WebDataset, prefetching, caching) is critical for GPU utilization [ESTABLISHED].

## 3. Memory Hierarchies and the Memory Wall

### 3.1 GPU memory hierarchy

GPU memory is a hierarchy [ESTABLISHED]: registers (fastest, smallest), shared memory/L1 cache (per-SM, ~100KB-228KB), L2 cache (~50MB), and HBM (global memory, 80GB+ on H100, 3.35TB/s bandwidth) [ESTABLISHED]. Training is memory-bandwidth-bound: the time to load weights and activations from HBM often exceeds the time to compute on them [ESTABLISHED]. This is why reducing memory traffic — through batching, caching, and compression — is as important as reducing computation [ESTABLISHED].

### 3.2 The memory wall

The "memory wall" — the growing gap between compute speed and memory bandwidth — is the fundamental constraint on AI training [ESTABLISHED]. FLOPS have grown faster than memory bandwidth, meaning GPUs spend increasing fractions of time waiting for data [ESTABLISHED]. This drives several trends: larger batches (more compute per memory access), mixed precision (less data to move), model compression (fewer parameters), and architectural innovations that reduce memory traffic (e.g., FlashAttention's IO-aware attention) [ESTABLISHED].

### 3.3 Model memory requirements

Training memory requirements scale with model size and are typically 10-20x the model's parameter count [ESTABLISHED]. For a model with $P$ parameters stored in FP32: weights (4P bytes), gradients (4P), optimizer states (8P for Adam — two moments), and activations (variable, depends on batch size and sequence length) [ESTABLISHED]. A 70B model requires ~1.4TB just for weights+gradients+optimizer states — exceeding any single GPU, requiring distribution [ESTABLISHED]. This is why memory optimization (§5) is critical. CH025 covers the training algorithms; here we focus on the systems implications.

## 4. Parallelism Strategies

### 4.1 Data parallelism

Data parallelism replicates the model across $N$ devices, each processing a different batch of data [ESTABLISHED]. Gradients are synchronized across replicas after each step (all-reduce) [ESTABLISHED]. Data parallelism is simple and efficient for models that fit on a single device, but requires $N \times$ memory for $N$ replicas and communication overhead for gradient synchronization [ESTABLISHED]. It is the default for small-to-medium models [ESTABLISHED].

### 4.2 Tensor parallelism (intra-layer)

Tensor parallelism splits individual layers across devices: each device holds a shard of the weight matrices and computes partial results [ESTABLISHED]. For transformers, this typically means splitting attention heads (each GPU handles a subset of heads) and MLP intermediate dimensions [ESTABLISHED]. Tensor parallelism requires all-reduce communication after every layer — high bandwidth and low latency interconnects are essential [ESTABLISHED]. It enables models too large for single-GPU memory but is limited to within-node or high-bandwidth domains (NVLink, InfiniBand) [ESTABLISHED]. Megatron-LM pioneered tensor parallelism for transformer training [ESTABLISHED].

### 4.3 Pipeline parallelism (inter-layer)

Pipeline parallelism assigns different layers to different devices: GPU 0 runs layers 1-10, GPU 1 runs layers 11-20, etc. [ESTABLISHED]. Activations flow through the pipeline; gradients flow backward [ESTABLISHED]. Pipeline parallelism reduces communication frequency (only at stage boundaries) compared to tensor parallelism, enabling cross-node scaling over slower interconnects [ESTABLISHED]. The challenge is pipeline bubbles — idle time when some stages wait for others — addressed by micro-batching (splitting batches into smaller chunks that flow through the pipeline) [ESTABLISHED].

### 4.4 Expert parallelism (MoE)

Mixture-of-Experts models distribute expert networks across devices: each token is routed to a subset of experts, and those experts may reside on different GPUs [ESTABLISHED]. Expert parallelism enables very large models (hundreds of billions of parameters) to be trained efficiently because only a subset of parameters is active per token [ESTABLISHED]. Challenges include load balancing (popular experts become bottlenecks), communication overhead for token routing, and the complexity of combining expert parallelism with tensor and pipeline parallelism [EMERGING].

### 4.5 Context/sequence parallelism

For very long sequences (100K+ tokens), activations for a single sequence may exceed device memory [ESTABLISHED]. Sequence parallelism splits the sequence dimension across devices, with attention requiring cross-device communication to gather context [ESTABLISHED]. This is essential for long-context training and inference [EMERGING].

### 4.6 Hybrid parallelism

Real training uses hybrid parallelism combining multiple strategies: data parallelism across nodes, tensor parallelism within nodes, pipeline parallelism across pipeline stages, and expert parallelism for MoE [ESTABLISHED]. The optimal configuration depends on model size, cluster topology, and network bandwidth [ESTABLISHED]. Megatron-LM's 3D parallelism (data + tensor + pipeline) and DeepSpeed's ZeRO + pipeline are canonical examples [ESTABLISHED].

## 5. Memory Optimization

### 5.1 Mixed precision training

Mixed precision — using FP16 or BF16 for forward/backward computation while keeping master weights in FP32 — reduces memory usage by ~50% and increases throughput by enabling tensor core utilization [ESTABLISHED]. BF16 is preferred over FP16 for training because its wider exponent range avoids overflow/underflow issues [ESTABLISHED]. Mixed precision is now standard; FP8 is emerging for further gains [EMERGING].

### 5.2 Gradient checkpointing

Gradient checkpointing (activation recomputation) trades compute for memory: instead of storing all activations for backpropagation, store only a subset and recompute the rest during backward pass [ESTABLISHED]. This reduces activation memory by ~60-70% at the cost of ~30% more compute — a favorable trade when memory is the bottleneck [ESTABLISHED]. It is essential for training large models on limited memory [ESTABLISHED].

### 5.3 ZeRO (Zero Redundancy Optimizer)

ZeRO, from Microsoft DeepSpeed, partitions optimizer states, gradients, and eventually parameters across data-parallel replicas [ESTABLISHED]. ZeRO-1 partitions optimizer states (8P bytes → 8P/N); ZeRO-2 adds gradient partitioning; ZeRO-3 partitions parameters too, enabling training models that don't fit on single devices without tensor/pipeline parallelism [ESTABLISHED]. ZeRO-3 is effectively data parallelism with parameter sharding — simpler than tensor parallelism but with more communication [ESTABLISHED].

### 5.4 Fully Sharded Data Parallel (FSDP)

PyTorch's FSDP implements ZeRO-3-style sharding natively, automatically partitioning parameters, gradients, and optimizer states across data-parallel workers [ESTABLISHED]. FSDP is now the standard PyTorch approach for memory-efficient distributed training, supporting both data and tensor parallelism modes [ESTABLISHED].

### 5.5 Other techniques

Additional memory optimizations include: activation offloading (moving activations to CPU memory), CPU/NVMe optimizer state offloading, quantization-aware training (reducing precision of weights/activations), sparse training (only updating a subset of parameters), and low-rank adaptation (training only small adapter matrices while freezing base weights) [ESTABLISHED]. Each trades compute, memory, or quality for the others [ESTABLISHED].

## 6. Communication and Scaling

### 6.1 The communication bottleneck

Distributed training requires frequent communication: gradient all-reduce (data parallelism), activation exchange (tensor/pipeline parallelism), and expert routing (MoE) [ESTABLISHED]. Communication can consume 30-50% of training time if not overlapped with computation [ESTABLISHED]. The interconnect hierarchy — NVLink (intra-node, ~900GB/s), InfiniBand (inter-node, ~400Gb/s), Ethernet (slower) — determines which parallelism strategies are viable [ESTABLISHED].

### 6.2 Communication-computation overlap

Modern frameworks overlap communication with computation: while gradients are being reduced, the next forward/backward pass begins; while activations are being exchanged, computation continues on local shards [ESTABLISHED]. This can hide much of the communication latency, improving scaling efficiency from ~60% to ~90% [ESTABLISHED]. Techniques include gradient bucketing (grouping small tensors for efficient all-reduce), pipelined communication, and asynchronous gradient updates [ESTABLISHED].

### 6.3 Scaling laws and efficiency

Training scales with cluster size, but efficiency declines: adding more devices increases communication overhead and reduces per-device batch size, leading to diminishing returns [ESTABLISHED]. The Chinchilla scaling laws (Hoffmann et al., 2022) showed that optimal training balances model size and data — many large models were undertrained [ESTABLISHED]. This has implications for infrastructure: efficient training requires not just more hardware but better hardware utilization and optimal model/data ratios [ESTABLISHED].

## 7. Training Frameworks

### 7.1 PyTorch ecosystem

PyTorch dominates research and increasingly production training [ESTABLISHED]. Key distributed tools: `torch.distributed` (collective communication primitives), FSDP (sharded data parallel), DDP (distributed data parallel), and integrations with DeepSpeed and Megatron-LM [ESTABLISHED]. PyTorch's flexibility makes it the default for research; its performance requires careful tuning for production-scale training [ESTABLISHED].

### 7.2 DeepSpeed

Microsoft's DeepSpeed provides ZeRO optimization, pipeline parallelism, mixed precision, and offloading in a unified framework [ESTABLISHED]. DeepSpeed enabled training models like MT-NLG (530B parameters) and is widely used for memory-constrained training [ESTABLISHED]. Its ZeRO-Infinity extends offloading to NVMe storage, enabling training on clusters with limited GPU memory [ESTABLISHED].

### 7.3 Megatron-LM and Megatron-Core

NVIDIA's Megatron-LM pioneered tensor and pipeline parallelism for transformer training, enabling GPT-3-scale models [ESTABLISHED]. Megatron-Core is the modern framework supporting 3D/4D parallelism, MoE, and advanced features like sequence parallelism and context parallelism [ESTABLISHED]. It is the framework of choice for training frontier models on NVIDIA hardware [ESTABLISHED].

### 7.4 JAX and other frameworks

Google's JAX provides functional programming for ML with automatic differentiation and XLA compilation, excelling on TPUs [ESTABLISHED]. JAX/Flax is used for Gemini and other Google models [ESTABLISHED]. Other frameworks include TensorFlow (legacy but still used), PaddlePaddle, and various research frameworks [ESTABLISHED]. The trend is toward framework-agnostic approaches where models are defined in one framework and compiled for multiple backends [EMERGING].

### 7.5 Orchestration and cluster management

At scale, training is orchestrated across clusters: job schedulers (Kubernetes, Slurm, Ray) allocate GPU resources, checkpointing systems preserve progress against failures, and monitoring tracks utilization and health [ESTABLISHED]. Large training runs span thousands of GPUs and take weeks — during which hardware failures are inevitable, making fault tolerance (checkpointing, automatic restart, elastic training) essential rather than optional [ESTABLISHED]. Frameworks like Megatron-LM, DeepSpeed, and PyTorch Lightning integrate with cluster managers to handle these operational concerns [ESTABLISHED]. A key operational metric is *effective training time* — the fraction of wall-clock time GPUs spend computing vs. waiting, checkpointing, or failed — which separates well-run clusters (>90%) from poorly run ones (<50%) [ESTABLISHED].

### 7.6 Reproducibility and determinism

Distributed training introduces reproducibility challenges: floating-point non-associativity means different parallelism strategies produce slightly different results; hardware differences (GPU generations, driver versions) introduce further variance; and data ordering, initialization, and dropout all affect outcomes [ESTABLISHED]. Reproducible training requires: fixed random seeds, deterministic algorithms where available, pinned software/hardware versions, and documentation of all sources of variance [ESTABLISHED]. For research, this matters for comparing results across labs; for production, it matters for debugging and regression analysis [ESTABLISHED]. The community has developed tools (deterministic modes in PyTorch, seeded data loaders) but full determinism at scale remains elusive [EMERGING].

### 7.7 Data and storage infrastructure

Training at scale requires data infrastructure matching compute scale: training datasets for frontier models comprise trillions of tokens stored in distributed filesystems or object storage; data loading pipelines must sustain terabytes per second to keep GPUs fed; and data preprocessing (tokenization, filtering, deduplication) is itself a large-scale distributed computing problem [ESTABLISHED]. The data layer often becomes the bottleneck: if storage cannot deliver data fast enough, expensive GPUs idle [ESTABLISHED]. Modern training stacks use layered caching — NVMe, DRAM, GPU memory — and prefetch pipelines to hide storage latency [ESTABLISHED]. Data quality infrastructure matters equally: pipelines for deduplication, filtering, quality scoring, and contamination checking are as critical as the compute itself, since model quality is bounded by data quality [ESTABLISHED].

### 7.8 Networking for distributed training

The network is the third pillar of training infrastructure alongside compute and memory [ESTABLISHED]. Inter-node communication uses high-speed interconnects: InfiniBand (dominant in AI clusters, ~400Gb/s per link, RDMA for low latency) and increasingly RoCE (RDMA over Converged Ethernet) for cost efficiency [ESTABLISHED]. Network topology matters: fat-tree and rail-optimized designs minimize congestion for the all-reduce patterns that dominate distributed training [ESTABLISHED]. Communication libraries — NCCL (NVIDIA Collective Communications Library) for GPUs, RCCL for AMD — implement optimized all-reduce, broadcast, and reduction operations that saturate available bandwidth [ESTABLISHED]. A poorly designed network can halve training efficiency even with perfect parallelism: communication overhead grows with cluster size, which is why the largest training runs use the best-connected clusters money can buy [ESTABLISHED].

## 8. Economics of Training Infrastructure

### 8.1 Cost per FLOP

The cost of training is dominated by accelerator-hours: a frontier model training run costs $1M-$100M+ depending on scale and efficiency [ESTABLISHED]. Cost per FLOP has declined over time due to hardware improvements (more FLOPS per dollar) but total training costs have increased due to scale [ESTABLISHED]. The key metric is *useful FLOPs* — FLOPs that contribute to convergence, not wasted computation — which depends on hardware utilization, parallelism efficiency, and algorithmic efficiency [ESTABLISHED].

### 8.2 Utilization and efficiency

GPU utilization (percentage of time GPUs are actively computing) is a critical efficiency metric: well-optimized training achieves 40-60% MFU (Model FLOPs Utilization); poorly optimized training achieves 10-20% [ESTABLISHED]. Improving utilization — through better parallelism, communication overlap, and data loading — can halve training costs without changing model or algorithm [ESTABLISHED]. This is why infrastructure engineering is as important as algorithmic research for AI progress [ESTABLISHED].

### 8.3 Hardware vs. algorithm co-evolution

Hardware and algorithms co-evolve: new hardware capabilities (tensor cores, HBM, NVLink) enable new algorithms (larger models, longer contexts, MoE); new algorithms create demand for new hardware (more memory, faster interconnects, specialized units) [ESTABLISHED]. This co-evolution means infrastructure choices have long-term consequences — investing in the wrong hardware or parallelism strategy can waste millions [ESTABLISHED].

### 8.4 The compute ecosystem and access inequality

Training infrastructure is concentrated: a handful of organizations (OpenAI, Google, Meta, Anthropic, Microsoft) control most frontier training compute, creating barriers to entry for academic and independent researchers [ESTABLISHED]. Cloud GPU rental has democratized access somewhat — researchers can train medium-scale models on rented clusters — but frontier-scale training remains the domain of well-resourced labs [ESTABLISHED]. This concentration has implications for innovation (fewer independent experiments), safety (fewer independent evaluations), and competition (market dynamics favor incumbents) [CONTESTED]. National strategies to build sovereign AI infrastructure — the EU, China, and others investing in domestic compute — reflect recognition that compute access is strategic infrastructure [EMERGING].

## 9. Open Problems and Conclusion

Open problems include: optimal hybrid parallelism for heterogeneous clusters; training efficiency for sparse and MoE models; disaggregated training (separating compute phases); training on heterogeneous hardware (mixing GPU generations); energy-efficient training; and training for models that learn continuously rather than in discrete runs [EMERGING].

Model infrastructure is the foundation upon which AI capability is built. The exponential growth in training compute has made infrastructure a primary research constraint, not just an engineering concern. The field has evolved from single-GPU training to massively distributed systems with sophisticated parallelism, memory optimization, and communication strategies. The key insight is that infrastructure efficiency directly determines what models are feasible: a 2x improvement in training efficiency is equivalent to doubling the compute budget, enabling larger models or more experiments. As AI continues to scale, infrastructure will remain a co-evolving discipline where hardware, software, and algorithms must be designed together.

## Cross-References

- Chapter 25 (Training Neural Networks; AIIS-05-025) — training algorithms and techniques that infrastructure supports.
- Chapter 24 (Neural Architectures; AIIS-05-024) — model architectures that determine parallelism requirements.
- Chapter 96 (AI Serving Architectures; AIIS-20-096) — inference infrastructure complementary to training.
- Chapter 98 (Model Optimization; AIIS-20-098) — compression techniques that reduce infrastructure requirements.
- Chapter 100 (MLOps and AI Economics; AIIS-20-100) — operational management of training infrastructure.

## References / Further Reading

- Narang, S. et al. "Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM." *SC 2021*.
- Rajbhandari, S., et al. "ZeRO: Memory Optimizations Toward Training Trillion Parameter Models." *SC 2020* (DeepSpeed).
- Korthikanti, V., et al. "Reducing Activation Recomputation in Large Transformer Models." *MLSys 2023*.
- Shoeybi, M., et al. "Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism." *arXiv:1909.08053*, 2019.
- Zhao, Y., et al. "PyTorch FSDP: Experiences on Scaling Fully Sharded Data Parallel." *VLDB 2023*.
- Dao, T., et al. "FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness." *NeurIPS 2022*.
- Hoffmann, J., et al. "Training Compute-Optimal Large Language Models" (Chinchilla). *NeurIPS 2022*.
- NVIDIA H100/H200/B200 architecture whitepapers.
- Google TPU documentation and papers.
- AMD Instinct MI300 series documentation.

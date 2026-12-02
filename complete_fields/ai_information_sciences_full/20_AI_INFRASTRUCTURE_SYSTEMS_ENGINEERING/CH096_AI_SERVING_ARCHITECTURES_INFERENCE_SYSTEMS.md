---
domain_id: AIIS-20-096
title: AI Serving Architectures and Inference Systems
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div19-21
keywords: [AI serving, inference architecture, model serving, load balancing, autoscaling, multi-tenancy, latency, throughput, gateway, orchestration]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/20_AI_INFRASTRUCTURE_SYSTEMS_ENGINEERING/CH096_AI_SERVING_ARCHITECTURES_INFERENCE_SYSTEMS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# AI Serving Architectures and Inference Systems

## Abstract

Serving — running trained models to produce predictions at scale — is where AI research meets production engineering. Unlike training, which is a bounded batch process, serving is a continuous, latency-sensitive, multi-tenant operational problem: requests arrive unpredictably, model outputs must meet strict latency budgets, and hardware is expensive. This chapter surveys the architecture of modern AI serving systems. We formalize the serving problem (latency vs. throughput trade-offs, SLOs, batching dynamics), then analyze the major architectural layers: API gateways and request routing, model servers (Triton, vLLM, TensorRT-LLM, TorchServe), batching and scheduling strategies (continuous batching, iteration-level scheduling), distributed inference (tensor/pipeline/data parallelism at serving time), caching and precomputation, and multi-tenant resource management. We compare monolithic vs. microservice serving architectures, examine autoscaling and capacity planning for GPU workloads, and discuss the emerging patterns of edge serving, serverless inference, and inference-specific hardware. The chapter concludes that serving architecture is a first-order determinant of AI system cost and user experience, and that the field is converging on LLM-specialized serving stacks that treat generation as a streaming, memory-bandwidth-bound process.

## Keywords

AI serving, inference architecture, model serving, continuous batching, vLLM, TensorRT-LLM, latency, throughput, SLO, autoscaling, multi-tenancy, edge inference, serverless

## 1. Introduction

Training a model is a capital-intensive, episodic activity; serving it is an operational, continuous one [ESTABLISHED]. A model that achieves state-of-the-art accuracy is worthless if it cannot serve millions of requests within latency budgets at acceptable cost [ESTABLISHED]. Serving architecture determines the economics of AI deployment: inference costs typically dominate total cost of ownership for widely deployed models, and serving efficiency directly determines whether AI features are economically viable [ESTABLISHED].

The serving problem differs fundamentally from training [ESTABLISHED]. Training optimizes throughput over a fixed dataset; serving must optimize *both* latency (time to first token, total response time) *and* throughput (requests per second) under unpredictable load, with strict SLOs (service level objectives) and multi-tenant fairness. Generative models add a further complication: output length is unbounded and data-dependent, so resource consumption per request is unknown until generation completes [ESTABLISHED].

This chapter covers: the serving problem formalized (§2); the serving stack architecture (§3); batching and scheduling (§4); distributed inference (§5); caching and optimization (§6); multi-tenancy and resource management (§7); deployment patterns — cloud, edge, serverless (§8); and open problems (§9).

## 2. The Serving Problem

### 2.1 Latency and throughput

Serving systems must meet two competing objectives [ESTABLISHED]:

- **Latency**: time from request to first response token (TTFT) and total generation time (TPOT — time per output token). Users perceive TTFT as responsiveness and TPOT as "speed" of generation.
- **Throughput**: requests (or tokens) processed per second per unit hardware.

These objectives conflict: batching increases throughput but adds queueing latency; larger batches improve GPU utilization but delay individual requests [ESTABLISHED]. The fundamental trade-off is captured by the *batching curve*: throughput rises with batch size while latency also rises, and the optimal operating point depends on SLOs [ESTABLISHED].

### 2.2 Service level objectives

Production serving is governed by SLOs — explicit targets like "p95 TTFT < 500ms" or "p99 total latency < 5s" [ESTABLISHED]. SLOs drive architectural decisions: they determine acceptable queue depths, required redundancy, and autoscaling aggressiveness. Missing SLOs has business consequences (user churn, SLA penalties); over-provisioning to guarantee SLOs wastes expensive GPU capacity [ESTABLISHED].

### 2.3 The autoregressive generation constraint

LLM serving is uniquely challenging because generation is autoregressive: each token depends on all previous tokens, so tokens must be generated sequentially [ESTABLISHED]. This creates a memory-bandwidth bottleneck — each decoding step reads the entire model's weights from GPU memory, and the arithmetic intensity is low (one token at a time) [ESTABLISHED]. Serving efficiency therefore depends on maximizing batch size (more tokens per weight read) and minimizing memory traffic — which is why KV-cache management and batching dominate LLM serving research [ESTABLISHED].

### 2.4 The KV cache problem

Autoregressive generation requires caching key-value pairs for all previous tokens to avoid recomputation [ESTABLISHED]. The KV cache grows linearly with sequence length and batch size, becoming the dominant memory consumer — often exceeding model weights for long contexts and large batches [ESTABLISHED]. KV cache management — allocation, eviction, paging, and compression — is a central serving challenge addressed by systems like vLLM's PagedAttention [ESTABLISHED].

## 3. The Serving Stack Architecture

### 3.1 Layered architecture

Modern AI serving systems are layered [ESTABLISHED]:

1. **Client/API layer**: REST or gRPC endpoints, authentication, rate limiting, request validation.
2. **Gateway/routing layer**: request routing to appropriate model instances, load balancing, canary deployments, A/B testing.
3. **Model server layer**: the inference engine that loads models, batches requests, and executes forward passes (vLLM, TensorRT-LLM, Triton Inference Server, TorchServe, TF Serving).
4. **Model layer**: the actual model weights and computation (PyTorch, TensorFlow, ONNX, TensorRT engines).
5. **Hardware layer**: GPUs, TPUs, or specialized inference chips (Trainium, Inferentia, Groq, Cerebras).

Each layer has distinct concerns: the gateway handles traffic management; the model server handles batching and scheduling; the model handles computation; the hardware determines raw throughput [ESTABLISHED].

### 3.2 Model servers

Model servers are the core inference engines [ESTABLISHED]. Key systems:

- **NVIDIA Triton Inference Server**: general-purpose, supports multiple frameworks (TensorRT, PyTorch, ONNX, TensorFlow), features dynamic batching, model ensembles, and multi-model serving on shared GPUs [ESTABLISHED].
- **vLLM**: LLM-specialized, pioneered PagedAttention for efficient KV cache management and continuous batching; now the de facto standard for open-source LLM serving [ESTABLISHED].
- **TensorRT-LLM**: NVIDIA's optimized LLM inference library with kernel fusion, quantization, and in-flight batching; tightly integrated with TensorRT compilation [ESTABLISHED].
- **TorchServe**: PyTorch-native serving with dynamic batching and model versioning [ESTABLISHED].
- **TGI (Text Generation Inference)**: Hugging Face's LLM serving stack with continuous batching and quantization [ESTABLISHED].

The trend is toward LLM-specialized servers that treat generation as a streaming, memory-bound process rather than generic tensor computation [EMERGING].

### 3.3 Gateways and routing

API gateways handle the operational complexity of serving: authentication, rate limiting, request routing, load balancing, and observability [ESTABLISHED]. For multi-model deployments, gateways route requests to the appropriate model (e.g., a small model for simple queries, a large model for complex ones) — a pattern called *model routing* or *cascade* that can reduce cost by 50-90% while maintaining quality [EMERGING]. Smart routing based on query complexity is an active research area [EMERGING].

## 4. Batching and Scheduling

### 4.1 Static vs. dynamic batching

Static batching groups a fixed number of requests and processes them together [ESTABLISHED]. Dynamic batching forms batches based on arrival patterns and available capacity, improving utilization [ESTABLISHED]. Continuous batching — the dominant modern approach — allows requests to join and leave batches dynamically as they start and finish, maximizing GPU utilization [ESTABLISHED]. This was pioneered by Orca and is now standard in vLLM, TGI, and TensorRT-LLM [ESTABLISHED].

### 4.2 Iteration-level scheduling

Continuous batching operates at the *iteration level*: each decoding step processes whatever requests are currently active, rather than waiting for a full batch to complete [ESTABLISHED]. This means new requests can be added as soon as resources are available and finished requests are removed immediately, eliminating the "convoy effect" of static batching where fast requests wait for slow ones [ESTABLISHED].

### 4.3 Scheduling policies

Beyond batching, schedulers decide *which* requests to prioritize [ESTABLISHED]. Policies include: FIFO (first-in-first-out, fair but can starve short requests behind long ones), priority-based (latency-sensitive requests first), shortest-job-first (estimate output length, prioritize short generations), and deadline-aware (meet SLOs by prioritizing urgent requests) [ESTABLISHED]. LLM serving adds complexity because output length is unknown until generation completes — schedulers must estimate or adapt [EMERGING].

### 4.4 The prefill/decode phase split

LLM inference has two distinct phases [ESTABLISHED]: **prefill** processes the input prompt (parallel, compute-bound) and **decode** generates output tokens (sequential, memory-bandwidth-bound). These phases have different resource profiles: prefill benefits from large batches and tensor parallelism; decode benefits from memory bandwidth and KV cache capacity [ESTABLISHED]. Advanced systems use *disaggregated serving* — separate GPU pools for prefill and decode — to optimize each phase independently [EMERGING]. This is an active area of systems research with significant cost implications [EMERGING].

## 5. Distributed Inference

### 5.1 When to distribute

Single-GPU serving suffices for models that fit in GPU memory with acceptable batch sizes [ESTABLISHED]. Distribution becomes necessary when: the model exceeds single-GPU memory (large models), throughput requirements exceed single-GPU capacity (high-volume serving), or latency requirements demand parallelization (very large models) [ESTABLISHED].

### 5.2 Tensor parallelism (intra-layer)

Tensor parallelism splits individual layers across GPUs — each GPU holds a shard of the weight matrices and computes partial results that are combined [ESTABLISHED]. For LLMs, this typically means splitting attention heads and MLP intermediate dimensions across GPUs within a node [ESTABLISHED]. Tensor parallelism requires high-bandwidth interconnect (NVLink, InfiniBand) because every layer requires cross-GPU communication [ESTABLISHED]. It is the standard approach for fitting large models on multi-GPU nodes [ESTABLISHED].

### 5.3 Pipeline parallelism (inter-layer)

Pipeline parallelism assigns different layers to different GPUs — GPU 0 runs layers 1-10, GPU 1 runs layers 11-20, etc. — with activations passed between stages [ESTABLISHED]. This reduces communication frequency (only at stage boundaries) but introduces pipeline bubbles (some GPUs idle while others work) and requires careful batch scheduling to fill the pipeline [ESTABLISHED]. Pipeline parallelism is more communication-efficient than tensor parallelism but less flexible for small batches [ESTABLISHED].

### 5.4 Expert parallelism (MoE)

Mixture-of-Experts models add a third dimension: expert parallelism distributes expert networks across GPUs, with a router directing tokens to the appropriate expert [ESTABLISHED]. This enables very large models (hundreds of billions of parameters) to be served efficiently because only a subset of experts is active per token [ESTABLISHED]. MoE serving introduces load-balancing challenges — popular experts can become bottlenecks — and requires sophisticated routing [EMERGING].

### 5.5 Data parallelism (replication)

The simplest distribution: replicate the model across GPUs and route different requests to different replicas [ESTABLISHED]. This scales throughput linearly with replicas and requires no inter-GPU communication during inference, but requires enough memory to hold full model copies [ESTABLISHED]. Data parallelism is the standard for horizontal scaling of serving capacity [ESTABLISHED].

## 6. Caching and Optimization

### 6.1 Response caching

Caching identical or similar requests avoids recomputation [ESTABLISHED]. Exact-match caching works for repeated queries (FAQ bots, common prompts); semantic caching matches requests by embedding similarity, serving cached responses for semantically equivalent queries [EMERGING]. Cache hit rates of 20-40% are common in production LLM applications, significantly reducing cost [ESTABLISHED]. Cache invalidation and freshness are challenges — cached responses may become stale as models update or knowledge changes [ESTABLISHED].

### 6.2 Prefix caching

LLM serving benefits from prefix caching: the KV cache for common prefixes (system prompts, few-shot examples, retrieved context) is computed once and reused across requests [ESTABLISHED]. Since many requests share the same system prompt or context prefix, this can reduce prefill computation by 50-90% [ESTABLISHED]. vLLM and TensorRT-LLM implement automatic prefix caching [ESTABLISHED].

### 6.3 Speculative decoding

Speculative decoding uses a small draft model to propose tokens that a larger model verifies in parallel — if the draft is correct, multiple tokens are accepted at once; if wrong, the large model corrects [ESTABLISHED]. This can provide 2-3x speedup for generation with minimal quality loss, because verification is parallelizable while generation is sequential [ESTABLISHED]. It is covered in depth in CH098; here we note its serving implications: it changes the latency/throughput trade-off and requires careful draft model selection [ESTABLISHED].

## 7. Multi-Tenancy and Resource Management

### 7.1 The multi-tenant challenge

Production serving hosts multiple models, multiple tenants, and multiple use cases on shared hardware [ESTABLISHED]. Multi-tenancy introduces: resource contention (one tenant's load spike affects others), isolation requirements (noisy neighbors, security), and fairness constraints (no tenant should starve) [ESTABLISHED]. GPU sharing is harder than CPU sharing because GPU resources (SMs, memory, interconnect) are less partitionable [ESTABLISHED].

### 7.2 GPU sharing and partitioning

Modern GPUs support hardware partitioning (NVIDIA MIG — Multi-Instance GPU) and time-slicing (CUDA MPS) [ESTABLISHED]. MIG provides hardware-isolated GPU instances with guaranteed resources; MPS provides software-level sharing with better utilization but weaker isolation [ESTABLISHED]. For LLM serving, MIG is increasingly used to host multiple model instances on one GPU, improving utilization from ~30-50% (single model) to ~80-90% (multiple models) [ESTABLISHED].

### 7.3 Autoscaling

Serving capacity must scale with demand: scale up when load increases, scale down when it decreases [ESTABLISHED]. GPU autoscaling is challenging because: model loading takes minutes (not seconds), cold starts are expensive, and scaling decisions must anticipate load rather than react to it [ESTABLISHED]. Strategies include: predictive autoscaling (forecast demand), warm pools (pre-loaded models ready to scale), and spot instances (cheap but interruptible GPUs for non-critical workloads) [ESTABLISHED]. Serverless inference (pay-per-request, auto-scale-to-zero) is emerging but faces cold-start challenges for large models [EMERGING].

## 8. Deployment Patterns

### 8.1 Cloud vs. edge

Cloud serving offers massive scale, latest hardware, and managed services but has latency (network round-trips) and privacy implications (data leaves premises) [ESTABLISHED]. Edge serving — running models on-device or at the network edge — reduces latency and improves privacy but is constrained by device capabilities, battery, and model size [ESTABLISHED]. The trend is hybrid: small models on-device for latency-sensitive or privacy-critical tasks; large models in cloud for complex tasks [ESTABLISHED].

### 8.2 Serverless and managed services

Serverless inference (AWS Lambda, Cloudflare Workers AI, Modal, Replicate) abstracts infrastructure: users deploy model code, the platform handles scaling, billing is per-request [ESTABLISHED]. This reduces operational burden but introduces cold-start latency, less control over performance optimization, and potential vendor lock-in [ESTABLISHED]. Managed services (OpenAI API, Anthropic API, Azure OpenAI) go further: users get API access to frontier models without any infrastructure management [ESTABLISHED].

### 8.3 Private and on-premises serving

For privacy, compliance, or cost reasons, organizations serve models on-premises or in private clouds [ESTABLISHED]. This requires the full serving stack — model servers, orchestration, monitoring — but provides control over data residency and custom optimizations [ESTABLISHED]. Tools like vLLM, TensorRT-LLM, and Kubernetes-based orchestration make private LLM serving increasingly accessible [ESTABLISHED].

### 8.4 Inference on specialized hardware

Beyond general-purpose GPUs, specialized inference hardware is emerging [EMERGING]. Google's TPUs serve both training and inference with high efficiency; AWS Inferentia and Trainium provide cost-effective inference; Cerebras and Groq offer wafer-scale and deterministic architectures claiming order-of-magnitude speedups for specific workloads; and edge accelerators (Apple Neural Engine, Qualcomm Hexagon, NVIDIA Jetson) enable on-device inference [ESTABLISHED]. Each has trade-offs: specialized hardware excels at specific model types but requires porting effort, has smaller ecosystems, and may lag GPU flexibility for novel architectures [ESTABLISHED]. The trend toward hardware diversity means serving stacks must become hardware-agnostic — abstracting model execution so the same model can run on GPUs, TPUs, or custom silicon [EMERGING].

### 8.5 Disaggregated and heterogeneous serving

The most significant architectural trend is disaggregation: separating the serving pipeline into specialized stages that can be optimized and scaled independently [EMERGING]. Prefill and decode disaggregation (separate GPU pools for prompt processing vs. token generation) is now deployed in production systems, improving goodput by 2-3x for mixed-length workloads [EMERGING]. Further disaggregation separates model routing (which model handles a request), retrieval (fetching context), and post-processing (guardrails, formatting) into independently scalable services [EMERGING]. This mirrors the microservices evolution in cloud computing and reflects a deeper insight: LLM serving is not a single problem but a pipeline of problems with different resource profiles [EMERGING].

### 8.6 Observability for serving systems

Serving systems require specialized observability because their performance characteristics differ from traditional services [ESTABLISHED]. Key metrics include: TTFT (time to first token) and TPOT (time per output token) distributions, not just total latency; queue depth and batch utilization (are GPUs efficiently batched?); KV cache hit rates (prefix caching effectiveness); preemption rates (how often running requests are evicted for higher-priority ones); and per-model, per-tenant cost attribution [ESTABLISHED]. Tracing is equally important: a single user request may span gateway, router, model server, retrieval service, and guardrails — distributed tracing must follow the request across these boundaries to diagnose latency and failures [ESTABLISHED]. Serving observability is harder than traditional APM because the "work" is variable-length generation: a request's resource consumption is unknown until completion, making capacity forecasting and cost attribution inherently uncertain [EMERGING].

### 8.7 The future of serving architecture

Several trends will shape serving architecture [EMERGING]: (1) *speculative and parallel decoding* becoming standard, changing the latency model; (2) *heterogeneous hardware pools* — serving different model sizes and modalities on different accelerators within one cluster; (3) *stateful serving* — maintaining conversation state, KV caches, and user context across requests rather than treating each as independent; (4) *agentic serving* — infrastructure designed for multi-step agent workflows with tool calls, long-running tasks, and human-in-the-loop pauses; and (5) *energy-aware scheduling* — routing workloads to minimize carbon footprint, not just latency or cost [EMERGING]. The common thread is that serving is evolving from a stateless request-response service into a stateful, multi-stage computational platform — closer to an operating system for AI workloads than a traditional web service [HYPOTHESIS].

### 8.8 Capacity planning and demand forecasting

Serving capacity must be provisioned ahead of demand, but AI workloads are notoriously spiky: viral features, news-driven queries, and batch processing jobs create unpredictable load [ESTABLISHED]. Capacity planning for GPU workloads is harder than for CPU workloads because: hardware is expensive and scarce (can't just "add more" quickly), model loading takes minutes (cold starts are costly), and demand forecasting is unreliable for novel applications [ESTABLISHED]. Strategies include: over-provisioning for critical workloads (accepting idle capacity for availability), predictive autoscaling based on historical patterns and leading indicators, queue-based load leveling (absorbing spikes in queues rather than rejecting), and graceful degradation under overload (reducing model size or refusing non-critical requests) [ESTABLISHED]. The economics are stark: a single H100 GPU costs ~$2-3/hour; a serving cluster of 100 GPUs costs ~$200K/month — making utilization efficiency as important as raw capacity [ESTABLISHED].

## 9. Open Problems and Conclusion

Open problems include: optimal prefill/decode disaggregation; dynamic model routing that maintains quality while reducing cost; serving for multi-modal and agentic workloads with complex dependencies; energy-efficient serving (performance per watt); and serving for models that continue learning or adapting post-deployment [EMERGING].

AI serving architecture is a mature but rapidly evolving field. The convergence on LLM-specialized serving stacks — continuous batching, PagedAttention, prefix caching, speculative decoding — has dramatically improved efficiency, but the fundamental challenges remain: autoregressive generation is memory-bound, KV cache management is complex, and the latency-throughput trade-off is unforgiving. As models grow larger and use cases more demanding, serving architecture will continue to be a primary determinant of AI system economics and user experience.

## Cross-References

- Chapter 25 (Training Neural Networks; AIIS-05-025) — training infrastructure that serving depends on.
- Chapter 98 (Model Optimization: Quantization, Pruning, Distillation; AIIS-20-098) — optimization techniques that improve serving efficiency.
- Chapter 100 (MLOps, LLMOps, and AI Economics; AIIS-20-100) — operational practices and cost management for serving.
- Chapter 17 (Databases and Data Engineering; AIIS-17-*) — caching and storage patterns applicable to serving.
- Division 21 (AI Evaluation, Reliability and Safety) — reliability engineering for serving systems.

## References / Further Reading

- Kwon, W., et al. "Efficient Memory Management for Large Language Model Serving with PagedAttention." *SOSP 2023* (vLLM).
- Yu, G., et al. "Orca: A Distributed Serving System for Transformer-Based Generative Models." *OSDI 2022* (continuous batching).
- NVIDIA TensorRT-LLM documentation and papers (2023-2024).
- Hugging Face Text Generation Inference (TGI) documentation.
- Triton Inference Server documentation (NVIDIA).
- Agrawal, A., et al. "SARATHI: Efficient LLM Inference by Piggybacking Decodes with Chunked Prefills." *MLSys 2024*.
- Zhong, Y., et al. "DistServe: Disaggregating Prefill and Decoding for Goodput-optimized Large Language Model Serving." *OSDI 2024*.
- Leviathan, Y., et al. "Fast Inference from Transformers via Speculative Decoding." *ICML 2023*.
- Shazeer, N. "Fast Transformer Decoding: One Write-Head is All You Need." *arXiv:1911.02150*, 2019.
- AWS, Azure, and GCP documentation on managed inference services.

---
domain_id: AIIS-20-098
title: Model Optimization — Quantization, Pruning, Distillation, and Efficient Inference
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div19-21
keywords: [quantization, pruning, knowledge distillation, speculative decoding, model compression, efficient inference, low-rank adaptation, sparsity, compilation, KV cache optimization]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/20_AI_INFRASTRUCTURE_SYSTEMS_ENGINEERING/CH098_MODEL_OPTIMIZATION_COMPRESSION_EFFICIENCY.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Model Optimization — Quantization, Pruning, Distillation, and Efficient Inference

## Abstract

Model optimization reduces the computational and memory cost of AI models without (ideally) sacrificing capability. As models grow to hundreds of billions of parameters, optimization has become essential for practical deployment: it reduces inference latency, lowers memory requirements, decreases energy consumption, and enables deployment on edge devices. This chapter surveys the major optimization techniques and their trade-offs. We cover quantization (reducing numerical precision from FP32 to FP16/BF16/INT8/INT4/FP8), pruning (removing redundant weights, structured and unstructured), knowledge distillation (training smaller models to mimic larger ones), low-rank adaptation and parameter-efficient methods, speculative decoding (using small models to accelerate large ones), sparsity exploitation, and compilation/kernel optimization (operator fusion, custom kernels, graph optimization). For each technique we analyze the mechanism, typical compression ratios, quality impact, and deployment considerations. We examine how techniques compose (quantization + distillation + speculative decoding) and the emerging frontier of extreme compression (1-2 bit models) and hardware-aware optimization. The chapter establishes that optimization is not a post-training afterthought but a co-design discipline where model architecture, training, and deployment constraints must be balanced.

## Keywords

quantization, pruning, knowledge distillation, speculative decoding, model compression, efficient inference, LoRA, sparsity, model optimization, edge deployment

## 1. Introduction

The computational cost of AI models creates a fundamental tension: larger models are more capable but more expensive to run [ESTABLISHED]. Model optimization resolves this tension by reducing cost while preserving (or sometimes improving) capability [ESTABLISHED]. The techniques are diverse — from numerical precision reduction to architectural redesign — but share a common goal: maximize capability per unit of compute, memory, and energy [ESTABLISHED].

Optimization matters at every stage: training efficiency (faster training, less memory), inference efficiency (lower latency, higher throughput), and deployment flexibility (edge devices, mobile, embedded) [ESTABLISHED]. For LLMs specifically, optimization is essential: a 70B parameter model in FP16 requires ~140GB of memory — exceeding most GPUs — but quantized to INT4 requires only ~35GB, fitting on a single consumer GPU [ESTABLISHED].

This chapter covers: quantization (§2); pruning (§3); knowledge distillation (§4); parameter-efficient methods (§5); speculative decoding and inference acceleration (§6); sparsity and mixture-of-experts (§7); compilation and kernel optimization (§8); and open problems (§9).

## 2. Quantization

### 2.1 What quantization does

Quantization reduces the numerical precision used to represent model weights and activations [ESTABLISHED]. Instead of FP32 (32-bit floating point), models can use FP16 (16-bit), BF16 (16-bit with wider exponent), INT8 (8-bit integer), INT4 (4-bit), or even 1-2 bits [ESTABLISHED]. Lower precision means less memory, faster computation (on hardware with native low-precision support), and lower energy consumption [ESTABLISHED].

### 2.2 Post-training quantization (PTQ)

Post-training quantization applies precision reduction to an already-trained model without retraining [ESTABLISHED]. Methods include: round-to-nearest (simplest, largest quality loss), GPTQ (optimal brain quantization, uses second-order information to minimize error), AWQ (activation-aware weight quantization, protects important weights), and SmoothQuant (migrates quantization difficulty from activations to weights) [ESTABLISHED]. PTQ is fast (minutes to hours) but quality degrades more at aggressive bit-widths [ESTABLISHED].

### 2.3 Quantization-aware training (QAT)

Quantization-aware training simulates quantization during training, allowing the model to adapt to reduced precision [ESTABLISHED]. QAT produces better quality than PTQ at the same bit-width but requires retraining (or fine-tuning) — more expensive but higher quality [ESTABLISHED]. For LLMs, QAT is typically applied as a fine-tuning stage after pretraining [ESTABLISHED].

### 2.4 Practical quantization for LLMs

For LLM deployment, the practical sweet spot is INT8 for minimal quality loss (~1-2% degradation) and INT4 for significant compression (~4x memory reduction, ~2-5% degradation depending on method) [ESTABLISHED]. GPTQ and AWQ are the standard INT4 methods; SmoothQuant enables INT8 for models with outlier activations [ESTABLISHED]. FP8 is emerging as a hardware-supported format (NVIDIA H100+) offering near-FP16 quality at INT8 speed [EMERGING]. Below 4 bits, quality degradation becomes severe — 2-bit quantization typically loses 10-30% capability — though recent work (BitNet, ternary models) shows promise [EMERGING].

### 2.5 Quantization trade-offs

Quantization trades quality for efficiency: more aggressive quantization (lower bits) means more compression but more quality loss [ESTABLISHED]. The optimal bit-width depends on the task — some tasks (simple classification) tolerate aggressive quantization; others (complex reasoning, factual accuracy) require higher precision [ESTABLISHED]. Mixed-precision quantization — different bit-widths for different layers — can improve the trade-off by protecting sensitive layers [EMERGING].

## 3. Pruning

### 3.1 Unstructured pruning

Unstructured pruning removes individual weights below a threshold or with smallest magnitude [ESTABLISHED]. It can remove 50-90% of weights with minimal quality loss, but the resulting sparse matrices are hard to accelerate on standard hardware — sparse operations are often slower than dense ones unless specialized hardware or libraries are used [ESTABLISHED]. Unstructured pruning is most useful for model compression (storage) rather than speedup [ESTABLISHED].

### 3.2 Structured pruning

Structured pruning removes entire structures — neurons, channels, attention heads, or layers — producing models that are smaller and faster on standard hardware [ESTABLISHED]. It is more hardware-friendly but typically removes fewer parameters before quality degrades significantly [ESTABLISHED]. For transformers, structured pruning can remove entire attention heads (some heads are redundant) or MLP neurons [ESTABLISHED].

### 3.3 Pruning for LLMs

LLM pruning is challenging because modern LLMs are trained at scales where retraining after pruning is expensive [ESTABLISHED]. Techniques include: magnitude pruning (simplest), Wanda (pruning based on weight and activation magnitudes), SparseGPT (second-order pruning), and layer pruning (removing entire layers for depth reduction) [ESTABLISHED]. LLM pruning typically achieves 20-50% parameter reduction with acceptable quality loss, less than the 90%+ possible for smaller models [ESTABLISHED].

### 3.4 The lottery ticket hypothesis

The lottery ticket hypothesis suggests that dense networks contain sparse sub-networks ("winning tickets") that can be trained to match the full network's performance [ESTABLISHED]. This has implications for pruning: the best sparse sub-network may not be the one with smallest weights but requires training to find [ESTABLISHED]. For LLMs, finding winning tickets at scale remains challenging [EMERGING].

## 4. Knowledge Distillation

### 4.1 The distillation mechanism

Knowledge distillation trains a smaller "student" model to mimic a larger "teacher" model's outputs [ESTABLISHED]. The student learns not just from ground-truth labels but from the teacher's soft predictions (probability distributions over outputs), which contain richer information about the teacher's knowledge [ESTABLISHED]. This allows students to achieve much of the teacher's performance with far fewer parameters [ESTABLISHED].

### 4.2 Distillation for LLMs

LLM distillation typically uses: output distribution matching (student matches teacher's token probabilities), hidden state matching (student matches teacher's internal representations), and task-specific distillation (student learns specific capabilities) [ESTABLISHED]. Distilled models like DistilBERT, TinyLlama, and Phi demonstrate that students can achieve 80-95% of teacher performance at 10-25% of the size [ESTABLISHED]. For reasoning tasks, distillation is harder — students may learn the teacher's outputs without learning its reasoning process [CONTESTED].

### 4.3 Distillation trade-offs

Distillation trades capability for efficiency: students are smaller and faster but may lose capabilities the teacher has — especially on tasks not covered by the distillation data [ESTABLISHED]. Distillation also creates dependency: the student inherits the teacher's biases and failure modes [ESTABLISHED]. For production, distillation is often combined with quantization and pruning for maximum compression [EMERGING].

## 5. Parameter-Efficient Methods

### 5.1 Low-Rank Adaptation (LoRA)

LoRA freezes the base model's weights and trains small low-rank adapter matrices that modify the model's behavior [ESTABLISHED]. Instead of updating all $P$ parameters, LoRA updates only $r \times (d_{in} + d_{out})$ parameters per adapted layer, where $r$ is the rank (typically 8-64) [ESTABLISHED]. For a 7B model, LoRA with rank 16 updates ~0.1% of parameters while achieving near-full-fine-tuning performance [ESTABLISHED]. LoRA enables: cheap fine-tuning (multiple adapters for different tasks), easy deployment (swap adapters instead of models), and reduced memory (only store small adapters) [ESTABLISHED].

### 5.2 Other parameter-efficient methods

Prefix tuning, prompt tuning, and adapter layers are related methods that add small trainable parameters while freezing the base model [ESTABLISHED]. These are covered in CH035 (prompting and adaptation); here we note their inference implications: parameter-efficient methods enable serving many specialized models from one base model by swapping small adapters — a form of multi-tenancy at the model level [ESTABLISHED].

### 5.3 Quantization of adapters

LoRA adapters can themselves be quantized for further compression, enabling deployment of many adapters with minimal overhead [ESTABLISHED]. This is particularly useful for multi-tenant serving where different users or tasks need different model behaviors [EMERGING].

## 6. Speculative Decoding and Inference Acceleration

### 6.1 Speculative decoding

Speculative decoding accelerates autoregressive generation by using a small "draft" model to propose multiple tokens that a larger "target" model verifies in parallel [ESTABLISHED]. If the draft model's proposals are correct, multiple tokens are accepted at once; if wrong, the target model corrects [ESTABLISHED]. This provides 2-3x speedup for generation with minimal quality loss, because verification is parallelizable while generation is sequential [ESTABLISHED]. The key insight: draft models can be much smaller (10-100x) and still propose useful tokens because most tokens are predictable [ESTABLISHED].

### 6.2 Medusa and multi-head decoding

Medusa adds multiple prediction heads to a single model, enabling parallel prediction of multiple future tokens without a separate draft model [ESTABLISHED]. This achieves similar speedups to speculative decoding with less complexity [ESTABLISHED]. Other approaches include lookahead decoding, prompt lookup decoding (reusing patterns from the prompt), and self-speculative decoding (using the model's own early layers as the draft) [ESTABLISHED].

### 6.3 Inference acceleration techniques

Beyond speculative decoding, inference acceleration includes: KV cache optimization (PagedAttention, KV cache quantization, KV cache eviction), continuous batching (discussed in CH096), operator fusion (combining operations to reduce memory traffic), custom kernels (FlashAttention, fused attention), and compilation (TorchScript, TensorRT, XLA) [ESTABLISHED]. These techniques are complementary and often combined for maximum speedup [ESTABLISHED].

## 7. Sparsity and Mixture-of-Experts

### 7.1 Sparse models

Sparse models activate only a subset of parameters per input — through pruning (fixed sparsity) or routing (dynamic sparsity) [ESTABLISHED]. Mixture-of-Experts (MoE) is the dominant sparse architecture: a router directs each token to a subset of expert networks, so only a fraction of parameters is active per token [ESTABLISHED]. MoE models achieve the capacity of large models with the compute of smaller ones — e.g., Mixtral 8x7B has ~47B total parameters but activates only ~13B per token [ESTABLISHED]. MoE is covered technically in CH024 (neural architectures); here we note its optimization implications: MoE models are already "optimized" for compute efficiency but require specialized serving infrastructure for expert routing and load balancing [ESTABLISHED].

### 7.2 Sparsity exploitation

Hardware support for sparsity is limited: GPUs have sparse tensor cores but the speedup is often less than theoretical due to irregular access patterns [ESTABLISHED]. Structured sparsity (block-sparse patterns) is more hardware-friendly than unstructured [ESTABLISHED]. The trend is toward architectures that are sparse by design (MoE, sparse attention) rather than pruning dense models to sparsity [EMERGING].

## 8. Compilation and Kernel Optimization

### 8.1 Graph compilation

Compilation frameworks (TensorRT, XLA, TVM, torch.compile) optimize model execution by: operator fusion (combining multiple operations into one kernel), memory planning (reusing memory buffers), constant folding, and kernel selection (choosing optimal implementations) [ESTABLISHED]. Compilation can provide 1.5-3x speedup for inference with no quality loss, making it one of the highest-ROI optimization techniques [ESTABLISHED].

### 8.2 Custom kernels

Custom GPU kernels for specific operations — FlashAttention (IO-aware attention), fused layer normalization, fused SwiGLU — can provide significant speedups by reducing memory traffic and improving cache utilization [ESTABLISHED]. FlashAttention, for example, reduces attention memory from quadratic to linear in sequence length, enabling longer contexts [ESTABLISHED]. Writing custom kernels requires deep systems expertise but is often necessary for state-of-the-art performance [ESTABLISHED].

### 8.3 Hardware-aware optimization

The most effective optimization is hardware-aware: choosing quantization formats the hardware supports natively, designing kernels for specific memory hierarchies, and selecting parallelism strategies that match interconnect capabilities [ESTABLISHED]. This is why optimization is increasingly a co-design problem — model, compiler, and hardware must be designed together [EMERGING].

### 8.4 Emerging compression frontiers

Research continues to push compression boundaries [EMERGING]. Ternary and binary models — weights restricted to {-1, 0, +1} or {0, 1} — promise 8-16x compression with minimal quality loss, though current results apply mainly to smaller models or require specialized training [EMERGING]. Neural architecture search for efficient architectures (designing small models that match large model performance) complements post-hoc compression [ESTABLISHED]. Diffusion-based and flow-based compression of model weights, and learned compression codecs for model parameters, are active research directions [EMERGING]. The frontier question is whether compression ratios of 100x+ are achievable without unacceptable quality loss — current evidence suggests task-dependent limits, with reasoning and knowledge tasks degrading faster than pattern-matching tasks [CONTESTED].

### 8.5 Choosing an optimization strategy

Optimization strategy should be driven by deployment constraints rather than maximal compression [ESTABLISHED]. The decision framework: (1) identify the binding constraint — memory (edge deployment), latency (interactive applications), throughput (high-volume serving), or cost (budget-limited); (2) apply the cheapest technique that resolves it — caching and batching before quantization, quantization before pruning, distillation only when retraining is feasible; (3) measure quality impact on the actual task, not proxy benchmarks; and (4) compose techniques carefully — quantization after distillation compounds error, while quantization-aware distillation can recover it [ESTABLISHED]. A common production stack for LLMs is: distill to a smaller model if needed → quantize to INT8/INT4 → serve with continuous batching, prefix caching, and speculative decoding → compile with TensorRT or equivalent [ESTABLISHED]. Each layer compounds: a 70B model distilled to 8B, quantized to INT4, and served with 2x speculative speedup can deliver large-model quality at small-model cost — when the task permits [EMERGING].

### 8.6 On-device and edge optimization

Edge deployment imposes the strictest constraints: memory measured in megabytes not gigabytes, latency budgets of milliseconds, battery power limits, and no cloud fallback [ESTABLISHED]. The optimization stack for edge is aggressive: small models (1-3B parameters or less), INT4 or lower quantization, pruning to sparse efficient architectures, knowledge distillation from large teachers, and hardware-specific compilation for mobile NPUs and DSPs [ESTABLISHED]. Techniques like Apple's on-device foundation models, MediaPipe/Qualcomm AI Hub pipelines, and Android's AICore demonstrate production edge AI at scale [ESTABLISHED]. The quality gap between edge and cloud models remains significant for complex tasks, but is narrowing rapidly for narrow tasks — suggesting a future of hybrid systems where simple tasks run locally and complex ones escalate to cloud [EMERGING]. Privacy benefits of on-device processing — data never leaves the device — provide additional motivation beyond performance [ESTABLISHED].

### 8.7 The optimization lifecycle

Model optimization is not a one-time step but a continuous lifecycle: models are optimized for deployment, monitored for quality drift, re-optimized as hardware improves, and occasionally re-distilled as better teachers emerge [ESTABLISHED]. The lifecycle interacts with MLOps (CH100): optimization decisions are versioned, evaluated, and rolled back like any other model change [ESTABLISHED]. A subtle risk is *optimization-induced drift*: a quantized model may behave differently enough that downstream evaluations no longer apply — quality must be re-verified after each optimization step [ESTABLISHED]. Best practice treats optimization as part of the model artifact: the optimized model, its compression recipe, and its quality evaluation are versioned together [ESTABLISHED].

### 8.8 Quality preservation under compression

The central tension in model optimization is preserving capability while reducing cost [ESTABLISHED]. Quality degradation from compression is not uniform: it hits hardest on tasks requiring precise knowledge (factual recall), complex multi-step reasoning, and rare capabilities — while barely affecting pattern-matching and common-case performance [ESTABLISHED]. This asymmetry means aggregate benchmark scores can mask capability-specific losses: a quantized model may retain 95% average accuracy while losing 30% on edge-case reasoning [ESTABLISHED]. Evaluation of compressed models therefore requires capability-stratified analysis — measuring performance across task types, difficulty levels, and input distributions — not just aggregate scores [EMERGING]. For safety-critical applications, compression may be unacceptable even when average quality loss is small, because the lost capabilities may be exactly those needed in rare high-stakes cases [CONTESTED].

### 8.9 Compression for multimodal and agentic models

Optimization techniques developed for text models extend imperfectly to other modalities [EMERGING]. Multimodal models (vision-language, audio) have different compression characteristics: vision encoders tolerate quantization differently than language decoders; audio models have temporal structure that pruning may disrupt; and cross-modal alignment may be fragile under compression [EMERGING]. Agentic systems face a different challenge: the "model" includes not just weights but prompts, tools, memory, and orchestration logic — optimizing only the weights misses the system-level optimization opportunities (cheaper models for simple steps, caching tool results, compressing context) [EMERGING]. The frontier is *system-level optimization*: treating the entire AI application — models, prompts, retrieval, tools — as the optimization target rather than individual components [EMERGING].

## 9. Open Problems and Conclusion

Open problems include: extreme quantization (1-2 bits) with acceptable quality; pruning methods that preserve reasoning capabilities; distillation that transfers reasoning not just outputs; speculative decoding for non-autoregressive and multimodal models; and hardware-software co-design for next-generation accelerators [EMERGING].

Model optimization is the discipline that makes AI economically viable. The techniques — quantization, pruning, distillation, speculative decoding, compilation — each trade quality for efficiency in different ways, and they compose to achieve compression ratios of 10-100x with acceptable quality loss [ESTABLISHED]. The field is converging on a co-design approach where model architecture, training, optimization, and deployment are designed together rather than sequentially. As models grow larger and deployment constraints tighter, optimization will remain essential — not as an afterthought but as a first-class design consideration.

## Cross-References

- Chapter 25 (Training Neural Networks; AIIS-05-025) — training techniques including quantization-aware training.
- Chapter 24 (Neural Architectures; AIIS-05-024) — model architectures that determine optimization strategy.
- Chapter 96 (AI Serving Architectures; AIIS-20-096) — serving systems that benefit from optimization.
- Chapter 97 (Model Infrastructure; AIIS-20-097) — hardware that optimization targets.
- Chapter 100 (MLOps and AI Economics; AIIS-20-100) — operational deployment of optimized models.
- Chapter 35 (LLM Capabilities and Limitations; AIIS-06-035) — model capabilities that optimization must preserve.

## References / Further Reading

- Frantar, E., & Alistarh, D. "Optimal Brain Compression: A Framework for Accurate Post-Training Quantization and Pruning." *NeurIPS 2022* (GPTQ).
- Lin, J., et al. "AWQ: Activation-aware Weight Quantization for On-Device LLM Compression and Acceleration." *MLSys 2024*.
- Dettmers, T., et al. "LLM.int8(): 8-bit Matrix Multiplication for Transformers at Scale." *NeurIPS 2022*.
- Dettmers, T., et al. "The Case for 4-bit Precision: k-bit Inference Scaling Laws." *ICML 2023*.
- Hinton, G., Vinyals, O., & Dean, J. "Distilling the Knowledge in a Neural Network." *NeurIPS 2015 Deep Learning Workshop*.
- Sanh, V., et al. "DistilBERT, a Distilled Version of BERT." *EMNLP 2019*.
- Hu, E. J., et al. "LoRA: Low-Rank Adaptation of Large Language Models." *ICLR 2022*.
- Leviathan, Y., et al. "Fast Inference from Transformers via Speculative Decoding." *ICML 2023*.
- Cai, T., et al. "Medusa: Simple LLM Inference Acceleration Framework with Multiple Decoding Heads." *ICML 2024*.
- Dao, T., et al. "FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness." *NeurIPS 2022*.
- Frantar, E., & Alistarh, D. "SparseGPT: Massive Language Models Can Be Accurately Pruned in One-Shot." *ICML 2023*.
- Sun, M., et al. "A Simple and Effective Pruning Approach for Large Language Models." (Wanda) *ICLR 2024*.

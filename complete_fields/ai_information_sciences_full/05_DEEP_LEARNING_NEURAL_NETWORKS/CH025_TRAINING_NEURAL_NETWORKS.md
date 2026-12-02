---
domain_id: AIIS-05-025
title: "Training Neural Networks at Scale: Optimizers, Distributed Systems, Mixed Precision, and Model Compression"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div04rem-05
keywords: [neural network training, distributed training, data parallelism, model parallelism, mixed precision, gradient checkpointing, knowledge distillation, quantization, pruning, fine-tuning, learning rate]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/05_DEEP_LEARNING_NEURAL_NETWORKS/CH025_TRAINING_NEURAL_NETWORKS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Training Neural Networks at Scale: Optimizers, Distributed Systems, Mixed Precision, and Model Compression

## Abstract

Training a neural network is an engineering problem as much as a mathematical one. This chapter covers the systems and techniques that make large-scale training feasible and efficient: optimizers and their hyperparameters, batching strategies, learning-rate schedules, and gradient clipping; distributed training across data, tensor, pipeline, and expert parallelism; memory optimization via gradient checkpointing and mixed precision; and the model-compression toolkit—quantization, pruning, and knowledge distillation—that shrinks trained models for deployment. It also covers fine-tuning paradigms (full, parameter-efficient, instruction tuning) that adapt pretrained models to downstream tasks. For each technique the chapter gives the mechanism, implementation considerations, and tradeoffs; it closes with open problems of training efficiency, data quality at scale, and the environmental cost of large-scale training.

## Keywords

neural network training, distributed training, data parallelism, model parallelism, pipeline parallelism, mixed precision, gradient checkpointing, knowledge distillation, quantization, pruning, fine-tuning, LoRA, AdamW, large batch training

## 1. The Training Loop

### 1.1 Anatomy of a training step

A single training step for mini-batch $B$:

```
for each batch:
    logits ← model(x_batch)                    # forward pass
    loss ← loss_fn(logits, y_batch)             # compute loss
    grads ← backward(loss)                      # backpropagation (Chapter 023)
    grads ← clip(grads, max_norm)               # optional gradient clipping
    optimizer.step(grads)                       # parameter update
    scheduler.step()                            # LR schedule update
    zero_grad()                                 # clear gradients
```

The loop repeats for $T$ steps or until convergence. The three computational phases—forward, backward, optimizer—have different hardware profiles: forward and backward are GPU-bound matrix multiplications; optimizer updates are memory-bound [ESTABLISHED].

### 1.2 Batching and data loading

**Mini-batch size** $B$ is a critical hyperparameter: larger batches give stabler gradients and better GPU utilization but require learning-rate scaling and may generalize worse than small batches [ESTABLISHED]. The linear scaling rule (Goyal et al., 2017) suggests scaling LR proportionally with batch size for large-batch training; warmup is essential to prevent early instability [ESTABLISHED]. **Data loading** must keep the GPU fed: prefetching, pinned memory, multiple workers, and on-the-fly augmentation prevent the GPU from idling [ESTABLISHED].

## 2. Optimizers and Hyperparameters

### 2.1 Optimizer landscape

Chapter 023 covered SGD, momentum, Adam, AdamW, and learning-rate schedules. At scale, additional considerations [ESTABLISHED]:

- **AdamW is the default** for transformer training: decoupled weight decay, bias-corrected moments, works across tasks without extensive tuning [ESTABLISHED].
- **Learning rate is the most important hyperparameter:** too high → divergence; too low → slow convergence. Typical range $10^{-5}$ to $10^{-3}$ for AdamW on transformers; warmup over first 1–5% of steps prevents early instability [ESTABLISHED].
- **Gradient clipping:** clip global norm $\|g\|_2$ to $\tau$ (typically 1.0) prevents exploding gradients in RNNs and transformers; cheap insurance [ESTABLISHED].
- **Second-order methods** (natural gradient, Shampoo, SOAP): approximate curvature for faster convergence; promising but rarely used at scale due to memory/compute cost [EMERGING].

### 2.2 Large-batch training

Training with batch sizes of 32K–4M examples requires LR scaling and warmup [ESTABLISHED]. Techniques: **LARS/LAMB** (layer-wise adaptive LR for large batches), **gradient accumulation** (simulate large batch with multiple forward/backward passes before one update—memory-efficient but slower) [ESTABLISHED]. Very large batches reduce the number of optimizer steps, hurting generalization unless LR and schedule are tuned carefully [EMERGING/CONTESTED].

## 3. Distributed Training

### 3.1 The scaling problem

Training a large model requires more compute than a single GPU provides. **Distributed training** partitions work across multiple GPUs/nodes [ESTABLISHED]. The three axes:

- **Data parallelism:** each worker holds a replica of the model and a shard of the data; gradients are synchronized after each step. Simple but replicates model memory [ESTABLISHED].
- **Model parallelism (tensor parallelism):** splits individual layers across workers—each worker computes part of a matrix multiplication. Reduces per-worker memory but requires frequent communication [ESTABLISHED].
- **Pipeline parallelism:** splits layers into stages; micro-batches flow through the pipeline. Suffers from pipeline bubbles (idle time at stage boundaries) unless carefully scheduled [ESTABLISHED].

### 3.2 Data parallelism details

**Data parallel (DP):** replicate model on each GPU, split batch across GPUs, all-reduce gradients after backward pass [ESTABLISHED]. Communication overhead scales with model size; for models that fit in one GPU's memory, DP is simplest [ESTABLISHED].

**Fully sharded data parallel (FSDP):** shards model parameters, gradients, and optimizer states across workers, gathering them on demand for compute; reduces memory per worker at the cost of communication [ESTABLISHED]. PyTorch FSDP, DeepSpeed ZeRO are implementations [ESTABLISHED].

**ZeRO (Zero Redundancy Optimizer):** partitions optimizer states (ZeRO-1), gradients (ZeRO-2), and parameters (ZeRO-3) across workers; enables training models 10× larger than single-GPU memory [ESTABLISHED].

### 3.3 Model and pipeline parallelism

**Tensor parallelism** splits weight matrices: for a linear layer $Y = XW$, partition $W$ column-wise so each worker computes $Y_i = XW_i$ then all-gather $Y = [Y_1, \dots, Y_k]$; requires all-reduce/all-gather every layer—high bandwidth demand [ESTABLISHED]. Used within a single node (NVLink) for large models (Megatron-LM) [ESTABLISHED].

**Pipeline parallelism** partitions layers into stages; micro-batches flow through asynchronously. GPipe introduced pipeline parallelism; PipeDream and its variants reduce bubbles via interleaved scheduling [ESTABLISHED]. Combined tensor + pipeline + data parallelism (3D parallelism) is standard for training models with hundreds of billions of parameters [ESTABLISHED].

### 3.4 Communication and synchronization

Gradient synchronization uses **all-reduce** operations (ring all-reduce is bandwidth-optimal) [ESTABLISHED]. Asynchronous SGD avoids synchronization stalls but introduces gradient staleness and convergence issues [ESTABLISHED/EMERGING]. Overlapping communication with computation (compute gradients while all-reducing previous layer's gradients) hides much of the communication cost [ESTABLISHED].

## 4. Memory Optimization

### 4.1 The memory bottleneck

Training memory is dominated by: model parameters, gradients, optimizer states (Adam: 2× params for moments), activations for backprop, and temporary buffers [ESTABLISHED]. For a model with $P$ parameters and batch size $B$, memory is roughly $16P$ bytes (params + grads + 2 optimizer states in FP32) plus activation memory $O(B \cdot L \cdot d)$ [ESTABLISHED].

### 4.2 Gradient checkpointing

**Gradient checkpointing** (activation checkpointing) trades compute for memory: instead of storing all layer activations for backward pass, store only selected checkpoint activations and recompute the rest during backward [ESTABLISHED]. Reduces activation memory by ~sqrt($L$) at the cost of ~30% extra compute [ESTABLISHED]. Essential for training very deep/large models on limited memory [ESTABLISHED].

### 4.3 Mixed precision training

**Mixed precision** stores master weights in FP32 but computes forward/backward in FP16 or BF16, reducing memory and increasing throughput [ESTABLISHED]. Details:

- **FP16:** 16-bit floating point; range limited (max ~65K), requires loss scaling to prevent gradient underflow [ESTABLISHED].
- **BF16:** 16-bit with FP32's exponent range; no loss scaling needed; preferred for training stability [ESTABLISHED].
- **FP8:** 8-bit floating point for even greater efficiency; emerging in latest hardware (H100, Blackwell) [EMERGING].
- **Automatic mixed precision (AMP):** PyTorch/TensorFlow automatically choose which ops run in low precision [ESTABLISHED].

Mixed precision typically gives 1.5–3× speedup with negligible accuracy loss when done correctly [ESTABLISHED].

## 5. Model Compression and Efficient Inference

### 5.1 Quantization

**Quantization** reduces numerical precision of weights/activations: FP32 → FP16 → INT8 → INT4 [ESTABLISHED]. Post-training quantization (PTQ) converts a trained model without retraining; quantization-aware training (QAT) fine-tunes with quantization simulated during training [ESTABLISHED]. INT8 gives ~4× memory reduction and speedup on hardware with INT8 support (TensorRT, TFLite); INT4 gives ~8× but requires careful handling to avoid accuracy loss [ESTABLISHED]. Per-channel/per-group scaling preserves accuracy better than per-tensor [ESTABLISHED].

### 5.2 Pruning

**Pruning** removes unnecessary weights or structures: unstructured pruning zeros individual weights (requires sparse hardware); structured pruning removes entire channels/heads/layers (hardware-friendly) [ESTABLISHED]. Magnitude-based pruning removes smallest weights; lottery ticket hypothesis suggests sparse subnetworks can match dense performance when retrained [EMERGING]. Typical results: 50–90% sparsity with <1% accuracy loss for vision models [ESTABLISHED empirically].

### 5.3 Knowledge distillation

**Knowledge distillation** trains a small "student" model to mimic a large "teacher" model's outputs (soft probabilities) rather than hard labels [ESTABLISHED]. The teacher's soft targets carry dark knowledge—relative similarities between classes that convey more information than one-hot labels [ESTABLISHED]. Distillation loss combines hard-label cross-entropy with KL divergence to teacher's softened distribution:

$$\mathcal{L}_{distill} = \alpha \cdot \text{CE}(y, \text{student}(x)) + (1-\alpha) \cdot T^2 \cdot \text{KL}(\text{softmax}(z_T/T) \| \text{softmax}(z_S/T)),$$

where $T$ is temperature [ESTABLISHED]. Distillation enables 10–100× parameter reduction with minimal accuracy loss; essential for deploying large models on edge devices [ESTABLISHED]. Self-distillation (teacher = student at earlier checkpoint) and progressive distillation are variants [EMERGING].

## 6. Fine-Tuning and Transfer at Scale

### 6.1 Full fine-tuning

**Full fine-tuning** updates all parameters of a pretrained model on task-specific data. Most effective when data is abundant and domain differs significantly from pretraining [ESTABLISHED]. Risks: catastrophic forgetting (Chapter 020), overfitting on small datasets [ESTABLISHED].

### 6.2 Parameter-efficient fine-tuning (PEFT)

PEFT methods update only a small subset of parameters, keeping the pretrained model frozen [ESTABLISHED]:

- **Adapters:** small bottleneck modules inserted between layers; only adapter weights trained [ESTABLISHED].
- **LoRA (Low-Rank Adaptation):** decompose weight updates as low-rank matrices $\Delta W = BA$ where $B \in \mathbb{R}^{d \times r}$, $A \in \mathbb{R}^{r \times k}$, $r \ll \min(d,k)$; train only $A, B$ (typically <1% of parameters) [ESTABLISHED]. LoRA is now the standard for fine-tuning LLMs [ESTABLISHED].
- **Prefix tuning / prompt tuning:** learn continuous prompt embeddings prepended to input; extremely parameter-efficient but less expressive [ESTABLISHED].
- **BitFit:** fine-tune only bias terms [ESTABLISHED].

PEFT reduces memory (no need to store full gradient/optimizer state for frozen params), enables multi-task serving (one base model + many small adapters), and reduces catastrophic forgetting [ESTABLISHED].

### 6.3 Instruction tuning and RLHF

**Instruction tuning** fine-tunes pretrained models on instruction–response pairs to follow human instructions [ESTABLISHED]. **RLHF** (Reinforcement Learning from Human Feedback) further aligns models using reward models trained on human preferences and PPO optimization [ESTABLISHED]. These techniques transform base LLMs into helpful assistants; they are covered in depth in the generative AI chapters (CH031–CH045 range) [ESTABLISHED].

## 7. Training Stability and Debugging

Common training failures and diagnostics [ESTABLISHED]:

- **Loss NaN/Inf:** learning rate too high, mixed-precision overflow (fix: loss scaling or BF16), bad data (NaN inputs) [ESTABLISHED].
- **Loss plateau:** LR too low, dead ReLUs, vanishing gradients, bad initialization [ESTABLISHED].
- **Overfitting:** insufficient regularization, too much capacity, data leakage [ESTABLISHED].
- **Underfitting:** insufficient capacity, too much regularization, poor features [ESTABLISHED].
- **Slow convergence:** poor LR schedule, bad optimizer choice, data ordering issues [ESTABLISHED].

Diagnostic tools: gradient norm monitoring, activation histograms, LR range tests (find max stable LR), loss landscape visualization [ESTABLISHED].

## 8. Open Problems

- **Training efficiency:** reducing compute for a given model quality; better optimizers, curricula, and data selection [EMERGING].
- **Data quality at scale:** curating billions of tokens/images for pretraining; deduplication, quality filtering, and contamination detection [EMERGING].
- **Environmental cost:** large-scale training consumes significant energy; efficient architectures and smaller models are active research [EMERGING].
- **Reproducibility:** distributed training introduces nondeterminism; reproducible training at scale is hard [EMERGING].
- **Automated training:** AutoML for training hyperparameters, architectures, and data mixtures [EMERGING].

## 9. Worked Example: Sizing a Distributed Training Run

### 9.1 Memory arithmetic for a transformer

Consider training a decoder-only transformer with $P = 1\text{B}$ parameters, hidden dimension $d = 2048$, $L = 24$ layers, sequence length $s = 2048$, in mixed precision (BF16 compute, FP32 master weights) with AdamW [ESTABLISHED].

**Parameter and optimizer memory (ZeRO-3 sharded across $N$ GPUs):** per-GPU cost $\approx \frac{16P}{N}$ bytes for parameters+gradients+two optimizer moments in FP32 (16 bytes/param), plus $\frac{2P}{N}$ bytes for the BF16 working copy. For $N = 8$: $\approx 2{,}250$ MB — comfortably within an 80 GB H100 [ESTABLISHED as arithmetic].

**Activation memory** dominates and scales with batch × sequence × layers. Roughly $A \approx B \cdot s \cdot d \cdot L \cdot c$ bytes where $c \approx 10$–$34$ accounts for attention matrices and stored intermediates. For $B = 4$ sequences/GPU, $s = 2048$, $d = 2048$, $L = 24$: $A \approx 4 \times 2048 \times 2048 \times 24 \times 16 \text{ bytes} \approx 6.4$ GB in BF16 before attention overhead [ESTABLISHED order-of-magnitude]. Gradient checkpointing reduces this to storing $\sqrt{L} \approx 5$ checkpoint boundaries, cutting activation memory roughly in half at ~30% recompute cost [ESTABLISHED].

**Throughput estimate.** A 1B-parameter model at batch 4×2048 tokens performs $\approx 6 P \cdot B s$ FLOPs per step (forward $2P$, backward $4P$): $6 \times 10^9 \times 8192 \approx 4.9 \times 10^{14}$ FLOPs. An H100 sustains ~$\sim 500$ TFLOPS BF16 at ~50% MFU, so per-GPU step time $\approx 1$ second; 8 GPUs data-parallel give effective batch 32 sequences. Scaling law practice targets ~3–6 tokens/parameter: 1B params → 3–6B tokens → at ~262K tokens/step this is ~12–24K steps, i.e., hours to a day on 8 GPUs [EMERGING as typical regime; numbers illustrative].

### 9.2 Choosing a parallelism strategy

The decision tree in practice [ESTABLISHED]: if the model fits in one GPU with activations, use data parallelism alone (simplest, best scaling). If parameters alone exceed memory, shard them (FSDP/ZeRO-3). If a single layer exceeds memory, tensor-parallelize within a node. For models >~10B parameters, combine: tensor parallelism within NVLink nodes, pipeline parallelism across nodes, data parallelism across remaining replicas (the "3D" layout of Megatron-LM/DeepSpeed) [ESTABLISHED]. Communication-aware placement matters: tensor parallelism needs high bandwidth (NVLink), so it stays intra-node; pipeline and data parallelism tolerate slower inter-node links [ESTABLISHED].

## 10. A Decision Framework for Fine-Tuning Strategy

### 10.1 When to fine-tune, when to prompt

Empirical guidance [EMERGING/ESTABLISHED]:

| Condition | Recommended approach |
|---|---|
| Task format differs sharply from pretraining (rare output schema, strict constraints) | Full or PEFT fine-tuning |
| Small labeled dataset (<1K examples) | PEFT (LoRA) + frozen base; prompting alone underfits |
| Need many task variants at scale | PEFT adapters — one base model, many small heads |
| Latency/cost-critical serving | Distilled small model (Section 5.3) |
| Task is knowledge-augmented QA | RAG over frozen model (Chapter 034) |
| Alignment/behavior shaping | Instruction tuning or RLHF/DPO |

### 10.2 PEFT selection

LoRA rank $r$ controls capacity: $r = 8$–$32$ suffices for style/task adaptation; complex reasoning benefits from $r = 64$–$256$ or full fine-tuning [EMERGING]. LoRA target modules matter: applying to all linear projections (q, k, v, o, gate, up, down) outperforms attention-only; QLoRA (4-bit base + LoRA) reduces memory ~4× with minor quality loss [ESTABLISHED]. For multilingual or domain adaptation, full fine-tuning of the top layers plus LoRA on lower layers is a common hybrid [EMERGING].

### 10.3 Fine-tuning failure modes

- **Catastrophic forgetting:** full fine-tuning on narrow data erodes general capabilities; mitigated by replay data, lower LR, fewer epochs, or PEFT [ESTABLISHED].
- **Overfitting small data:** with <1K examples, more than 1–3 epochs typically degrades; early stopping on validation is essential [ESTABLISHED].
- **Instruction dilution:** mixing many tasks in one fine-tune can regress individual tasks; per-task adapters or careful data mixing ratios are preferred [EMERGING].
- **Evaluation contamination:** fine-tuning on test-adjacent data inflates benchmarks; maintain strict data hygiene (Chapter 022) [ESTABLISHED].

## 11. Cost, Energy, and Sustainability of Training

### 12.1 The compute-cost equation

Training cost scales as $\text{Cost} \propto 6 \cdot P \cdot D \cdot \text{(hardware efficiency)}^{-1}$ where $P$ is parameter count and $D$ is tokens processed (Chinchilla-optimal $D \approx 20P$) [ESTABLISHED]. A 175B-parameter model trained on 300B tokens requires ~$\sim 3.6 \times 10^{23}$ FLOPs—months on thousands of GPUs [ESTABLISHED]. At ~$2$/GPU-hour, that's millions of dollars; at ~700W per GPU, megawatt-hours of energy [ESTABLISHED].

### 12.2 Efficiency levers

- **Algorithmic:** better data quality (fewer tokens needed), curriculum learning (easy→hard), early stopping, and distillation (train small model from large teacher's outputs) [ESTABLISHED].
- **Systems:** mixed precision (1.5–3× speedup), FlashAttention (2–4× on long sequences), gradient checkpointing (memory for ~30% compute tradeoff), and optimized kernels (Fused AdamW, fused SwiGLU) [ESTABLISHED].
- **Hardware:** newer GPUs (H100 vs. A100) deliver ~2–3× better FLOPs/watt; TPUs and custom ASICs improve further [ESTABLISHED].
- **Model design:** sparse/MoE architectures activate fewer parameters per token; smaller models with better data often match larger models trained on more data (the Chinchilla vs. GPT-3 scaling debate) [EMERGING/CONTESTED].

### 12.3 The sustainability question

Training a single large model emits CO₂ comparable to several cars' annual output; inference at scale may exceed training emissions over the model's lifetime [ESTABLISHED]. Mitigations: renewable-powered data centers, smaller models for most tasks (the "bitter lesson" doesn't require frontier scale for every application), quantization for deployment efficiency, and carbon-aware scheduling (train when grid is cleanest) [ESTABLISHED/EMERGING]. The deeper question—whether capability gains justify compute costs—is a societal, not technical, debate [CONTESTED].

### 12.4 Budgeting for research vs. production

A practical framework [ESTABLISHED]: research exploration uses small models + short runs to test hypotheses (cheap iteration beats large-scale guessing); production training commits to full runs only after scaling laws predict the target quality; distillation or fine-tuning of open models often beats training from scratch for domain-specific tasks. The organizations that waste the most compute are those that scale prematurely—running 1000-GPU jobs to discover what a 10-GPU experiment would have revealed [ESTABLISHED as observed pattern].

## 12. Checkpointing, Fault Tolerance, and Experiment Management

### 13.1 The failure reality of large training runs

Training runs on hundreds of GPUs for weeks face inevitable failures: hardware faults (GPU memory errors, NVLink failures), network partitions, spot-instance preemption, and software bugs [ESTABLISHED]. Mean time between failures on large clusters is measured in hours; a 30-day run on 1000 GPUs has near-certain interruption [ESTABLISHED]. Fault tolerance is therefore a first-class engineering requirement, not an afterthought [ESTABLISHED].

### 13.2 Checkpointing strategies

- **Periodic checkpoints:** save model weights + optimizer state + RNG state + step count every $N$ steps (typically every 1000–10000 steps or ~30 minutes) [ESTABLISHED]. Storage cost: a 175B model's full state is ~2TB per checkpoint (params + Adam moments + grads in FP32); rotation keeps last $k$ checkpoints [ESTABLISHED].
- **Async checkpointing:** write checkpoints to storage in background while training continues; blocking saves stall GPUs—async saves hide I/O latency [ESTABLISHED].
- **Incremental/differential checkpoints:** save only changed parameters (LoRA fine-tuning changes <1% of weights); full checkpoints periodically for safety [EMERGING].
- **Fault-tolerant training:** detect failures via heartbeat monitoring, automatically restart from latest checkpoint, and resume with minimal lost work [ESTABLISHED]. Systems like Megatron-LM, DeepSpeed, and torch.distributed.elastic implement this [ESTABLISHED].

### 13.3 Spot instances and preemption

Cloud spot/preemptible instances cost 50–90% less than on-demand but can be terminated with 30–120 seconds notice [ESTABLISHED]. Training on spot requires aggressive checkpointing (every ~5–15 minutes) and fast restart; the economics often favor spot despite interruptions for fault-tolerant workloads [ESTABLISHED]. Reserved instances or savings plans trade cost for reliability—appropriate for deadline-critical training [ESTABLISHED].

### 13.4 Experiment tracking and reproducibility

Every training run should log: hyperparameters, code version (git SHA), data version (dataset hash), hardware configuration, and metrics over time [ESTABLISHED]. Tools: MLflow, Weights & Biases, TensorBoard, Sacred [ESTABLISHED]. Reproducibility requires fixing random seeds, deterministic algorithms where possible (sacrifices some speed), and documenting hardware-specific behaviors (different GPU architectures produce slightly different results) [ESTABLISHED]. Distributed training adds nondeterminism from asynchronous gradient aggregation—exact reproduction may be impossible, requiring tolerance-based comparison [EMERGING].

## 13. Conclusion / Synthesis

Training neural networks at scale is a systems engineering discipline: distributed parallelism makes large models feasible, mixed precision and gradient checkpointing make them memory-efficient, and compression techniques make them deployable. The optimizer and learning-rate schedule remain the most impactful hyperparameters; the infrastructure determines whether research ideas can be tested at all. As models grow, training efficiency—not just final accuracy—becomes a first-class research objective.

## Cross-References

- Chapter 016 (Foundations of ML and SLT; AIIS-04-016) — generalization and optimization theory.
- Chapter 023 (NN Foundations; AIIS-05-023) — backpropagation, activations, and basic optimization.
- Chapter 024 (NN Architectures; AIIS-05-024) — the architectures being trained here.
- Chapter 026 (Representation Learning; AIIS-05-026) — what pretrained models learn and how it's transferred.
- Chapter 027 (Advanced Architectures; AIIS-05-027) — MoE, sparse models, and scaling laws.
- Chapter 022 (ML Engineering; AIIS-04-022) — MLOps, deployment, and lifecycle management.
- Division 20 (AI Infrastructure; AIIS-20-*) — GPU clusters, serving infrastructure, and cost optimization.

## References / Further Reading

- Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press.
- Kingma, D. P., & Ba, J. (2015). "Adam: A method for stochastic optimization." *ICLR*.
- Goyal, P., et al. (2017). "Accurate, large minibatch SGD: Training ImageNet in 1 hour." *arXiv:1706.02677*.
- You, Y., et al. (2017). "Large batch training of convolutional networks." *arXiv:1708.03888*. (LARS)
- You, Y., Gitman, I., & Ginsburg, B. (2020). "Large batch optimization for deep learning: Training BERT in 76 minutes." *ICLR*. (LAMB)
- Micikevicius, P., et al. (2018). "Mixed precision training." *ICLR*.
- Narang, S., et al. (2018). "Mixed precision training with loss scaling." (Google technical report)
- Chen, T., et al. (2016). "Training deep nets with sublinear memory cost." *NeurIPS*. (gradient checkpointing)
- Huang, Y., et al. (2019). "GPipe: Efficient training of giant neural networks using pipeline parallelism." *NeurIPS*.
- Narayanan, D., et al. (2019). "PipeDream: Generalized pipeline parallelism for DNN training." *SOSP*.
- Shoeybi, M., et al. (2019). "Megatron-LM: Training multi-billion parameter language models using model parallelism." *arXiv:1909.08053*.
- Rajbhandari, S., et al. (2020). "ZeRO: Memory optimizations toward training trillion parameter models." *SC20*. (DeepSpeed)
- Korthikanti, V., et al. (2023). "Reducing activation recomputation in large transformer models." (Megatron activation checkpointing)
- Hinton, G., Vinyals, O., & Dean, J. (2015). "Distilling the knowledge in a neural network." *NeurIPS workshop*.
- Jacob, B., et al. (2018). "Quantization and training of neural networks for efficient integer-arithmetic-only inference." *CVPR*.
- Han, S., Pool, J., Tran, J., & Dally, W. (2015). "Learning both weights and connections for efficient neural networks." *NeurIPS*.
- Frankle, J., & Carbin, M. (2019). "The lottery ticket hypothesis: Finding sparse, trainable neural networks." *ICLR*.
- Hu, E. J., et al. (2022). "LoRA: Low-rank adaptation of large language models." *ICLR*.
- Houlsby, N., et al. (2019). "Parameter-efficient transfer learning for NLP." *ICML*. (Adapters)
- Ouyang, L., et al. (2022). "Training language models to follow instructions with human feedback." *NeurIPS*. (InstructGPT/RLHF)
- Strubell, E., Ganesh, A., & McCallum, A. (2019). "Energy and policy considerations for deep learning in NLP." *ACL*.

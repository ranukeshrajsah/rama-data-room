---
id: transformer-training
title: "Transformer Training: Optimization, Stability, and Scaling Practices"
domain: generative_ai
subdomain: training
abstract: "A detailed treatise on transformer training: optimization dynamics, learning rate schedules, stability techniques (warmup, gradient clipping, normalization), distributed training, and scaling practices for large models."
keywords: ["transformer training", "optimization", "learning rate schedule", "warmup", "gradient clipping", "distributed training", "mixed precision", "scaling"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Vaswani, A. et al. (2017). Attention is all you need. NeurIPS 2017."
  - "Brown, T. et al. (2020). Language models are few-shot learners. NeurIPS 2020."
  - "Kaplan, J. et al. (2020). Scaling laws for neural language models. arXiv:2001.08361."
evidence_class: widely_accepted_practice
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/05_transformer_training.md
document_type: document
last_reviewed: 2026-11-25
---

# Transformer Training

## Training pipeline overview

Training a transformer LLM involves:

1. **Data preparation**: tokenize corpus, create training sequences.
2. **Model initialization**: initialize weights carefully.
3. **Optimization**: Adam/AdamW with learning rate schedule.
4. **Stability techniques**: warmup, gradient clipping, normalization.
5. **Distributed training**: parallelize across GPUs/nodes.
6. **Monitoring**: track loss, gradients, throughput.

## Optimization

### Optimizer choice

- **AdamW**: standard for transformers — Adam with decoupled weight decay.
- **Learning rate**: typically 1e-4 to 6e-4 for pretraining.
- **Betas**: `β1 = 0.9, β2 = 0.95` (common for LLMs).
- **Weight decay**: 0.1 typical.

### Learning rate schedule

**Warmup + cosine decay** is standard:

```
η_t = η_max · t/warmup_steps                    (t < warmup)
η_t = η_min + 0.5(η_max - η_min)(1 + cos(π(t-warmup)/(T-warmup)))
```

- **Warmup** (1-3% of training): linear increase prevents early instability.
- **Cosine decay**: smooth decrease to near-zero.

### Batch size

- **Global batch size**: 512-4M tokens typical for LLMs.
- **Larger batches**: more stable gradients, better hardware utilization.
- **Scaling rule**: when scaling batch by k, scale LR by √k (for SGD) or keep same (for Adam).

## Stability techniques

### Gradient clipping

Prevent exploding gradients:

```
if ||∇L|| > threshold:
    ∇L ← ∇L · threshold/||∇L||
```

Typical threshold: 1.0. Critical for transformer training.

### Initialization

- **Xavier/Glorot**: `W ~ U(-√(6/(n_in+n_out)), √(6/(n_in+n_out)))`.
- **Normal init**: `W ~ N(0, 0.02)` for embeddings.
- **LayerNorm**: initialize gain to 1, bias to 0.

### Normalization

- **LayerNorm** (transformers): normalize per-token across features.
- **RMSNorm**: simplified LayerNorm, no mean subtraction — used in LLaMA.
- **Pre-norm vs. post-norm**: pre-norm (normalize before attention/FFN) more stable for deep networks.

### Residual connections

```
x_{l+1} = x_l + F(x_l)
```

Enable gradient flow through deep networks. Critical for 100+ layer models.

## Distributed training

### Data parallelism

Split batch across GPUs, each computes gradients, average:

- **DDP** (Distributed Data Parallel): standard PyTorch approach.
- **All-reduce**: synchronize gradients across GPUs.

### Model parallelism

Split model across GPUs:

- **Tensor parallelism**: split individual layers (attention heads, FFN).
- **Pipeline parallelism**: split layers across GPUs, micro-batches for pipelining.
- **Expert parallelism**: for mixture-of-experts models.

### Mixed precision training

Use 16-bit (FP16/BF16) for compute, 32-bit for accumulation:

- **Speed**: ~2x faster on modern GPUs.
- **Memory**: half memory usage.
- **Stability**: loss scaling (FP16) or no scaling needed (BF16).

**BF16 preferred**: same exponent range as FP32, no loss scaling needed.

### ZeRO optimization

Reduce memory by partitioning optimizer states, gradients, parameters across GPUs:

- **ZeRO-1**: partition optimizer states.
- **ZeRO-2**: partition gradients.
- **ZeRO-3**: partition parameters.

Enables training larger models on same hardware.

## Scaling practices

### Model size

- **Parameters**: billions to trillions.
- **Layers**: 12-100+ layers.
- **Hidden size**: 768-20k dimensions.

### Data size

- **Tokens**: trillions of tokens for pretraining.
- **Quality**: filter low-quality text, deduplicate.
- **Diversity**: mix domains (web, books, code, papers).

### Compute

- **FLOPs**: `6 × N × D` for training (N = params, D = tokens).
- **GPU hours**: thousands to millions.

### Scaling laws

Follow power laws — loss decreases predictably with scale. See companion scaling treatise.

## Monitoring and debugging

### Metrics to track

- **Training loss**: should decrease smoothly.
- **Validation loss**: monitor for overfitting.
- **Gradient norms**: should be stable, not exploding.
- **Learning rate**: verify schedule.
- **Throughput**: tokens/sec, GPU utilization.

### Common issues

- **Loss spikes**: reduce LR, check data quality.
- **Divergence**: increase warmup, reduce LR, check initialization.
- **Slow convergence**: increase LR, check batch size, verify architecture.
- **OOM**: reduce batch size, use gradient checkpointing, ZeRO.

### Checkpointing

Save model periodically:
- **Resume training**: continue from checkpoint.
- **Evaluation**: test intermediate models.
- **Fault tolerance**: recover from crashes.

## Frameworks

- **PyTorch**: most popular, flexible.
- **JAX/Flax**: functional, good for research.
- **TensorFlow**: production deployments.
- **Megatron-LM**: NVIDIA's transformer training framework.
- **DeepSpeed**: Microsoft, distributed training optimizations.
- **FSDP**: PyTorch Fully Sharded Data Parallel.

## Modern practices

### Long context training

Train on longer sequences (8k-128k tokens) — enables long-context capabilities. See companion long-context treatise.

### Curriculum learning

Start with shorter sequences, gradually increase length.

### Data quality filtering

- **Deduplication**: remove duplicate documents.
- **Quality filtering**: remove low-quality text (boilerplate, spam).
- **Domain mixing**: balance web text, books, code, papers.

### Evaluation during training

Periodic evaluation on benchmarks to monitor progress.

## References within the treatise

Vaswani et al. (2017); Brown et al. (2020); Kaplan et al. (2020); Shoeybi et al. (2019) Megatron; Rajbhandari et al. (2020) ZeRO; Narayanan et al. (2021) efficient large-scale training.

---

## Optimization fundamentals for transformers

### Adam and its variants

Transformers are almost always trained with Adam (Kingma & Ba, 2015) or AdamW (Loshchilov & Hutter, 2019). Adam maintains first and second moment estimates:

```
m_t = β1 m_{t-1} + (1-β1) g_t
v_t = β2 v_{t-1} + (1-β2) g_t²
m̂_t = m_t / (1-β1^t),  v̂_t = v_t / (1-β2^t)
θ_t = θ_{t-1} - η · m̂_t / (√v̂_t + ε)
```

Standard hyperparameters: `β1 = 0.9`, `β2 = 0.95` (transformers prefer 0.95 over the original 0.999 for faster adaptation), `ε = 1e-8`. AdamW decouples weight decay from the adaptive gradient — applying `λ·θ` decay directly rather than through the gradient — which matters because L2-regularization-via-gradient interacts badly with Adam's per-parameter scaling.

### Why transformers are optimization-sensitive

- **Loss landscape sharpness**: transformer loss surfaces have many sharp minima; large batch + high LR finds flatter minima that generalize better (the "flat minima" hypothesis).
- **Gradient noise**: attention softmax can produce near-zero gradients for masked positions; RMSNorm/LayerNorm placement determines whether gradients flow cleanly through depth.
- **Warmup necessity**: at initialization, gradients are large and misaligned; a linear warmup over ~1–2% of steps prevents early divergence. Skipping warmup is the most common cause of NaN loss in transformer training.

## Learning rate schedules in practice

The canonical schedule: linear warmup to peak `η_max`, then cosine decay to `η_min ≈ 0.1·η_max` over the full run. Variants:

- **WSD (Warmup-Stable-Decay)**: warmup → constant → short decay; enables checkpoint reuse and mid-run LR changes (used by some open models).
- **Inverse sqrt**: `η_t = η_max / sqrt(t)` — classic for transformers before cosine became standard.
- **1Cycle / super-convergence**: very high peak LR with one cycle; works for small models, risky at scale.

Peak LR heuristic: `η_max ≈ 6e-4 · sqrt(batch_tokens / 3e5)`-ish scaling; empirical rules vary, so grid search on a small proxy model is standard practice.

## Stability: the NaN problem

Transformers occasionally diverge mid-training — loss spikes to NaN and never recovers. Causes and fixes:

| Cause | Fix |
|---|---|
| Large LR + bad batch | Lower peak LR, increase warmup |
| bf16 overflow | Use fp32 master weights + bf16 compute (mixed precision) |
| Attention logit explosion | Scale by `1/√d_k`, clamp logits, use QK-norm |
| Bad data batch | Filter corpus, clip sequence length, deduplicate |
| Optimizer state corruption | Skip bad steps, reload last checkpoint |

**bf16 vs fp16**: bf16 has the same exponent range as fp32 (no overflow) but less mantissa precision; fp16 has more mantissa but overflows at ~65k. Modern training uses bf16 compute with fp32 master weights and loss scaling only where needed.

## Distributed training math

### Data parallelism

Split batch across `N` devices; each computes gradients on its shard; all-reduce sums them. Communication cost per step ≈ `2 · |θ| · bytes` (ring all-reduce). For a 7B model in bf16, that's ~28GB of gradient traffic per step — why interconnect bandwidth (NVLink/InfiniBand) dominates scaling efficiency.

### ZeRO (Zero Redundancy Optimizer)

ZeRO partitions optimizer states, gradients, and parameters across data-parallel ranks:

- **ZeRO-1**: partition optimizer states (Adam's `m`, `v`) — saves ~2/3 of memory vs. naive replication.
- **ZeRO-2**: also partition gradients — saves another ~1/3 during backward.
- **ZeRO-3**: also partition parameters — each rank holds `1/N` of weights, gathering on demand; enables training models larger than single-GPU memory.

Combined with activation checkpointing (recompute activations during backward instead of storing), ZeRO-3 + checkpointing trains models ~10× larger than naive data parallelism on the same hardware.

### Pipeline and tensor parallelism

- **Pipeline parallelism**: split layers across devices; micro-batches flow through stages; bubble fraction ≈ `(p-1)/(p+m-1)` for `p` stages and `m` micro-batches.
- **Tensor parallelism**: split individual matrices (attention heads, MLP columns) across devices within a layer; requires all-reduce every layer — expensive but necessary for layers too large for one device.

## Throughput accounting

Training throughput is measured in **tokens/second** or **Model FLOPs Utilization (MFU)**:

```
MFU = observed_FLOPs / peak_FLOPs
```

For a dense transformer, `FLOPs_per_token ≈ 6N` (forward `2N` + backward `4N`). A 7B model at 50% MFU on 512 H100s (~989 TFLOP/s bf16 peak each): `0.5 · 512 · 989e12 / (6 · 7e9) ≈ 6.0e6` tokens/s ≈ 500B tokens/day. Real runs achieve 30–50% MFU; >60% is exceptional.

## Exercises

1. Derive the `6N` FLOPs-per-token approximation for a transformer (count multiply-accumulates in forward and backward).
2. Compute ZeRO-1 memory savings for a 13B model trained with Adam in mixed precision (fp32 master + bf16 grads + fp32 optimizer states).
3. Explain why warmup prevents early divergence — what specifically goes wrong at step 0 without it?
4. Estimate wall-clock time for 1T tokens on 1024 accelerators at 40% MFU; compare to the Chinchilla-optimal token count for a 70B model.

## Further reading

Kingma & Ba (2015) Adam; Loshchilov & Hutter (2019) AdamW; Shoeybi et al. (2019) Megatron-LM; Rajbhandari et al. (2020) ZeRO; Narayanan et al. (2021) efficient large-scale training; Korthikanti et al. (2023) activation checkpointing.

## Monitoring and debugging in depth

A healthy transformer run shows: smoothly decreasing train loss, stable gradient norm (typically 0.1–1.0 after warmup), no NaN/Inf, and slowly improving downstream probe metrics. Warning signs:

- **Loss plateau**: LR too low, batch too small, or data exhausted of signal.
- **Loss spike then recovery**: usually a bad batch; investigate data quality, not architecture.
- **Gradient norm explosion**: LR too high or attention instability; reduce peak LR or add QK-norm.
- **Loss divergence (NaN)**: bf16 overflow, bad data, or optimizer corruption; roll back to last good checkpoint.

### Checkpointing strategy

Save checkpoints every ~500–1000 steps (or fixed wall-clock interval) with: model weights, optimizer state, LR scheduler state, RNG state, and step counter. For long runs, save to distributed storage and keep the last N checkpoints. Never skip optimizer state — resuming without it loses the adaptive learning rate history and destabilizes training.

## Data pipeline considerations

Training throughput is bounded by data loading as much as compute:

- **Pre-tokenized data**: store token IDs (uint16/uint32) not raw text; decode once during preprocessing.
- **Streaming vs. shuffled**: large corpora use streaming with per-worker shuffling; small corpora fit in memory.
- **Sequence packing**: concatenate documents to fill fixed-length sequences; mask attention across document boundaries to prevent leakage.
- **Mixture ratios**: domain proportions (web, code, books, papers) act as hyperparameters; ablate on proxy models.

## Modern training practices (2024+)

- **Long-context training**: extend context window via continued pretraining on longer sequences, often with position interpolation or NTK-aware scaling.
- **Curriculum learning**: order data by difficulty (short→long, simple→complex) — marginal gains but sometimes stabilizes early training.
- **Data quality filtering**: deduplication (exact + fuzzy), perplexity-based filtering (remove too-easy boilerplate and too-hard garbage), and classifier-based quality scoring.
- **Evaluation during training**: periodic few-shot evals on held-out benchmarks catch regressions early; store eval results alongside checkpoints.

## Exercises (continued)

5. Implement a cosine LR schedule with warmup in pseudocode and plot the LR vs. step for a 10k-step run.
6. Explain why activation checkpointing trades compute for memory and when it's worth the ~30% slowdown.
7. Design a monitoring dashboard for a 1000-GPU training run — what metrics, what alerts, what granularity?

## Closing synthesis

Transformer training is a systems problem wrapped in an optimization problem wrapped in a data problem. The math (Adam, LR schedules, attention) is well-understood; the engineering (distributed parallelism, mixed precision, checkpointing, monitoring) is where most failures occur. Success requires treating all three layers as first-class concerns.

## Worked example: sizing a training run

Goal: train a 13B dense model on 260B tokens (Chinchilla-optimal ~20 tok/param).

- **Compute**: `C = 6ND = 6 × 13e9 × 260e9 ≈ 2.0e22` FLOPs.
- **Hardware**: 512 accelerators at ~400 TFLOP/s sustained bf16 each → `2.05e17` FLOP/s aggregate.
- **MFU 40%** → effective `8.2e16` FLOP/s → `2.0e22 / 8.2e16 ≈ 2.4e5 s ≈ 68 hours`.
- **Memory**: weights fp32 master 52GB + bf16 grads 26GB + Adam m,v fp32 104GB ≈ 182GB optimizer state alone — requires ZeRO-3 across ≥8 GPUs or offloading.
- **Batch**: target ~4M tokens/step → ~65k steps total; warmup ~1k steps; cosine decay over remaining 64k.

This back-of-envelope is what every training proposal starts with; the gap between estimate and reality is where MFU optimization, data pipeline tuning, and stability fixes live.

## Common pitfalls checklist

- Not warming up LR (divergence in first 100 steps)
- Wrong β2 for transformers (0.999 too slow; use 0.95)
- Weight decay applied inside Adam gradient instead of decoupled (AdamW)
- bf16 without fp32 master weights (precision loss accumulates)
- Attention without `1/√d_k` scaling (softmax saturation)
- Missing document-boundary masks in packed sequences (cross-doc leakage)
- Checkpointing without optimizer state (unstable resume)
- Evaluating on training-domain data only (overfit illusion)

## Exercises (final set)

8. Compute the gradient all-reduce traffic per step for a 70B model in bf16 across 256 GPUs; compare to NVLink bandwidth and explain why it matters.
9. Design a ZeRO-3 + activation-checkpointing config for a model that doesn't fit on one GPU; justify each choice.
10. Given a loss spike at step 40k, list the diagnostic steps in order and the most likely causes ranked by prior probability.

## Appendix: Optimizer Math and Loss Formulations

### Optimizer details

**Adam** maintains per-parameter first and second moment estimates:

m_t = β₁ m_{t−1} + (1 − β₁) g_t
v_t = β₂ v_{t−1} + (1 − β₂) g_t²
m̂_t = m_t / (1 − β₁^t),  v̂_t = v_t / (1 − β₂^t)
θ_t = θ_{t−1} − η · m̂_t / (√v̂_t + ε)

Typical settings: β₁ = 0.9, β₂ = 0.95–0.999, ε = 1e-8, η ≈ 1e-4–3e-4 for pretraining. The bias-correction terms m̂, v̂ matter most in the first few hundred steps; skipping them makes early updates ~10× too large.

**AdamW** decouples weight decay from the adaptive gradient:

θ_t = θ_{t−1} − η (m̂_t / (√v̂_t + ε)) − η λ θ_{t−1}

The weight-decay term is applied directly to the parameters rather than being folded into the gradient as in L2 regularization. This matters because L2-in-gradient gets rescaled by the adaptive second moment — parameters with large gradients effectively receive less regularization. AdamW applies uniform decay regardless of gradient magnitude, which behaves more like true L2 and is standard for transformer pretraining.

### Loss formulations

- **Language-modeling CE loss**: L = −(1/N) Σ_i log p_θ(x_i | x_{<i}) over all non-padded target tokens.
- **Label smoothing** (Szegedy et al., 2016): L_ls = (1−ε)·CE + ε·(−(1/V)Σ log p(y)) — used sparingly in LLM pretraining because it caps achievable confidence, but common in fine-tuning.
- **Load-balancing loss** for MoE models adds an auxiliary term penalizing uneven expert utilization (see Switch Transformer, Fedus et al., 2021).
- **Gradient clipping**: g ← g · min(1, C/‖g‖) with C ≈ 1.0; without it, a single bad batch can produce a spike that Adam's v̂ takes thousands of steps to forget.

### Numerical-stability checklist

- Compute softmax as exp(x − max(x)) to avoid overflow.
- Keep LayerNorm/RMSNorm in fp32 even when matmuls run in bf16.
- Accumulate gradients and loss in fp32 under mixed precision.
- Watch for bf16 range issues: bf16 has fp32's exponent range but only 8 mantissa bits; fp16 overflows above ~65k, which is why fp16 needs loss scaling.

## Architecture Reference Table

| Component | Typical choice | Alternative | Notes |
|---|---|---|---|
| Attention | Multi-head softmax | MQA/GQA, sliding window | GQA shares KV heads across query groups |
| Position | RoPE | ALiBi, learned abs | RoPE extrapolates poorly past trained length |
| FFN | SwiGLU gated | GeGLU, standard ReLU | SwiGLU standard in modern LLMs |
| Norm | RMSNorm | LayerNorm, pre/post | Pre-norm stabilizes deep stacks |
| Embedding | Tied input/output | Untied | Tying saves ~vocab×d parameters |
| Precision | bf16 mixed | fp16+scaling, fp8 | bf16 avoids fp16 overflow |

## Failure Modes During Training

- **Loss divergence**: usually bad data, too-large LR, or missing warmup; fix by rolling back to last stable checkpoint.
- **Silent divergence**: loss looks fine but eval degrades — check for NaN in bf16 accumulators or a corrupted data shard.
- **Attention entropy collapse**: some heads become near-uniform or near-one-hot; monitor per-head entropy periodically.
- **Checkpoint/resume drift**: optimizer state (Adam moments) must be saved; resuming with fresh moments causes a temporary loss bump.
- **Throughput illusion**: MFU (model FLOPs utilization) below ~40% usually means communication or dataloader-bound, not compute-bound.

## Further Exercises

11. Derive AdamW's effective per-parameter decay and explain why it differs from Adam+L2 when v̂ varies across parameters.
12. For a 7B-parameter model trained with global batch 4M tokens, compute tokens/step and estimate steps needed for 1T tokens; then estimate wall-clock time at 50% MFU on a 1,000-GPU cluster assuming ~300 TFLOPS bf16 per GPU.
13. Implement gradient clipping and show its effect on a synthetic loss spike.

## Further Reading

- Kingma, D. P., & Ba, J. (2015). Adam: A method for stochastic optimization. *ICLR*.
- Loshchilov, I., & Hutter, F. (2019). Decoupled weight decay regularization. *ICLR* (AdamW).
- Dettmers, T., et al. (2022). 8-bit optimizers via block-wise quantization. *NeurIPS*.
- Shoeybi, M., et al. (2020). Megatron-LM: Training multi-billion parameter language models using model parallelism. *arXiv:1909.08053*.
- Fedus, W., et al. (2021). Switch Transformers: Scaling to trillion parameter models with simple and efficient sparsity. *JMLR*.
- Micikevicius, P., et al. (2018). Mixed precision training. *ICLR*.

## Advanced topics

### Sparse models (Mixture of Experts)

MoE replaces dense FFN layers with `E` expert networks and a router that selects top-`k` experts per token:

```
y = Σ_{i∈top-k} gate_i(x) · Expert_i(x)
```

Training challenges: load balancing (avoid routing collapse where one expert gets all tokens), expert parallelism (distribute experts across GPUs), and communication overhead. MoE enables larger total parameters with constant per-token compute — e.g., Mixtral 8×7B activates only ~13B params per token.

### Long-context training

Extending context beyond pretraining length requires:
- **Position interpolation**: scale position indices to fit longer sequences.
- **NTK-aware scaling**: adjust rotary embedding frequencies for longer contexts.
- **Continued pretraining**: fine-tune on longer sequences with adjusted LR.
- **Sparse/linear attention**: architectures with sub-qu quadratic complexity for very long contexts.

### Data quality at scale

Modern corpora (FineWeb, Dolma, RedPajama) apply aggressive filtering:
- **Deduplication**: exact + fuzzy (MinHash) to remove near-duplicates.
- **Quality scoring**: classifier trained on human-labeled quality examples.
- **Perplexity filtering**: remove documents too easy (boilerplate) or too hard (garbage) under reference LM.
- **Safety filtering**: remove CSAM, extreme toxicity, PII where required.

### Evaluation during training

Periodic evals on held-out benchmarks catch regressions early:
- **Loss**: train/val split on held-out data.
- **Downstream**: few-shot accuracy on MMLU, HumanEval, GSM8K subsets.
- **Probes**: linear probes on intermediate checkpoints to measure capability emergence.

Store eval results alongside checkpoints for post-hoc analysis.

## Frameworks and tools

- **PyTorch + FSDP**: flexible, widely used; FSDP implements ZeRO-3.
- **Megatron-LM**: NVIDIA's framework for large-scale transformer training; tensor/pipeline parallelism built-in.
- **DeepSpeed**: Microsoft library; ZeRO, pipeline parallelism, mixed precision.
- **JAX + T5X**: Google's stack; used for T5/PaLM training.
- **LitGPT / nanogpt**: educational minimal implementations for learning.

Choose based on: model size, hardware, team expertise, and need for custom modifications.

## Exercises (final set)

11. Implement a minimal MoE layer: router, experts, top-k selection, load balancing loss.
12. Compare FSDP vs. DeepSpeed ZeRO-3 for a 30B model on 8 GPUs: memory, speed, complexity.
13. Design a long-context training recipe: position method, data mixture, eval strategy.
14. Given a training run that achieves 35% MFU, identify three optimizations to reach 45%+.

## Numerical stability and precision

### Mixed precision training

Modern transformer training uses **bf16** (brain float 16) for forward/backward compute with **fp32 master weights**:

- **bf16**: 8-bit exponent (same range as fp32), 7-bit mantissa — no overflow, ~2× faster than fp32.
- **fp16**: 5-bit exponent, 10-bit mantissa — more precision but overflows at ~65k; requires loss scaling.
- **fp32 master**: weights stored in fp32, cast to bf16 for compute, gradients cast back and accumulated in fp32.

The pattern: `w_fp32 → cast bf16 → forward/backward → grad_bf16 → cast fp32 → accumulate → update w_fp32`.

### Loss scaling (fp16 only)

For fp16 training, multiply loss by a scale factor `S` (e.g., 2^10) before backward, then divide gradients by `S`. If gradients underflow to zero, increase `S`; if overflow to inf, decrease `S`. bf16 doesn't need this — its exponent range matches fp32.

### Gradient clipping

Clip gradient norm to max `g_max` (typically 1.0):

```
g ← g · min(1, g_max / ||g||)
```

Prevents individual batches from causing catastrophic updates. Applied after all-reduce, before optimizer step.

## Batch size and learning rate interaction

Large-batch training is essential for throughput but requires LR scaling:

- **Linear scaling rule**: `η ∝ batch_size` — for small batches.
- **Square-root scaling**: `η ∝ √batch_size` — more conservative, works for large batches.
- **Warmup + decay**: regardless of scaling rule, warmup prevents early divergence.

Empirical finding: there's an optimal batch size beyond which more data per step doesn't help — typically ~1M tokens for LLMs. Beyond that, increase LR or steps instead.

## Data ordering and curriculum

While uniform shuffling is standard, curriculum strategies show promise:

- **Easy→hard**: sort by perplexity or length; helps small models, marginal at scale.
- **Domain curriculum**: general → specialized; may improve domain capabilities.
- **Length curriculum**: short → long sequences; stabilizes early training.

Most frontier runs use uniform shuffling with high-quality filtering — curriculum adds complexity without consistent gains at scale.

## Checkpointing and recovery

Best practices:

- **Frequency**: every ~500–1000 steps or fixed wall-clock (e.g., every 2 hours).
- **Content**: model weights, optimizer state, LR scheduler, RNG state, step counter.
- **Storage**: distributed filesystem (Lustre, NFS) or cloud object storage; keep last N checkpoints.
- **Recovery**: resume from checkpoint + skip already-processed data; verify loss continuity.

Never skip optimizer state — Adam's momentum and variance estimates are crucial for stable resumption.

## Evaluation during training

Periodic evals catch regressions:

- **Loss**: held-out validation loss every ~1000 steps.
- **Downstream**: few-shot accuracy on MMLU, HumanEval, GSM8K subsets every ~5000 steps.
- **Probes**: linear probes on intermediate checkpoints for capability emergence.
- **Generation samples**: qualitative inspection of model outputs every ~10k steps.

Store all evals alongside checkpoints for post-hoc analysis.

## Common failure modes

| Symptom | Likely cause | Fix |
|---|---|---|
| Loss NaN | bf16 overflow, bad data, optimizer corruption | Lower LR, check data, reload checkpoint |
| Loss plateau | LR too low, batch too small, data exhausted | Increase LR, check data quality |
| Gradient explosion | LR too high, attention instability | Reduce LR, add QK-norm |
| Slow convergence | Warmup too short, β2 too high | Increase warmup, use β2=0.95 |
| Poor generalization | Overfitting, data leakage | More data, dropout, weight decay |
| OOM | Batch too large, model too big | Reduce batch, use ZeRO-3, activation checkpointing |

## Exercises (final set)

15. Implement mixed precision training in PyTorch: fp32 master + bf16 compute + gradient scaling.
16. Compare linear vs. square-root LR scaling for batch sizes 32k→1M tokens; which is more stable?
17. Design a checkpointing strategy for a 30-day training run on spot instances (preemption-prone).
18. Given a model that plateaus at loss 2.1, diagnose: is it LR, data, or architecture?

---
id: rf-009
title: "Efficient Training and Inference: The Compute Wall"
domain: research_frontiers
subdomain: efficient_ml
abstract: "Frontier AI models require enormous compute for training and inference. This dossier covers scaling laws, training efficiency techniques (data quality, architecture, optimization), inference optimization (quantization, distillation, speculative decoding, sparsity), hardware-software co-design, and open questions about sustainable scaling."
keywords: [efficient training, efficient inference, scaling laws, quantization, distillation, speculative decoding, sparsity, KV cache, compute efficiency]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Kaplan et al., 'Scaling Laws for Neural Language Models' (2020)", "Hoffmann et al., 'Chinchilla' (2022)", "Frantar et al., GPTQ (2022)", "Leviathan et al., 'Fast Inference from Transformers via Speculative Decoding' (2023)"]
evidence_class: empirically_measured
related: [rf-013, rf-014]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/48_RESEARCH_FRONTIERS/rf-009_efficient_training_inference.md
document_type: document
last_reviewed: 2026-11-25
---

# Efficient Training and Inference: The Compute Wall

## Problem statement

Frontier models require 10²⁵+ FLOPs to train and massive inference compute at deployment. Can we make AI dramatically more efficient without sacrificing capability?

## Formal formulation

- **Scaling laws**: loss L(N, D, C) as function of parameters N, data D, compute C; Chinchilla optimal: tokens ≈ 20× parameters.
- **Inference cost**: O(N) per token for dense models; attention O(n²) context; KV cache memory bound.
- **Efficiency metric**: FLOPs per token, quality-adjusted cost.

## History

- **2018–2020**: GPT-2/3 scaling; Kaplan scaling laws (loss ~ power law in N, D, C).
- **2022**: Chinchilla—retrained compute-optimal model showed undertraining of large models; shifted industry to more data per parameter.
- **2022–2023**: quantization (GPTQ, AWQ, SmoothQuant, FP8/FP4); distillation; speculative decoding.
- **2023–2025**: MoE architectures (Mixtral, GPT-4 rumored MoE); linear attention; FlashAttention; sparse attention; test-time compute scaling (o1-style reasoning).

## Current knowledge

### Training efficiency

- **Data quality**: deduplication, filtering, synthetic data (rephrasing, textbook-quality) yield big gains.
- **Curriculum**: order training data by difficulty.
- **Optimization**: AdamW, learning rate schedules, warmup; Muon optimizer (2024) shows gains on matrices.
- **Parallelism**: data, tensor, pipeline, expert parallelism; ZeRO/FSDP; 3D parallelism at 10⁵+ GPU scale.
- **MoE**: conditional computation—only activate subset of parameters; Mixtral 8×7B ≈ 47B total, 13B active.

### Inference efficiency

- **Quantization**: 4-bit/8-bit weights (GPTQ, AWQ); KV cache quantization; FP8/FP4 hardware support (H100, Blackwell).
- **Speculative decoding**: small draft model proposes tokens, large model verifies in parallel—2–3× speedup.
- **KV cache**: dominant memory cost at long context; paging (vLLM), compression, eviction, MLA (DeepSeek).
- **Sparsity**: unstructured (hard to accelerate), structured (2:4 NVIDIA), MoE routing.
- **Architecture**: linear attention (Mamba, RWKV), state-space models, sliding window, hybrid attention.
- **Compilation**: torch.compile, TensorRT-LLM, continuous batching.

### Hardware-software co-design

- **GPUs**: NVIDIA dominance; H100/B200 tensor cores; NVLink; TPU, Trainium, Gaudi alternatives.
- **Neuromorphic/analog**: speculative research; no production advantage.
- **Custom silicon**: Groq LPU (deterministic), Cerebras wafer-scale, SambaNova.

## Approaches and open questions

- Can algorithmic efficiency (better architectures, data) offset compute growth? Evidence suggests yes partially (Chinchilla, reasoning models doing more with test-time compute).
- Will MoE + quantization + distillation make frontier-class models run on edge devices? Plausible within 2–4 years for smaller models.
- Does test-time compute (longer reasoning chains) replace scale for capability? o1/R1 suggest yes for reasoning tasks.
- Energy efficiency: perf/W improving ~3×/year historically; can it keep pace with demand growth?

## Evidence

Quantization to 4-bit retains ~95–99% quality on benchmarks; speculative decoding gives real speedups; MoE models match dense models at lower active compute. These are measured, not speculative.

## Confidence level

**High confidence efficiency gains continue (empirical trend); moderate on specific projections.** No fundamental barrier identified yet, but diminishing returns likely.

## Deep dive: scaling laws and compute accounting

### The Kaplan and Chinchilla functional forms

Kaplan et al. (2020) proposed a three-term power-law decomposition for the
cross-entropy loss of a language model:

```
L(N, D) = E + A / N^α + B / D^β
```

where `N` is the number of non-embedding parameters, `D` is the number of
tokens, `E` is the irreducible entropy of the data distribution, and
`A, B, α, β` are fitted constants (α ≈ β ≈ 0.076 in Kaplan's fits). The
compute-optimal frontier is then obtained by minimizing `L` subject to the
cost constraint `C ≈ 6 N D` FLOPs (the rule-of-thumb factor of six comes from
forward + backward passes through a dense transformer: roughly 2 FLOPs per
multiply-add in the forward pass and ~4 in the backward pass).

Hoffmann et al. (2022, "Chinchilla") refit this framework with a larger model
family and found the optimal token-to-parameter ratio is about 20 tokens per
parameter, not the ~1.8 tokens per parameter implied by extrapolating
Kaplan's frontier to GPT-3 scale. The practical consequence was sweeping:
models like LLaMA and many open-weight releases were trained with far more
data per parameter than the GPT-3-era recipe, and several frontier labs
publicly described retraining plans around the new ratio. The qualitative
conclusion — loss is a smooth, predictable function of compute and data —
has held up remarkably well and now underpins most published training
budgets.

A useful worked example: for a 70B-parameter dense model, `6·N·D` FLOPs with
D = 20·N ≈ 1.4T tokens gives C ≈ 5.9×10²⁵ FLOPs. At an effective throughput
of, say, 40% MFU on 10,000 H100-class GPUs delivering ~2×10¹⁵ FLOP/s each,
wall-clock training time is roughly C / (8×10¹⁸ FLOP/s) ≈ 7.4×10⁶ s ≈ 86
days. This is why frontier training runs are measured in months and why
every 2× improvement in either algorithmic efficiency or hardware
effectively halves the cost of the next generation.

### Inference economics: the deployment side of the wall

Training cost is a one-time capital expense; inference cost is recurring
operating expense that dominates at scale. For a deployed model serving
T tokens/day at N parameters, daily FLOPs ≈ 2·N·T (forward pass only).
Two structural facts drive inference engineering:

1. **Memory bandwidth, not FLOPs, is often the binding constraint.** A
   dense transformer must stream all N weights from HBM for every token
   generated (unless weights are cached across a batch — which they are,
   so the real bound is weight bandwidth ÷ batch size amortization plus
   KV-cache reads). This is why quantization helps so much: halving weight
   precision roughly halves bytes moved per token.
2. **The KV cache grows linearly in context length and batch size.** For a
   model with `L` layers, `h_kv` KV heads, head dimension `d`, context `s`,
   and batch `b`, KV memory ≈ `2 · L · b · s · h_kv · d · bytes_per_elem`.
   At s = 128k this easily exceeds model weights for modest batch sizes,
   which is why paged attention (vLLM), KV quantization, and
   multi-query/grouped-query attention (MQA/GQA) became standard.

## Formal derivations: quantization error and speculative decoding speedup

### Uniform quantization error bound

Consider a weight tensor `w` quantized to `b` bits with a symmetric uniform
quantizer over range `[-q_max, q_max]`. The step size is `Δ = 2·q_max / 2^b`
and, under the standard assumption that rounding errors are approximately
uniform in `[-Δ/2, Δ/2]` and independent across weights, the mean-squared
error per weight is `Δ²/12`. For a linear layer `y = W x`, the output error
variance contributed by weight quantization is roughly
`Var(Δy) ≈ (Δ²/12) · ||x||²` per output unit (first-order analysis,
ignoring input correlations). This derivation explains two empirical
observations: error scales as `2^(-2b)` in bit-width, and layers with
larger activation magnitudes (outlier channels) need finer quantization —
the motivation for SmoothQuant's per-channel migration of quantization
difficulty from activations to weights.

### Speculative decoding acceptance analysis

In speculative decoding, a small draft model proposes `k` tokens and the
target model verifies them in one forward pass. If the draft distribution
`q` and target distribution `p` agree perfectly, every draft is accepted and
speedup approaches `k+1` (one target pass replaces k+1 sequential passes).
With imperfect agreement, expected accepted tokens per round is bounded by
`1 + Σ_{i=1..k} α_i` where `α_i` relates to the probability the i-th draft
token survives rejection sampling. Leviathan et al. show that under the
standard speculative sampling scheme the output distribution is *exactly*
the target distribution — the draft only affects speed, not correctness.
Reported speedups of 2–3× are typical when draft and target are well
matched; a poorly matched draft can be *slower* than autoregressive
decoding, which is why production systems tune draft length and model.

## Pseudocode: quantized inference pipeline

```
function generate_quantized(prompt, model_q, kv_cache, max_tokens):
    # model_q: weights pre-quantized to b bits (e.g., GPTQ 4-bit)
    prefill(prompt)                       # one forward pass, fills KV
    tokens = []
    for t in 1..max_tokens:
        logits = model_q.forward(last_token, kv_cache)
        next = sample(logits, temperature)
        tokens.append(next)
        if next == EOS: break
    return tokens

function quantize_linear(W, b):
    # GPTQ-style: per-group scales, optionally Hessian-aware ordering
    for each group g of columns of W:
        scale[g] = max|W[:, g]| / (2^(b-1) - 1)
        W_q[:, g] = round(W[:, g] / scale[g])
    return W_q, scales
```

## Worked example: choosing a precision for edge deployment

Suppose a 7B-parameter model must run on a device with 8 GB of usable memory
and a memory bandwidth of 60 GB/s. FP16 weights cost 14 GB — infeasible.
INT8 (GPTQ 8-bit) costs ~7 GB for weights plus KV cache overhead; feasible
but tight. INT4 costs ~3.5 GB, leaving headroom for a 32k-token KV cache at
GQA. Measured quality retention for GPTQ-4bit on 7B-class models is typically
above 99% of FP16 on standard benchmarks, while INT4 roughly doubles tokens
per second versus INT8 on bandwidth-bound hardware. The engineering trade is
therefore not "does quantization hurt" but "which component (weights, KV
cache, activations) to quantize and how aggressively" — the answer differs
per deployment and is now a routine tuning exercise rather than research.

## Comparison table: major efficiency techniques

| Technique | Stage | Typical gain | Cost / risk |
|---|---|---|---|
| Data dedup + filtering | Training | Large (equivalent to 2–10× data) | Pipeline engineering |
| Chinchilla-optimal tokens/param | Training | ~40% loss improvement at fixed compute vs. GPT-3 recipe | More data needed |
| MoE (e.g., 8×7B) | Both | ~3× cheaper per active FLOP | Routing instability, memory |
| GPTQ/AWQ 4-bit | Inference | ~4× weight bandwidth reduction, ~2–4× speedup | ~1–5% quality loss, tuning |
| FP8/FP4 hardware | Both | Native tensor-core throughput | Requires Blackwell-class HW |
| Speculative decoding | Inference | 2–3× token throughput | Draft model overhead |
| Paged KV + continuous batching | Inference | 2–5× throughput at high load | System complexity |
| Linear attention / SSM | Both | O(n) context cost | Quality gap on some tasks |
| Distillation | Training→deploy | Small model ≈ large model on narrow tasks | Narrower capability |
| Test-time compute (reasoning) | Inference | Higher quality per unit capability | More tokens = more cost |

## Counterexamples and failure modes

- **Quantization cliffs**: below ~3 bits, quality degrades sharply unless
  methods like QuIP# / vector quantization are used; 2-bit models are
  usable only with heavy calibration.
- **Speculative decoding rejection cascades**: if the draft diverges early,
  most proposals are wasted and effective speedup can drop below 1.1×.
- **MoE load imbalance**: poorly trained routers collapse to few experts;
  auxiliary load-balancing losses are required and can hurt quality.
- **Distillation brittleness**: student models inherit teacher blind spots
  and can be *worse* out-of-distribution even when benchmarks match.
- **"Free" efficiency that isn't**: structured sparsity (2:4) only pays off
  with matching hardware kernels; unstructured sparsity rarely accelerates
  on GPUs despite theoretical FLOP savings.

## Exercises

1. Using `C = 6ND`, compute the training FLOPs for a 13B-parameter model
   trained on 260B tokens, and estimate wall-clock time on 512 GPUs at
   50% MFU assuming 1.5×10¹⁵ FLOP/s peak per GPU.
2. Derive the KV-cache memory formula for a 32-layer model with 8 KV heads,
   head dim 128, FP16, batch 64, context 32k. How does it change with GQA
   (2 KV heads) and INT8 KV quantization?
3. A draft model agrees with the target on 90% of positions. Estimate the
   expected speedup of speculative decoding with draft length 4, assuming
   verification cost equals one target forward pass and drafting is cheap.
4. Explain why SmoothQuant migrates quantization difficulty from activations
   to weights, and what breaks if activation outliers are extreme (e.g.,
   1000× median magnitude).
5. Chinchilla says tokens ≈ 20× parameters. A lab has compute for either a
   200B model on 2T tokens or a 400B model on 1T tokens. Which is
   compute-optimal, and what qualitative capability differences might argue
   for the larger model anyway?

## Further reading

- Kaplan et al. 2020 and Hoffmann et al. 2022 (Chinchilla) for the empirical
  scaling laws.
- Frantar et al., GPTQ (2022); Xiao et al., SmoothQuant (2023); Lin et al.,
  AWQ (2024) for weight quantization.
- Leviathan et al. 2023 and Chen et al. 2023 for speculative decoding theory
  and practice.
- Kwon et al., vLLM (2023) for paged attention and serving systems.
- Fedus et al., Switch Transformer (2022) and Jiang et al., Mixtral (2024)
  for MoE practice.
- Shazeer, "Fast Transformer Decoding" (2019) for MQA/GQA origins.

## The compute wall in numbers: a historical trajectory

Putting the efficiency discussion in historical context clarifies what "the
wall" actually means. Training compute for state-of-the-art models has grown
roughly 4× per year since 2010 (the oft-cited AI-and-Compute trend), meaning
a model trained today costs on the order of 10⁶–10⁷× more compute than
AlexNet did in 2012. Three forces have pushed back on this curve:

1. **Algorithmic efficiency**: Chinchilla-style data-optimal training,
   better data mixtures, improved optimizers (AdamW replacing SGD+momentum
   for transformers; Muon showing further gains on matrix parameters), and
   better architectures (normalization choices, RoPE, SwiGLU) have each
   contributed multiplicative factors. Epoch AI-style analyses suggest
   algorithmic progress has historically compensated for a substantial
   fraction of hardware gains — sometimes estimated at roughly half.
2. **Hardware efficiency**: GPU FLOP/s has grown faster than power
   envelope, tensor-core specialization (FP16→BF16→FP8→FP4), and
   interconnect improvements (NVLink generations) have each delivered
   step-changes. H100 delivers roughly 10× the dense BF16 throughput of
   A100 per GPU; B200-class parts add FP4 tensor cores.
3. **Systems efficiency**: 3D parallelism (data × tensor × pipeline ×
   expert), ZeRO/FSDP sharding, activation checkpointing, FlashAttention's
   IO-aware exact attention, and fused kernels have raised model FLOPs
   utilization from single-digit percentages in early large runs to 40–55%
   in well-tuned frontier runs. Going from 30% to 50% MFU is a 1.7×
   effective compute gain — comparable to a hardware generation.

The uncomfortable arithmetic: if demand for capability grows compute needs
at ~4×/year while efficiency improves at ~2–3×/year, the gap must be paid
for in dollars, energy, or delayed capability. This is the sense in which
efficiency research is not optional — it is the primary lever determining
how much AI capability society can afford to deploy.

## Energy and sustainability accounting

A single frontier training run consumes on the order of tens to hundreds of
GWh of electricity (estimates for the largest public runs are roughly
50–150 GWh depending on PUE and grid mix), comparable to the annual
consumption of tens of thousands of households. Inference, however,
represents the dominant lifetime energy cost once a model is deployed at
scale — serving a popular model can consume as much energy in months as
training took. This asymmetry is why inference optimization (quantization,
batching, smaller distilled models for simple queries — sometimes called
"model routing" or "cascades") is both an economic and an environmental
priority. Techniques like FrugalGPT-style cascades, where cheap models
handle easy queries and expensive models are reserved for hard ones, can
cut average inference cost by an order of magnitude with minimal quality
loss on the routed distribution.

## Open research directions in efficiency

- **Sub-quadratic attention at quality parity**: linear attention and
  state-space models (Mamba, RWKV, RetNet, GLA) reduce the O(n²) attention
  cost to O(n), but closing the quality gap on recall-intensive tasks
  ("needle in a haystack" retrieval) remains active research. Hybrid
  architectures that use full attention sparsely are a promising middle
  ground.
- **Learned sparsity and dynamic compute**: early-exit transformers,
  mixture-of-depths (routing tokens to different numbers of layers), and
  adaptive computation time aim to spend FLOPs only where needed.
- **Better quantization frontiers**: vector quantization, trellis-coded
  quantization (QuIP/QuIP#), and one-bit methods push below 4 bits while
  retaining quality; FP4 training (requiring new optimizers like
  stochastic rounding) is an emerging training-side frontier.
- **Test-time compute efficiency**: reasoning models spend more tokens to
  think; making that thinking cheaper (shorter chains, distilled
  "reasoning traces", process reward models that prune bad branches) is a
  new efficiency axis distinct from weight quantization.
- **Hardware co-design**: wafer-scale engines (Cerebras), deterministic
  dataflow (Groq), and analog/neuromorphic approaches remain speculative;
  the practical frontier is still digital accelerators with better
  low-precision and sparsity support.

## Exercises (continued)

6. A model serves 10⁹ tokens/day on a 70B model. Estimate daily inference
   FLOPs (2·N per token) and compare to one Chinchilla-optimal training
   run of the same model. How many days of serving equal one training run?
7. Explain why model FLOPs utilization (MFU) of ~50% is considered good in
   practice even though peak hardware utilization could theoretically
   approach 100%. What operations cause the gap?
8. Design a cascade router: given a cheap 1B model and an expensive 70B
   model, propose a confidence-based routing rule and discuss failure
   modes (e.g., cheap model confidently wrong).
9. Why does activation checkpointing trade memory for compute, and when
   is it the right choice during training?
10. Compare MQA, GQA, and MHA on KV-cache size for a model with 64 query
    heads: compute bytes/head/token for each variant and discuss the
    quality trade-off reported in the literature.
11. Estimate the KV-cache memory for serving a 405B-class MoE model with
    8 KV heads, head dim 128, context 64k, batch 32, in FP16. What fraction
    of an 8×H100 node's 640 GB HBM does this consume, and what serving
    strategies (prefix caching, chunked prefill) mitigate it?

## Summary: efficiency as a systems problem

The through-line of this dossier is that efficiency is not a single
technique but a stack: algorithmic choices (architecture, data, objective)
determine how many FLOPs a capability costs; systems choices (parallelism,
kernels, batching) determine how many of those FLOPs actually execute per
second; and deployment choices (precision, routing, caching) determine how
many FLOPs each user-visible token consumes. Progress at any layer
compounds multiplicatively with the others, which is why the field has
historically outpaced naive hardware scaling — and why the compute wall,
while real, recedes faster than the raw FLOP counts suggest it should.

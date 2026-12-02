---
id: quantization-efficiency
title: "Quantization and Efficient Inference: Deploying LLMs at Scale"
domain: generative_ai
subdomain: efficiency
abstract: "A comprehensive treatise on model quantization (INT8, INT4, FP8), pruning, knowledge distillation for efficiency, speculative decoding, and deployment strategies for large language models."
keywords: ["quantization", "model compression", "efficient inference", "INT8", "INT4", "speculative decoding", "pruning", "deployment"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Jacob, B. et al. (2018). Quantization and training of neural networks for efficient integer-arithmetic-only inference. CVPR 2018."
  - "Dettmers, T. et al. (2022). LLM.int8(): 8-bit matrix multiplication for transformers at scale. NeurIPS 2022."
  - "Frantar, E. et al. (2023). GPTQ: Accurate post-training quantization for generative pre-trained transformers. ICLR 2023."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/18_quantization_efficiency.md
document_type: document
last_reviewed: 2026-11-25
---

# Quantization and Efficient Inference

## The deployment challenge

LLMs are large (billions of parameters) and expensive to serve:
- **Memory**: 7B model in FP16 = 14GB; 70B = 140GB.
- **Compute**: billions of FLOPs per token.
- **Latency**: autoregressive generation is sequential.

**Efficiency techniques** reduce cost while maintaining quality.

## Quantization

Reduce numerical precision of weights and activations:

### Post-training quantization (PTQ)

Quantize after training — no retraining needed:

- **INT8**: 8-bit integers — 2x memory reduction, minimal quality loss.
- **INT4**: 4-bit integers — 4x memory reduction, some quality loss.
- **GPTQ**: accurate 4-bit quantization via second-order information.
- **AWQ** (Activation-aware Weight Quantization): protect important weights.

### Quantization-aware training (QAT)

Simulate quantization during training — better quality, more expensive.

### Formats

- **Per-tensor**: single scale for entire tensor.
- **Per-channel**: separate scales per channel — better accuracy.
- **Per-group**: scales per group of weights — best accuracy, more overhead.

### Mixed precision

Keep sensitive layers in higher precision:
- **LLM.int8()**: outlier features in FP16, rest in INT8.
- **KV cache quantization**: quantize key-value cache for memory savings.

## Pruning

Remove unnecessary weights:

### Unstructured pruning

Remove individual weights — sparse matrices.
- **Benefits**: can remove up to 90% weights with minimal loss.
- **Challenges**: sparse operations not always faster on hardware.

### Structured pruning

Remove entire neurons/filters — dense but smaller model.
- **Benefits**: hardware-friendly, actual speedup.
- **Challenges**: more quality loss.

### Movement pruning

Prune weights with small magnitude during fine-tuning.

## Knowledge distillation

Train smaller student to mimic larger teacher — see companion synthetic data treatise.

**Applications**: DistilBERT, TinyLlama, Phi models.

## Speculative decoding

Speed up autoregressive generation:

### Draft-then-verify

1. **Draft model** (small, fast): generate k candidate tokens.
2. **Target model** (large, accurate): verify candidates in parallel.
3. Accept correct tokens, reject and resample.

**Benefits**: 2-3x speedup with same quality.

### Medusa

Multiple prediction heads on same model — generate multiple candidates without separate draft model.

### EAGLE

Feature-level draft model — better draft quality, higher acceptance rate.

## Inference optimizations

### KV cache

Cache key-value pairs for attention — essential for autoregressive generation.

**Memory**: `O(n·d)` for n tokens, d dimensions.
**Optimization**: quantization, sliding window, eviction policies.

### Continuous batching

Batch requests dynamically — improve GPU utilization for serving.

### PagedAttention (vLLM)

Manage KV cache like virtual memory — reduce fragmentation, improve throughput.

### Flash Attention

IO-aware attention algorithm — faster, less memory.

## Hardware considerations

### GPU vs. CPU

- **GPU**: fast for parallel operations, large memory.
- **CPU**: lower latency for small batches, less memory.
- **Edge devices**: quantized models for mobile/embedded.

### Specialized hardware

- **TPUs**: optimized for transformer operations.
- **NPUs**: neural processing units for edge.
- **Custom ASICs**: Groq, Cerebras — extreme inference speed.

## Deployment strategies

### Model size tiers

- **Large** (70B+): best quality, expensive — API or multi-GPU.
- **Medium** (7B-13B): good quality, affordable — single GPU.
- **Small** (1B-3B): acceptable quality, very cheap — edge devices.

### Serving frameworks

- **vLLM**: high-throughput inference.
- **TensorRT-LLM**: NVIDIA optimized.
- **ONNX Runtime**: cross-platform.
- **llama.cpp**: CPU/edge inference.

### Cloud APIs

- **OpenAI**: GPT-4, GPT-4o.
- **Anthropic**: Claude.
- **Google**: Gemini.
- **Open-source**: Together, Fireworks, Replicate.

## Quantization tradeoffs

| Precision | Memory | Quality | Speed |
|-----------|--------|---------|-------|
| FP32 | 1x | Baseline | Baseline |
| FP16/BF16 | 0.5x | ~Same | 2x |
| INT8 | 0.25x | ~Same | 2-4x |
| INT4 | 0.125x | Slight loss | 4x |
| INT3/INT2 | 0.1x | Noticeable loss | 4x+ |

## Best practices

1. **Start with FP16/BF16**: minimal quality loss, 2x speedup.
2. **INT8 for production**: good balance of quality and efficiency.
3. **INT4 for edge**: acceptable quality, maximum compression.
4. **Test thoroughly**: quantization can have unexpected effects.
5. **Monitor quality**: track task-specific metrics after quantization.

## Historical context

- **2015**: Quantized neural networks (Hubara et al.).
- **2018**: Integer-only inference (Jacob et al.).
- **2022**: LLM.int8(), GPTQ — LLM quantization.
- **2023**: AWQ, GPTQ-4bit — production quantization.
- **Present**: quantization standard for LLM deployment.

## References within the treatise

Jacob et al. (2018); Dettmers et al. (2022) LLM.int8(); Frantar et al. (2023) GPTQ; Lin et al. (2024) AWQ; Leviathan et al. (2023) speculative decoding; Kwon et al. (2023) vLLM.

---

# Part II — Deep dive

## Quantization: formal definition

### The affine quantization map

Quantization maps a floating-point tensor $W \in \mathbb{R}^n$ to integers and back via an affine transform:

$$q_i = \operatorname{clip}\left(\operatorname{round}\left(\frac{w_i}{s}\right) + z,\; q_{\min},\; q_{\max}\right), \qquad \hat{w}_i = s\,(q_i - z),$$

where $s$ is the scale, $z$ the zero-point, and $[q_{\min}, q_{\max}]$ the integer range (e.g., $[-128, 127]$ for INT8, $[-8, 7]$ or $[0, 15]$ for INT4). For symmetric quantization, $z = 0$ and the range is centered on zero, which simplifies hardware but wastes one quantization level; asymmetric quantization uses the full range and handles weight distributions with nonzero means at the cost of an extra add operation.

The quantization error for a single weight is $|w_i - \hat{w}_i| \le s/2$ (round-to-nearest), so the *maximum* per-element error is bounded by half a step. The real question is how errors accumulate through a deep network — see the error-propagation analysis below.

### Granularity: where scales live

- **Per-tensor**: one $(s, z)$ for the whole weight matrix. Cheapest metadata, worst accuracy — a single outlier weight inflates $s$ for everyone.
- **Per-channel (per-row/per-column)**: one scale per output channel. The standard sweet spot for weights; a 4096×4096 matrix stores 4096 scales — negligible overhead.
- **Per-group**: scales every $g$ consecutive elements (typical $g = 32$–$128$). Best accuracy for 4-bit; the GGUF/llama.cpp and GPTQ formats use group-wise scales.
- **Per-token (activations)**: activations in LLMs vary wildly across sequence positions, so dynamic per-token quantization is standard for INT8/FP8 inference — each token's activation vector gets its own scale computed on the fly.

### Why outliers break naive quantization

Dettmers et al. (2022) identified the key phenomenon in transformer LLMs: a small fraction of hidden dimensions ("outlier features") have activation magnitudes 10–100× larger than the rest. Under a single per-tensor scale, accommodating these outliers forces the quantization step $s$ so large that all normal-magnitude values collapse to a handful of levels — catastrophic quality loss. Their fix, LLM.int8(): decompose the matmul into (a) an INT8 path for the bulk of features and (b) an FP16 path for the outlier dimensions, identified via a threshold on hidden-state magnitudes. This preserves near-lossless quality at ~2× memory savings.

## GPTQ: second-order post-training quantization

### The optimization problem

GPTQ treats quantization as a constrained optimization: choose integer weights minimizing the increase in output error

$$\min_{\hat{W}} \; \bigl\| WX - \hat{W}X \bigr\|_F^2,$$

where $X$ is a calibration set of input activations. Expanding, the objective depends on the Hessian $H = 2XX^\top$ of the layer:

$$\mathcal{L}(\hat{W}) = \operatorname{tr}\bigl((W - \hat{W}) H (W - \hat{W})^\top\bigr).$$

### OBS-style greedy rounding

Optimal Brain Surgeon (OBS) quantizes weights one at a time, compensating each rounding decision on the remaining weights via the inverse Hessian. GPTQ makes this tractable for matrices of billions of parameters by processing weights in a fixed order (column by column) and propagating the compensation lazily using a Cholesky factorization of $H^{-1}$. The per-weight update has the form

$$\delta_j = -\frac{w_j - \hat{w}_j}{[H^{-1}]_{jj}} \cdot [H^{-1}]_{j,:},$$

i.e., after rounding weight $j$, the error is distributed across not-yet-quantized weights proportionally to their Hessian couplings. Because the Hessian is estimated once from a few hundred calibration samples, GPTQ is fully post-training: no gradient updates, ~one forward pass per layer.

**Result**: GPTQ achieves near-lossless 4-bit (and usable 3-bit) quantization of models up to 175B parameters — e.g., a 175B model fits on a single 80GB GPU at 4 bits where FP16 needed ~350GB.

### AWQ: activation-aware weighting

AWQ (Lin et al., 2024) observes that not all weights matter equally: weights feeding *high-magnitude activation channels* contribute disproportionately to output error. It identifies the top ~1% of activation channels by average magnitude, protects the corresponding weight columns (scales them up before quantization and rescales afterward so the output is unchanged), and quantizes the rest aggressively. The insight — weight importance is modulated by activation magnitude, not weight magnitude alone — makes AWQ particularly strong at 3–4 bits on instruction-tuned models.

## Worked example: quantizing a linear layer

Consider a weight vector $w = [0.9, -0.4, 0.05, 1.2]$ with INT8 symmetric quantization.

- Scale: $s = \max|w| / 127 = 1.2 / 127 \approx 0.00945$.
- Quantized: $q = \operatorname{round}(w / s) = [95, -42, 5, 127]$.
- Dequantized: $\hat{w} = s \cdot q = [0.898, -0.397, 0.047, 1.200]$.
- Max error ≈ 0.002 — small per element, but with billions of weights and hundreds of layers the errors accumulate; calibration-based methods like GPTQ explicitly minimize the *output* error rather than per-weight error.

At INT4 with group size 128, the same layer is split into groups; each group's scale adapts to local magnitude, so the small weights in group 3 don't suffer the coarse step forced by the large weights in group 1 — this is why group-wise quantization is nearly mandatory below 8 bits.

## Speculative decoding: derivation of the acceptance rule

### Setup

Target model $p$ (large, accurate), draft model $q$ (small, fast). For a position, the draft proposes tokens $x_1, \dots, x_k$ autoregressively from $q$. The target then evaluates all $k$ positions *in parallel* (one forward pass, since verification is teacher-forced and doesn't depend on sampling).

### Rejection sampling with correction

At each position $i$, accept draft token $x_i$ with probability

$$a_i = \min\left(1,\; \frac{p(x_i \mid x_{<i})}{q(x_i \mid x_{<i})}\right).$$

If rejected at position $i$, resample a correction token from the normalized residual distribution

$$\pi'(x) = \frac{\max\bigl(0,\; p(x \mid x_{<i}) - q(x \mid x_{<i})\bigr)}{\sum_{x'} \max\bigl(0,\; p(x' \mid x_{<i}) - q(x' \mid x_{<i})\bigr)},$$

which is exactly the distribution needed so that the *accepted* tokens are distributed as $p$, not $q$. This is the speculative sampling algorithm of Leviathan et al. (2023); Chen et al. (2023) give an equivalent formulation.

**Why it's exact**: the algorithm produces samples from the target distribution $p$ with probability 1 — quantization and drafting affect only speed, never output quality. The expected speedup is governed by the *acceptance rate* $\alpha = \mathbb{E}[\min(1, p/q)]$, which relates to the total variation distance: $\alpha = 1 - \mathrm{TV}(p, q)$ for a single token position. A good draft (small TV distance) gives $\alpha \approx 1$ and near-$k\times$ speedup; a poor draft degrades gracefully toward 1× because rejected drafts still cost only one parallel target pass.

### Variants

- **Medusa**: adds several extra LM heads to the target model itself; heads predict positions $t{+}1, t{+}2, \dots$ in parallel, forming the draft tree without a separate model. Removes draft-model maintenance but the draft quality is lower than a dedicated small model.
- **EAGLE**: drafts at the *feature* level — a small autoregressive head predicts the next hidden state, which is then projected to logits. Feature-level drafts track the target's hidden dynamics much more closely, raising acceptance rates substantially.
- **Tree attention / Sequoia**: organize draft candidates into a tree so one target pass verifies exponentially many candidate continuations; attention masks let verified branches share KV-cache computation.

## KV cache and memory arithmetic

For a model with $L$ layers, $n_{kv}$ KV heads, head dimension $d_h$, and context length $T$, the KV cache size in bytes is

$$M_{\text{KV}} = 2 \cdot L \cdot n_{kv} \cdot d_h \cdot T \cdot b_{\text{bytes}} \cdot B,$$

where the factor 2 accounts for keys and values and $B$ is batch size. Example: a 70B-class model with $L = 80$, $n_{kv} = 8$, $d_h = 128$, FP16 ($b = 2$), $T = 8192$, $B = 1$: $M \approx 2 \cdot 80 \cdot 8 \cdot 128 \cdot 8192 \cdot 2 \approx 2.7$ GB — comparable to the *quantized weights* of a mid-size model, which is why KV cache, not weights, becomes the binding constraint at long context and large batch. Grouped-query attention (GQA) reduces $n_{kv}$ relative to $n_{heads}$ precisely to shrink this term.

Optimizations: **quantization** of KV entries to INT8/FP8 (~2× savings, small quality cost); **sliding-window / streaming attention** caps $T$; **eviction policies** (H2O, SnapKV) drop low-attention entries; **PagedAttention** (vLLM) allocates KV memory in fixed-size blocks like OS pages, eliminating the internal/external fragmentation that otherwise wastes 30–60% of reserved memory.

## Choosing a deployment configuration: decision table

| Constraint | Recommended config | Rationale |
|---|---|---|
| Max quality, unlimited budget | FP16/BF16, large model, API or multi-GPU | Baseline capability |
| Single consumer GPU (24GB) | 7–8B model, GPTQ/AWQ 4-bit, GQA | ~5GB weights + KV headroom for 8k+ context |
| CPU / laptop | 1–3B model, GGUF Q4_K_M, llama.cpp | Integer-only inference path; ~2–4 tok/s on modern CPU |
| Mobile / embedded | ≤1B model, INT4 or lower, distilled | Memory and thermal limits dominate |
| High-throughput serving | INT8/FP8 weights + FP8 KV, continuous batching, vLLM/TensorRT-LLM | Memory bandwidth is the bottleneck; batching amortizes it |
| Latency-critical (interactive) | Speculative decoding with EAGLE-style draft; small-batch FP16 | Verification parallelism hides draft cost |

## Quantization pitfalls and diagnostics

- **Layer sensitivity is nonuniform**: embedding layers, the final LM head, and early/late transformer blocks typically tolerate quantization worse than middle blocks. Mixed-precision recipes that keep sensitive layers at 8 bits while quantizing the rest to 4 bits recover most of the loss at ~90% of the memory savings.
- **Perplexity ≠ downstream quality**: a model can lose <0.1 perplexity yet show visible degradation on instruction-following or code tasks. Always evaluate on task-specific benchmarks after quantization.
- **Calibration data matters**: GPTQ/AWQ quality depends on the calibration corpus matching the deployment distribution. Using generic Wikipedia text for a code model leaves accuracy on the table; a few thousand samples of representative inputs is the usual fix.
- **Activation quantization is harder than weight quantization**: weight distributions are static and approximately Gaussian; activation distributions are dynamic, heavy-tailed, and token-dependent — hence per-token dynamic scaling and the outlier-channel problem.

## Exercises

1. **Scale computation.** For weights $w = [-2.0, 0.3, 1.1, -0.7]$ compute the symmetric INT8 scale, quantized values, and dequantized values; report the maximum absolute error.
2. **Hessian intuition.** Explain in words why GPTQ's compensation term is proportional to the inverse Hessian: what does a large $[H^{-1}]_{jj}$ imply about weight $j$'s sensitivity?
3. **Speculative decoding math.** Show that if $q = p$ exactly, every draft token is accepted with probability 1 and the speedup approaches the draft length $k$. Conversely, if $q$ and $p$ have disjoint support on the first token, what is the expected acceptance?
4. **KV cache sizing.** Compute the KV cache size (FP16) for a 32-layer, 32-head, $d_h = 128$, batch 8, context 32k model. How does GQA with 8 KV heads change it?

## Further reading

- Jacob et al. (2018), *Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference* — integer-only inference foundations.
- Dettmers et al. (2022), *LLM.int8()* — outlier-aware mixed-precision inference.
- Frantar et al. (2023), *GPTQ* and follow-ups (GPTQ-for-LLaMa, QoQ) — second-order PTQ.
- Lin et al. (2024), *AWQ* — activation-aware weight quantization.
- Leviathan et al. (2023), *Fast Inference from Transformers via Speculative Decoding*; Chen et al. (2023), *Accelerating Large Language Model Decoding with Speculative Sampling*.
- Kwon et al. (2023), *vLLM / PagedAttention*; Dao et al. (2022), *FlashAttention*.

## Worked example: end-to-end memory and latency estimate

Take a 7B-parameter dense model (32 layers, hidden 4096, 32 heads, GQA with 8 KV heads, head dim 128) serving a chat workload:

**Weights.** FP16: 7e9 × 2 B ≈ 14 GB. GPTQ 4-bit with group size 128: ≈ 3.5 GB weights + ~0.1 GB scales/zeros — a 4× reduction that determines whether the model fits on a single 8 GB edge device (it does at 4-bit; it does not at FP16).

**KV cache at 8k context, batch 1.** $2 \times 32 \times 8 \times 128 \times 8192 \times 2\text{B} \approx 1.07$ GB in FP16; INT8 KV halves that. At batch 32 the same configuration needs ~34 GB of KV cache — which is why serving systems shard requests across GPUs by memory, not by model size alone.

**Latency model.** Autoregressive decode is memory-bandwidth bound: each token requires reading all weights once. On a GPU with ~1 TB/s bandwidth, a 7B FP16 model (~14 GB read per token) caps at roughly 70 tokens/s theoretical, before attention overhead; the same model at 4-bit reads ~3.5 GB and can exceed 200 tokens/s — quantization's speedup comes mostly from bandwidth, not arithmetic, which is why INT4 speedups on compute-rich GPUs are often smaller than the memory ratio suggests.

**Practical takeaway**: for decode-bound workloads, weight bytes moved per token is the single most predictive metric. Quantization helps twice — once by shrinking the bytes, and again by enabling larger batches (more requests in flight per GB of memory), which improves GPU utilization.

## Safety margin and failure modes

Quantization errors interact badly with a few specific behaviors:

- **Rare-token logits**: the LM head often contains outlier rows for rare tokens; quantizing the head can corrupt low-frequency vocabulary disproportionately. Keeping the head at higher precision is a common mixed-precision rule.
- **Numerical edge cases**: extreme activations after layer norm or attention softmax can produce inf/nan in integer paths if scales are miscalibrated; per-token dynamic scaling and saturation-aware clipping mitigate this.
- **Determinism**: integer kernels are typically *more* deterministic across hardware than FP16 reductions (whose accumulation order varies), which can actually improve reproducibility — though it also means FP16-vs-INT8 outputs can diverge in ways that break exact-match tests.

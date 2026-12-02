---
id: long-context
title: "Long-Context Language Models: Extending the Context Window"
domain: generative_ai
subdomain: architectures
abstract: "A detailed treatise on long-context modeling: context window limitations, positional encoding strategies, efficient attention mechanisms, retrieval-augmented approaches, and applications requiring long-range dependencies."
keywords: ["long context", "context window", "positional encoding", "RoPE", "ALiBi", "efficient attention", "long documents", "needle in haystack"]
agent: agent_ai_ml
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Press, O. et al. (2022). Train short, test long: Attention with linear biases enables input length extrapolation. ICLR 2023."
  - "Su, J. et al. (2024). RoFormer: Enhanced transformer with rotary position embedding. Neurocomputing 2024."
  - "Beltagy, I. et al. (2020). Longformer: The long-document transformer. arXiv:2004.05150."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/13_long_context.md
document_type: document
last_reviewed: 2026-11-25
---

# Long-Context Language Models

## The context window problem

Standard transformers have fixed context windows (2k-8k tokens historically). Modern LLMs extend to 32k-1M+ tokens. Why does context length matter?

### Applications requiring long context

- **Document analysis**: process entire books, legal contracts, codebases.
- **Multi-turn dialogue**: maintain conversation history.
- **Code generation**: understand large codebases.
- **Research**: synthesize information across many papers.
- **Agentic tasks**: maintain state across long workflows.

## Positional encoding strategies

### Absolute positional embeddings

Learnable embeddings for each position — limited to training length.

### Sinusoidal positional encoding

Vaswani et al. (2017): fixed sinusoidal functions:

```
PE(pos, 2i) = sin(pos / 10000^(2i/d))
PE(pos, 2i+1) = cos(pos / 10000^(2i/d))
```

### Rotary Position Embedding (RoPE)

Su et al. (2024): rotate query/key vectors by position-dependent angles:

```
q' = R(θ_pos) q
k' = R(θ_pos) k
```

where `R(θ)` is rotation matrix. Properties:
- Relative position encoded in dot product.
- Better length extrapolation than absolute.
- Used in LLaMA, Qwen, Mistral.

### ALiBi (Attention with Linear Biases)

Press et al. (2022): add linear bias to attention scores based on distance:

```
score_{ij} = q_i·k_j / √d - m·|i-j|
```

where `m` = slope (head-specific). No positional embeddings needed — extrapolates to longer sequences.

### Learned positional embeddings

Trainable embeddings — flexible but limited to training length.

## Efficient attention mechanisms

Standard attention is `O(n²)` — quadratic in sequence length. Long context needs efficiency.

### Sparse attention

Attend to subset of positions:
- **Local attention**: window around each position.
- **Global tokens**: special tokens attend to all.
- **Block sparse**: attend within blocks + selected blocks.

**Longformer** (Beltagy et al., 2020): combination of local + global attention.

### Linear attention

Approximate softmax with kernel trick:

```
Attention(Q,K,V) = φ(Q)(φ(K)^T V) / φ(Q)(φ(K)^T 1)
```

where `φ` is feature map. Complexity `O(n·d²)` instead of `O(n²·d)`.

**Methods**: Performer, Linear Transformer, Mamba (state space model).

### Sliding window attention

Fixed-size window attention — efficient but limited long-range.

**Mistral** uses sliding window attention for efficiency.

### Flash Attention

Dao et al. (2022): IO-aware attention algorithm — reduces memory access, enables longer sequences on same hardware.

**Benefits**: 2-4x speedup, enables 16k+ context on consumer GPUs.

## Architecture innovations

### Hybrid architectures

Combine efficient attention with full attention:
- **Sliding window + global**: local efficiency, global reach.
- **Sparse + dense layers**: alternate efficient and full attention.

### State space models (SSMs)

Mamba (Gu & Dao, 2023): linear-time sequence model via state space:

```
h_t = A h_{t-1} + B x_t
y_t = C h_t
```

**Benefits**: linear complexity, handles long sequences.
**Drawbacks**: may not match transformer quality on all tasks.

### Recurrent memory

Compress long context into recurrent state:
- **Transformer-XL**: segment-level recurrence.
- **Compressive Transformer**: compress old context.

## Training strategies

### Progressive length training

Start with short sequences, gradually increase:
- **Curriculum**: 2k → 4k → 8k → 16k → 32k.
- **Benefits**: stable training, better final performance.

### Position interpolation

Scale positional encodings to extend context:
- **PI** (Position Interpolation): scale positions by factor.
- **NTK-aware scaling**: adjust RoPE base frequency.

### Long-context fine-tuning

Fine-tune pretrained model on long sequences — cheaper than pretraining from scratch.

## Evaluation

### Needle-in-a-haystack

Test if model can find specific information in long context:
- Insert "needle" (specific fact) at random position.
- Ask question requiring needle.
- Measure retrieval accuracy.

### LongBench

Benchmark for long-context understanding:
- Single-document QA.
- Multi-document QA.
- Summarization.
- Few-shot learning.

### RULER

Hsieh et al. (2024): synthetic benchmark for long-context capabilities.

## Practical considerations

### Memory requirements

Long context requires more memory:
- **KV cache**: stores key/value for all positions — `O(n·d)` memory.
- **Attention matrix**: `O(n²)` for standard attention.

### Inference speed

Long context slows generation:
- **Autoregressive**: each token attends to all previous — `O(n)` per token.
- **KV cache**: reuse computed keys/values — essential for speed.

### Cost

Long context increases compute cost — APIs charge per token.

## Applications

### Document processing

- **Legal**: analyze contracts, case law.
- **Medical**: process patient records, literature.
- **Financial**: analyze reports, filings.

### Code

- **Codebase understanding**: analyze entire repositories.
- **Refactoring**: modify code across files.

### Research

- **Literature review**: synthesize many papers.
- **Systematic reviews**: process hundreds of studies.

### Agents

- **Long workflows**: maintain state across extended tasks.
- **Memory**: remember conversation history, past interactions.

## Challenges

### Lost in the middle

Models attend to beginning and end of context, miss middle — "lost in the middle" problem.

**Solutions**: reposition important info at beginning/end, hierarchical attention.

### Positional extrapolation

Models trained on short sequences struggle with longer — need techniques like RoPE, ALiBi, position interpolation.

### Cost vs. benefit

Long context is expensive — use only when needed. RAG often more efficient for knowledge retrieval.

## Historical context

- **2017**: Transformer with 512-token context.
- **2019**: Transformer-XL — segment-level recurrence.
- **2020**: Longformer, BigBird — efficient long-context attention.
- **2023**: GPT-4 32k context, Claude 100k context.
- **2024**: Gemini 1M+ context, long-context standard.
- **Present**: long-context active research, 1M+ tokens common.

## References within the treatise

Vaswani et al. (2017); Beltagy et al. (2020) Longformer; Press et al. (2022) ALiBi; Su et al. (2024) RoPE; Dao et al. (2022) Flash Attention; Gu & Dao (2023) Mamba; Hsieh et al. (2024) RULER.

## Complexity analysis: why context length is expensive

### Attention cost derivation

For a sequence of `n` tokens with head dimension `d_h`, standard multi-head attention computes, per head:

```
QK^T : n × n × d_h  multiply-adds  →  O(n²·d_h)
softmax(QK^T/√d_h) V : n × n × d_h →  O(n²·d_h)
```

With `h` heads and model dimension `d = h·d_h`, per layer per token-batch this is `O(n²·d)`. For `n = 128k`, the `n²` term dominates everything: the attention matrix alone for one layer, one head, batch 1, in bf16 is `128k² × 2 bytes ≈ 32 GB` — far beyond any single GPU's memory. This is why **Flash Attention** (Dao et al., 2022) exists: it tiles the computation to avoid materializing the `n × n` matrix, reducing memory to `O(n)` while keeping the same FLOPs, and is memory-bandwidth-bound rather than compute-bound — typically 2–4× faster in practice.

### KV cache math

Autoregressive generation caches keys and values for all previous tokens. Per layer, per token, the cache stores `2` vectors of dimension `d` (one K, one V) — plus per-head layout overhead. For a 70B-class model with `L = 80` layers, `d = 8192`, bf16:

```
KV bytes per token = 2 · L · d · 2 bytes = 2·80·8192·2 = 2.6 MB
For n = 32k context: 32,000 · 2.6 MB ≈ 84 GB
```

This is why long-context inference is KV-cache-bound: a single 32k request can exceed the weights' own footprint in some architectures, and batched serving multiplies it further. Techniques that matter: **GQA/MQA** (share K/V heads across query heads — Llama-2 70B uses GQA-8, cutting KV cache ~8× vs. MHA), **KV cache quantization** (int8/int4), and **paged attention** (OS-style virtual memory for non-contiguous cache blocks, vLLM/PagedAttention).

### Worked example: context vs. throughput

A model serving 1M-token context with `d = 4096`, `L = 32`, bf16: KV per token = `2·32·4096·2 = 512 KB`; a single 1M-token request needs ~512 GB of KV cache — impossible on one node. Realistic deployments cap effective context at what fits: ~100–200k tokens per concurrent request on 8×H100 nodes, less under batching pressure. This arithmetic is why RAG and retrieval remain economically dominant over "just use a bigger window."

## RoPE: derivation and properties

RoPE (Su et al., 2024, building on the Transformer-XL/"RoFormer" line) encodes position by **rotating** query and key vectors in 2D subspaces. For a pair of dimensions `(2i, 2i+1)` treated as a complex number, position `m` applies rotation by angle `m·θ_i` where `θ_i = base^{−2i/d}`:

```
[q_{2i}; q_{2i+1}] → R(m·θ_i) · [q_{2i}; q_{2i+1}]
```

with `R(α) = [[cos α, −sin α], [sin α, cos α]]`.

**Key property — relative position**: the attention score between query at position `m` and key at position `n` depends only on `m − n`:

```
⟨R(mθ)q, R(nθ)k⟩ = q^T R((n−m)θ) k   (rotation matrices compose: R(m)R(−n) = R(m−n))
```

This is *exactly* what attention needs — the score reflects "how far apart" rather than "where absolutely." Consequences:

- **Length extrapolation**: trained at 4k, tested at 32k, positions beyond training range still produce well-defined rotations — though scores degrade because high-frequency dimensions oscillate rapidly at large offsets (this is the "positional interpolation" problem below).
- **Decay with distance**: the effective attention weight naturally attenuates for distant tokens because rotated vectors decorrelate — a soft inductive bias toward locality, similar in spirit to ALiBi but multiplicative rather than additive.
- **No position embeddings to add**: RoPE is applied to q/k inside attention; residual stream carries no position signal, simplifying implementation.

**Base frequency choice**: `base = 10000` (Llama/Qwen default) or `500000` (Llama-3, GPT-NeoX-style). Larger base → lower frequencies → slower decorrelation at long range → better extrapolation but weaker local position discrimination. NTK-aware scaling (below) effectively increases base when extending context.

## Position interpolation and NTK-aware scaling

### Position Interpolation (PI)

Chen et al. (2023): rescale positions so that a sequence of length `L'` maps into the trained range `[0, L)`:

```
pos' = pos · (L / L')
```

All positions compress into the trained window; fine-tune briefly (a few hundred steps on long sequences) and the model adapts. Simple and effective, but compressing positions makes nearby tokens harder to distinguish (all pairwise distances shrink).

### NTK-aware interpolation

Instead of uniformly compressing, **adjust the RoPE base frequency** so high-frequency (short-wavelength) dimensions are preserved while low-frequency ones stretch. The intuition: short-range position resolution matters more than absolute long-range position. Changing `base` from `B` to `B'` rescales all `θ_i`; choosing `B'` via the NTK formula keeps the wavelength ratios consistent while extending range. Practically, models extended via NTK-aware scaling (e.g., to 32k–128k) often need *no* fine-tuning or only light fine-tuning — the rotary structure extrapolates cleanly.

### YaRN

YaRN (Peng et al., 2023) combines NTK-aware scaling with targeted fine-tuning and attention-temperature rescaling for lengths up to ~128k–1M. It ramps dimension-wise interpolation: dimensions with wavelength shorter than the target length are kept at original frequency; longer wavelengths are interpolated. This is currently the most widely used recipe for extending RoPE models.

## Sparse and linear attention: mechanism details

### Longformer / BigBird patterns

- **Sliding window**: each token attends to `w` neighbors on each side (`O(n·w)` cost). Captures local syntax/semantics; misses long-range.
- **Global tokens**: a few designated tokens (e.g., [CLS], or every k-th) attend to and are attended by everything — `O(g·n)` extra cost for `g` globals.
- **Random/strided edges** (BigBird): each token additionally attends to a fixed strided subset and a random subset — provably preserves transformer expressivity (BigBird showed sparse patterns are universal approximators given enough global tokens) while cutting complexity to ~linear.

Production hybrids (Mistral's sliding window + occasional global layers, Gemma-2's local/global alternation, GPT-OSS-style mixtures) typically use window `w = 4096–8192` with global attention every few layers — capturing most long-range benefit at a fraction of full-attention cost.

### Linear attention via kernel feature maps

Softmax attention computes `softmax(QK^T/√d)V`. Linear attention replaces softmax with a feature map `φ` so the computation reorders:

```
standard:  softmax(QK^T)V  — must materialize n×n matrix first
linear:    φ(Q)(φ(K)^T V) / φ(Q)(φ(K)^T 1)
```

Because matrix multiplication is associative, `φ(K)^T V` can be computed first (`d × d` matrix) and reused for every query — total cost `O(n·d²)` instead of `O(n²·d)`. The catch: the kernel approximation `φ(q)·φ(k) ≈ exp(q·k)` is imperfect; softmax's sharp attention is hard to replicate, and pure linear models have historically trailed transformers on recall-intensive tasks. This motivated **hybrid linear attention** (e.g., gated deltanet-style layers, RWKV, Griffin/Hawk in production models) and, more successfully, **SSMs**.

### Mamba: selective state space models

Mamba (Gu & Dao, 2023) replaces attention with a **selective SSM**: a hidden state `h_t ∈ R^d` evolves as

```
h_t = Ā_t · h_{t−1} + B̄_t · x_t
 y_t = C_t · h_t
```

where `Ā_t, B̄_t, C_t` are *input-dependent* (this is the "selective" part — unlike classic SSMs/LSSL, the dynamics are functions of `x_t`, enabling content-aware memory). The recurrence can be computed as a parallel scan in training (`O(n)` work, log-depth parallelism) and as a constant-size recurrent state at inference — **no KV cache at all**, so memory is `O(1)` in context length. Mamba-2 further connects SSMs to attention theory via structured state-space duality. Tradeoff: pure SSMs can lag transformers on in-context learning tasks requiring exact token-level recall; hybrid Mamba-attention models aim to get both.

## Evaluation methodology

### Needle-in-a-haystack protocol

Place a unique fact ("The secret code is 7291") at a controlled depth in a long distractor document; query for it; measure retrieval accuracy over a grid of (context length × depth). The resulting heatmap reveals whether failure is length-driven or position-driven. Modern models score near-perfect on this up to their advertised window — which is why harder benchmarks exist.

### RULER and harder probes

RULER (Hsieh et al., 2024) extends the idea with tasks requiring aggregation over many needles, multi-hop retrieval, and variable tracking — showing that advertised "1M context" models often degrade far below their nominal window on compositional tasks.

### LongBench task taxonomy

Single-doc QA, multi-doc QA, summarization, few-shot learning, code completion, synthetic tasks — each stresses a different aspect (retrieval vs. aggregation vs. generation over long input).

### "Lost in the middle" (Liu et al., 2023)

U-shaped attention: models use beginning and end of context well, middle poorly — even when relevant info sits mid-context. Practical mitigations: place critical instructions/data at the start or end; for many retrieved chunks, order by relevance so the best lands at edges; summarize-and-conquer (hierarchical summarization of long docs before final QA).

## Practical engineering checklist

1. **Choose context size by need**: measure your task's actual context requirement; 4k–32k covers most applications; beyond that, RAG usually wins on cost.
2. **Mind the KV cache**: at serving scale, KV memory often exceeds weights; prefer GQA models and quantized KV.
3. **Match positional scheme to extension plan**: RoPE + NTK/YaRN is the current default; ALiBi remains competitive for shorter contexts.
4. **Test with needles at your real depth distribution** — not just at advertised limits.
5. **Watch inference cost**: attention is quadratic in *prefill* but linear-ish per generated token thanks to caching; long prompts are cheap to process once but every output token attends to all of them.

## Exercises

1. Compute the KV-cache size for a 13B model (`L=40`, `d=5120`, bf16, MHA) at 64k context. Then recompute assuming GQA-4.
2. Show that `⟨R(mθ)q, R(nθ)k⟩` depends only on `m−n`, using rotation composition.
3. Explain why uniform position interpolation degrades local position discrimination, and how YaRN's dimension-wise ramp addresses it.
4. Estimate the FLOPs of attention for `n = 200k`, `d = 4096` vs. a sliding-window attention with `w = 8192`.
5. A model advertises 1M context but fails RULER aggregation tasks at 200k. Diagnose likely causes and propose two fixes.

## Further reading

- Vaswani et al. (2017) — Transformer; Beltagy et al. (2020) — Longformer; Zaheer et al. (2020) — BigBird.
- Press et al. (2022) — ALiBi; Su et al. (2024) — RoFormer/RoPE.
- Chen et al. (2023) — Position Interpolation; Peng et al. (2023) — YaRN.
- Dao et al. (2022) — FlashAttention; Dao & Gu (2024) — Mamba-2.
- Liu et al. (2023) — "Lost in the Middle"; Hsieh et al. (2024) — RULER; Bai et al. (2024) — LongBench.

## Architectural variants worth knowing

### Transformer-XL and segment-level recurrence

Before modern positional tricks, Transformer-XL (Dai et al., 2019) handled long documents by processing text in segments with a **recurrent cache**: hidden states from the previous segment are reused as extended context for the next, giving effective context far beyond the segment size at linear cost. Modern descendants: recurrent-memory transformers and "context memorization" layers in some hybrid models.

### Compressive Transformer

Rae et al. (2020): old attention memories are **compressed** into dense vectors via attention-based compression, stored in a separate memory, and attended alongside raw recent context. Conceptually similar to how humans summarize distant past — lossy but bounded-size memory for unbounded history.

### Ring attention and context parallelism

For training/inference on sequences exceeding single-device memory: **Ring Attention** (Liu et al., 2023) shards the sequence across devices; each device computes attention over its shard while key/value blocks circulate around a ring of GPUs — enabling near-linear scaling of context length with device count. Underlies long-context training runs at frontier labs.

### Streaming / infinite-context designs

Research direction: models that treat context as a stream with bounded memory — e.g., **MemGPT/Letta**-style OS-inspired virtual context management (the LLM explicitly pages information in/out of its context window via tool calls), and **RMT (Recurrent Memory Transformer)** which periodically compresses context into a memory state. These blur the line between long-context models and agentic memory systems.

## Training-data considerations for long context

Models only extrapolate well if training data *contains* the patterns needed at long range:

- **Packed sequences**: training examples concatenated to fill context windows (standard practice) — but packing can create artificial cross-document attention; some models train with document-boundary masking.
- **Synthetic long-context data**: needle-in-haystack-style tasks, multi-hop QA over concatenated documents, "passkey retrieval" — explicit training signals for using distant information.
- **Curriculum by length**: mixing short and long examples throughout training beats length-only phases; models that train exclusively on packed long sequences can degrade on short-context tasks.

## When NOT to use long context

The most common production mistake is treating context window as free. Long context is warranted when:

- The task genuinely requires **simultaneous access** to all information (whole-document reasoning, codebase-wide refactoring, comparing 50 documents).
- Latency budget tolerates the quadratic-ish prefill cost.

It is usually *not* warranted when:

- The need is **lookup** ("what does doc X say about Y") — RAG retrieval is cheaper and often more accurate.
- The context is mostly **irrelevant filler** — attention dilution ("lost in the middle") degrades even retrieval-quality tasks.
- Cost matters: a 500k-token prompt costs ~10–50× a 32k prompt per request at API prices, and KV cache limits concurrency.

The modern pattern: **hierarchical context** — small always-on context (system prompt, recent turns, key facts) + retrieved/loaded detail on demand. This is functionally what agent memory and RAG provide.

## Exercises (continued)

6. Derive the memory for Ring Attention with `n` devices: what fraction of KV cache does each device hold, and what's the communication overhead per layer?
7. Compare sliding-window attention (`w=4096`) vs. full attention at `n=128k` in FLOPs; then discuss what long-range capability is lost and how global layers compensate.
8. A company wants "infinite memory" for a chatbot. Compare three designs: 1M-token context, RAG over conversation history, and MemGPT-style paging — on cost, recall accuracy, and implementation complexity.
9. Explain why packing training sequences can hurt if document boundaries aren't masked, and propose a mitigation.
10. Estimate API cost: 10k requests/day, average 100k-token prompts, 500 output tokens each, at typical frontier-API pricing (~$3/M input, ~$15/M output). Compare against a 32k-context + RAG design.

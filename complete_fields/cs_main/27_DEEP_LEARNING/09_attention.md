---
id: attention
title: "Attention Mechanisms: From Bahdanau to Multi-Head Self-Attention"
domain: deep_learning
subdomain: architectures
abstract: "A comprehensive treatise on attention mechanisms: additive and multiplicative attention, self-attention, multi-head attention, scaled dot-product attention, and the transformer architecture."
keywords: ["attention", "self-attention", "transformer", "multi-head attention", "scaled dot-product", "Bahdanau attention"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Bahdanau, D., Cho, K., & Bengio, Y. (2015). Neural machine translation by jointly learning to align and translate. ICLR 2015."
  - "Vaswani, A. et al. (2017). Attention is all you need. NeurIPS 2017."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/27_DEEP_LEARNING/09_attention.md
document_type: document
last_reviewed: 2026-11-25
---

# Attention Mechanisms

## The problem attention solves

Traditional encoder-decoder models compress entire input sequence into fixed-size context vector — information bottleneck for long sequences. **Attention** allows model to focus on relevant parts of input when generating each output.

## Bahdanau attention (2015)

Additive attention for neural machine translation:

### Architecture

For each output position `t`, compute attention weights over all input positions:

```
e_{t,i} = v^T tanh(W_q h_t + W_k h_i)    (alignment score)
α_{t,i} = softmax(e_{t,i})                (attention weights)
c_t = Σ_i α_{t,i} h_i                      (context vector)
```

where:
- `h_t` = decoder hidden state at time t
- `h_i` = encoder hidden state at position i
- `v, W_q, W_k` = learnable parameters
- `α_{t,i}` = how much attention to input position i
- `c_t` = weighted sum of encoder states

### Intuition

Model learns to "attend" to relevant input words when generating each output word — like human translation looking up words in dictionary.

## Luong attention (2015)

Multiplicative attention — simpler, faster:

```
e_{t,i} = h_t^T W h_i    (dot product)
α_{t,i} = softmax(e_{t,i})
c_t = Σ_i α_{t,i} h_i
```

Variants: global (attend to all positions) vs. local (attend to window).

## Self-attention

Instead of attending to encoder states, attend within same sequence:

```
Attention(Q, K, V) = softmax(QK^T / √d_k) V
```

where:
- `Q` = queries (what we're looking for)
- `K` = keys (what we can match)
- `V` = values (what we return)
- `d_k` = key dimension (scaling factor prevents large dot products)

### Intuition

Each position attends to all positions in sequence, computing weighted sum of values. Captures long-range dependencies directly.

## Multi-head attention

Run multiple attention operations in parallel:

```
MultiHead(Q, K, V) = Concat(head_1, ..., head_h) W^O
where head_i = Attention(QW_i^Q, KW_i^K, VW_i^V)
```

Each head learns different attention pattern:
- Head 1: syntactic relationships.
- Head 2: semantic relationships.
- Head 3: positional relationships.
- etc.

**Benefits**:
- Captures multiple types of relationships simultaneously.
- More expressive than single attention.
- Parallelizable (heads computed independently).

## Scaled dot-product attention

Core attention mechanism in transformers:

```
Attention(Q, K, V) = softmax(QK^T / √d_k) V
```

### Why scale by √d_k?

Dot products grow with dimension `d_k`. For large `d_k`, dot products become large → softmax saturates → gradients vanish. Scaling by `√d_k` keeps dot products in reasonable range.

### Computational complexity

- **Time**: `O(n² · d)` where n = sequence length, d = dimension.
- **Memory**: `O(n²)` for attention matrix.

For long sequences, `O(n²)` is bottleneck — motivates efficient attention variants.

## Transformer architecture

**"Attention Is All You Need"** (Vaswani et al., 2017): encoder-decoder transformer using only attention, no recurrence.

### Encoder

Stack of N identical layers:
1. **Multi-head self-attention**
2. **Add & norm** (residual connection + layer normalization)
3. **Position-wise feed-forward network**
4. **Add & norm**

### Decoder

Stack of N identical layers:
1. **Masked multi-head self-attention** (prevent attending to future)
2. **Add & norm**
3. **Multi-head encoder-decoder attention**
4. **Add & norm**
5. **Position-wise feed-forward network**
6. **Add & norm**

### Positional encoding

Attention is permutation-invariant — need positional information:

```
PE(pos, 2i) = sin(pos / 10000^(2i/d))
PE(pos, 2i+1) = cos(pos / 10000^(2i/d))
```

Added to input embeddings. Alternative: learned positional embeddings, rotary position embeddings (RoPE).

### Feed-forward network

```
FFN(x) = max(0, xW_1 + b_1) W_2 + b_2
```

Two linear transformations with ReLU activation.

## Variants and improvements

### Efficient attention

Reduce `O(n²)` complexity:
- **Sparse attention**: attend to subset of positions.
- **Linear attention**: approximate softmax with kernel trick.
- **Local attention**: attend to window around position.
- **Longformer**: combination of local + global attention.

### Rotary position embeddings (RoPE)

Encode position via rotation in complex space — better extrapolation to longer sequences.

### ALiBi (Attention with Linear Biases)

Add linear bias to attention scores based on distance — no positional embeddings needed, better length extrapolation.

## Applications

### Natural language processing

- **Machine translation**: transformer is standard.
- **Language modeling**: GPT, BERT, T5.
- **Text classification**: sentiment analysis, topic classification.
- **Question answering**: extract answers from context.

### Computer vision

- **Vision Transformer (ViT)**: apply transformer to image patches.
- **Image classification**: ViT competitive with CNNs.
- **Object detection**: DETR, Deformable DETR.

### Other domains

- **Speech recognition**: transformer acoustic models.
- **Time series**: transformer for forecasting.
- **Protein folding**: AlphaFold uses attention.
- **Reinforcement learning**: Decision Transformer.

## Interpretability

### Attention visualization

Visualize attention weights to understand what model focuses on:
- **Word alignment**: which input words attend to which output words.
- **Head specialization**: different heads attend to different patterns.
- **Layer analysis**: early layers attend to syntax, later to semantics.

### Limitations of interpretability

Attention weights don't always correspond to importance — model may use attention for other purposes. Interpretability is partial.

## Computational considerations

### Training cost

Transformers are compute-intensive:
- **Parallelization**: attention computed in parallel across positions.
- **Memory**: `O(n²)` attention matrix for sequence length n.
- **Scaling**: larger models need more compute/data.

### Inference cost

Autoregressive generation is sequential — each token depends on previous. KV caching speeds up inference.

## Historical context

- **2014**: Bahdanau attention for NMT.
- **2015**: Luong attention, attentional mechanisms proliferate.
- **2017**: Transformer architecture — "Attention Is All You Need".
- **2018**: BERT, GPT — transformer-based pretraining.
- **2020+**: Transformers dominate NLP, expand to vision, multimodal.

## References within the treatise

Bahdanau et al. (2015); Luong et al. (2015); Vaswani et al. (2017); Devlin et al. (2019) BERT; Brown et al. (2020) GPT-3; Dosovitskiy et al. (2021) ViT.

## Detailed derivation: scaled dot-product attention

### Setup

Let the input sequence be `X ∈ R^{n×d}` — `n` positions, each a `d`-dimensional vector. We project to queries, keys, and values:

```
Q = X W_Q     K = X W_K     V = X W_V     with W_Q, W_K ∈ R^{d×d_k}, W_V ∈ R^{d×d_v}
```

The attention output is:

```
Attn(Q,K,V) = softmax(QKᵀ / √d_k) · V
```

### Step-by-step for one query

For query vector `q_i` (row `i` of `Q`):

1. **Score**: `s_ij = q_i · k_j / √d_k` for every key `k_j`. This is an unnormalized relevance measure — large when `q_i` and `k_j` point in similar directions.
2. **Normalize**: `α_ij = exp(s_ij) / Σ_l exp(s_il)` — softmax over all keys gives a probability distribution (rows of the attention matrix sum to 1).
3. **Aggregate**: `o_i = Σ_j α_ij v_j` — a convex combination of value vectors, weighted by relevance.

### Why the 1/√d_k scaling matters

If entries of `q` and `k` are independent zero-mean unit-variance, then `q·k` has variance `d_k`. For `d_k = 512`, scores have std ≈ 22.6 — softmax saturates to a near-one-hot distribution, gradients through softmax vanish (`∂softmax/∂s → 0` at extremes), and training stalls. Dividing by `√d_k` restores unit variance. This was verified empirically in the transformer paper: removing the scale degraded BLEU noticeably on WMT tasks.

### Computational anatomy

For `n` tokens, `d_k = d_v = d`:

| Step | Operation | FLOPs |
|---|---|---|
| Projections | 3 matmuls `n×d×d` | `3nd²` |
| Scores | `QKᵀ` | `n²d` |
| Softmax | row-wise | `O(n²)` |
| Weighted sum | `αV` | `n²d` |
| Output proj | `n×d×d` | `nd²` |

Total ≈ `4nd² + 2n²d`. The `n²` terms dominate for long sequences: at `n = 8192, d = 4096`, the score/aggregate terms are ~137 GFLOP per head per layer — the core motivation for efficient-attention research.

## Masking and causality

### Padding mask

Batch sequences are padded to equal length; padded positions must not be attended to. Implementation: add `-∞` to score columns of pad keys before softmax — `exp(-∞) = 0` gives them exactly zero weight.

### Causal (look-ahead) mask

Decoder self-attention must prevent position `i` from seeing positions `j > i`. Add a lower-triangular mask of `-∞` above the diagonal:

```
scores_masked[i,j] = s_ij        if j ≤ i
                   = -∞          if j > i
```

This makes the attention matrix lower-triangular — position `i`'s output depends only on positions `≤ i`, preserving autoregressive factorization `p(x) = Π p(x_i | x_{<i})`.

## Multi-head attention: formal view

With `h` heads of dimension `d_k = d/h`:

```
head_i = Attn(XW_i^Q, XW_i^K, XW_i^V)
MultiHead = Concat(head_1..head_h) W^O
```

Each head sees a different `d/h`-dimensional projection — a learned low-rank decomposition of the full attention. Empirically heads specialize: some track syntactic dependencies, some positional proximity, some copy behavior. The concatenation costs `h·d_k = d` output dims, then `W^O ∈ R^{d×d}` mixes them — total parameters `4d²` same as single-head attention, so multi-head is "free" expressiveness.

## Positional information: a taxonomy

| Method | Mechanism | Strengths | Weaknesses |
|---|---|---|---|
| Sinusoidal PE (Vaswani) | Fixed sin/cos added to embeddings | Simple, extrapolates moderately | Fixed, not learned |
| Learned PE | Embedding table per position | Flexible | Hard length cap at train max |
| RoPE | Rotate q,k by position-dependent angle | Relative-position aware, strong extrapolation | Implementation complexity |
| ALiBi | Add `-c·|i-j|` bias to scores | No position params, length extrapolation | Bias-only position signal |
| NoPE | None | Works in deep nets via causal masking | Weak for absolute position tasks |

RoPE details: for dimension pair `(2i, 2i+1)`, apply rotation by angle `θ_i · pos` where `θ_i = 10000^{-2i/d}`. The dot product `q_i^T k_j` then depends only on `i - j` — relative position emerges naturally, which is why RoPE became standard in Llama/Mistral-style models.

## Inference-time attention: KV cache

Autoregressive generation recomputes attention over the full prefix each step — `O(n²)` total. The **KV cache** stores past keys and values:

```
# Step t: only compute q_t, k_t, v_t for the new token
scores = q_t · K_cacheᵀ / √d_k        # K_cache ∈ R^{t×d_k}
α = softmax(scores)
o_t = α · V_cache
K_cache.append(k_t); V_cache.append(v_t)
```

This reduces per-step cost from `O(t·d)` recompute to `O(d)` for projections plus `O(t·d_k)` for the score — but memory grows linearly with context: a 70B model with 80 layers, GQA, and 128k context still needs tens of GB of KV cache, motivating paged attention (vLLM) and KV quantization.

## Efficient attention variants

- **FlashAttention** (Dao et al., 2022): IO-aware exact attention — tiles the computation to fit SRAM, avoiding materializing the `n×n` matrix in HBM. Same math, 2–4× wall-clock speedup, enables longer contexts.
- **Linear attention**: replace softmax with a kernel feature map `φ(q)·φ(k)` so `Σ_j φ(q_i)φ(k_j)ᵀ v_j` can be computed as `(Σ_j φ(k_j)ᵀ v_j)` first — `O(n)` instead of `O(n²)`. Used in RetNet, gated linear attention, and Mamba-adjacent designs.
- **Sparse/long-range**: Longformer (local window + global tokens), BigBird (random + window + global), block-sparse patterns.
- **Sliding-window attention**: Mistral-style fixed window (e.g., 4096) with occasional global layers — near-linear scaling.

## Multi-query and grouped-query attention

Standard MHA stores `h` key/value heads — the KV cache scales with `h`. **MQA** (Shazeer, 2019) shares one K/V head across all query heads — `h×` smaller cache, slight quality cost. **GQA** (Ainslie et al., 2023) groups query heads (e.g., 8 query heads → 4 KV groups) — the Llama-2/3 compromise. This is now the default in production LLMs for inference memory reasons.

## Worked example: attention as soft dictionary lookup

Sequence: `["The", "animal", "didn't", "cross", "the", "street", "because", "it", "was", "too", "tired"]`. For the token `"it"` (position 7), attention should place high weight on `"animal"` — the entity `it` refers to. In a trained model, `q_it` aligns with `k_animal` (both encode "singular animal entity"), producing a large score; softmax concentrates weight there; `v_animal` carries the entity's features forward. This is the mechanistic picture behind induction-head and copy-head behavior documented in transformer interpretability work.

## Exercises

1. Implement scaled dot-product attention in NumPy; verify rows of `α` sum to 1 and reproduce the `1/√d_k` necessity by training a tiny model with and without scaling.
2. Derive the FLOP count for multi-head attention with `h = 8, d = 512, n = 1024` and identify which term dominates.
3. Implement causal masking and confirm an autoregressive model cannot attend to future tokens (check `α[i,j] = 0` for `j > i`).
4. Implement KV caching for incremental decoding and measure the speedup vs. full recompute at sequence lengths 128, 512, 2048.
5. Explain why softmax attention weights always form a convex combination, and what that implies about the output `o_i` relative to the value vectors.
6. Research FlashAttention's tiling strategy and explain how it avoids the `O(n²)` memory bottleneck without approximation.

## Attention variants beyond scaled dot-product

### Additive vs. multiplicative

Bahdanau's additive score `vᵀtanh(W_q q + W_k k)` is more expressive than the dot product `q·k` — it can learn arbitrary similarity functions — but costs an extra matmul and nonlinearity per pair. The dot product won on speed and scalability; modern "gated attention" variants (e.g., in some efficient transformers) reintroduce a learned gate on values.

### Relative position representations

Shaw et al. (2018) add learned embeddings of `clip(j-i, -k, k)` to the keys — the model sees *how far* each key is, not just content. This improved machine translation before RoPE/ALiBi became standard.

### Local vs. global attention

- **Local (sliding window)**: each query attends only to `w` neighboring keys — `O(n·w)` cost. Mistral uses `w = 4096` with a few global layers.
- **Global tokens**: a few designated positions (e.g., `[CLS]`, sentence starts) attend to everything — Longformer/BigBird pattern that preserves long-range connectivity cheaply.
- **Dilated/sparse patterns**: attend to every `k`-th position plus local window — logarithmic connectivity.

### Cross-attention vs. self-attention

- **Self-attention**: `Q = K = V = X` — within-sequence mixing (encoder blocks, decoder masked blocks).
- **Cross-attention**: `Q` from decoder, `K,V` from encoder — the bridge that lets generation condition on input (translation, captioning, multimodal fusion).

## The transformer block: a closer look

```
# Pre-norm transformer block (modern standard)
x = x + MultiHeadAttention(LayerNorm(x))
x = x + FFN(LayerNorm(x))
```

Pre-norm (norm before the sublayer) trains more stably at depth than the original post-norm; most modern LLMs use pre-norm with RMSNorm (a simplified LayerNorm without mean-centering). The residual stream carries information through all layers unimpeded — a key reason very deep transformers train at all.

## Induction heads and in-context learning

Interpretability research (Olsson et al., 2022) identified **induction heads**: attention heads that implement the pattern `[A][B] ... [A] → predict [B]` — the mechanism behind in-context learning and few-shot prompting. A two-layer circuit suffices: layer 1's previous-token head copies `[A]`'s successor info, layer 2's induction head matches `[A]` and retrieves `[B]`. This is currently the best mechanistic account of why scaling transformers produces emergent few-shot ability.

## Complexity landscape summary

| Variant | Time | Memory | Quality | Use case |
|---|---|---|---|---|
| Full MHA | `O(n²d)` | `O(n²)` | best | ≤8k context |
| FlashAttention | `O(n²d)` | `O(n)` IO-aware | identical | long context, speed |
| Sliding window | `O(nwd)` | `O(nw)` | near-full | Mistral-style LLMs |
| Linear attention | `O(nd²)` | `O(d²)` | slightly worse | infinite streams |
| Sparse (Longformer) | `O(n·w·d)` | `O(n·w)` | good | documents |

## Exercises (continued)

7. Implement rotary position embeddings and verify that `q_i·k_j` depends only on `i - j` for a toy 2-D case.
8. Implement grouped-query attention and measure KV-cache memory reduction vs. full MHA at `h = 32, kv_heads = 8`.
9. Build a minimal transformer decoder block in NumPy; verify causal masking produces identical outputs to a naive loop over positions.
10. Research and explain FlashAttention's online softmax: how does it compute exact attention without storing the full `n×n` matrix?

## Attention in the broader architecture landscape

Attention is now a general-purpose mixing operator far beyond text:

- **Vision**: ViT patches → self-attention; DETR uses cross-attention for detection queries; SegFormer and Twins fuse conv and attention.
- **Multimodal**: CLIP aligns image and text via contrastive loss (not attention per se), but BLIP, Flamingo, and LLaVA use cross-attention to fuse modalities.
- **Graphs**: graph transformers replace message-passing with attention over node sets — Graphormer adds structural/edge encodings.
- **Recommendation/systems**: DIN (Deep Interest Network) uses attention to weight user-history items per candidate — the same mechanism as scaled dot-product applied to user behavior.

The common thread: anywhere a model must weigh variable-size sets of inputs by relevance, attention is the default primitive.

## Numerical and implementation details

- **Softmax stability**: subtract `max_j s_ij` before `exp` — standard log-sum-exp trick, prevents overflow.
- **fp16/bf16**: attention scores in half precision can overflow for long sequences; FlashAttention and modern kernels accumulate in fp32 internally.
- **Head dimension**: typically 64–128 per head; smaller dims reduce `d_k` and thus the softmax saturation problem but limit per-head expressiveness.
- **Dropout on attention weights**: applied to `α` before multiplying by `V` — regularizes by randomly zeroing attention links during training.

## Exercises (continued)

11. Implement multi-head attention with `h = 8` and verify the concatenated output dimension equals `d_model`.
12. Add sinusoidal positional encodings to a minimal transformer and confirm the model can distinguish token order (test with permuted inputs).
13. Implement local sliding-window attention with window `w = 4` on a sequence of length 16; verify each position attends to at most 4 neighbors.
14. Measure the memory footprint of the attention matrix at `n = 4096, d_k = 64` in fp32 — how does FlashAttention's tiling avoid materializing it?

## Further reading

- Vaswani et al. (2017), *Attention Is All You Need* — the transformer paper.
- Bahdanau et al. (2015), *Neural machine translation by jointly learning to align and translate* — additive attention origin.
-Luong et al. (2015), *Effective approaches to attention-based neural machine translation* — multiplicative attention.
- Shaw et al. (2018), *Self-attention with relative position representations* — relative position embeddings.
- Dao et al. (2022), *FlashAttention* — IO-aware exact attention.
- Ainslie et al. (2023), *GQA: Training Generalized Multi-Query Transformer Models* — grouped-query attention.

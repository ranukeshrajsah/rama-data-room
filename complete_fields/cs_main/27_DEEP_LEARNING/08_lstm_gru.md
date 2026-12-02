---
id: lstm-gru
title: "LSTM and GRU: Gated Recurrent Units for Long-Term Dependency Modeling"
domain: deep_learning
subdomain: architectures
abstract: "A detailed treatise on LSTM and GRU architectures: gating mechanisms, cell states, forget/input/output gates, and their advantages over vanilla RNNs for long sequences."
keywords: ["LSTM", "GRU", "gated recurrent unit", "long short-term memory", "sequence modeling", "vanishing gradients"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Hochreiter, S. & Schmidhuber, J. (1997). Long short-term memory. Neural Computation, 9(8), 1735–1780."
  - "Cho, K. et al. (2014). Learning phrase representations using RNN encoder-decoder for statistical machine translation. EMNLP 2014."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/27_DEEP_LEARNING/08_lstm_gru.md
document_type: document
last_reviewed: 2026-11-25
---

# LSTM and GRU

## The vanishing gradient problem

Vanilla RNNs fail on long-term dependencies because gradients vanish exponentially through time:

```
∂L/∂h_1 = ∂L/∂h_T · Π_{t=2}^T (∂h_t/∂h_{t-1})
```

If eigenvalues of Jacobian `∂h_t/∂h_{t-1}` < 1, gradient → 0 for early time steps.

**LSTM** (Long Short-Term Memory) and **GRU** (Gated Recurrent Unit) solve this via **gating mechanisms** that control information flow.

## LSTM architecture

LSTM introduces a **cell state** `C_t` that acts as memory, separate from hidden state `h_t`. Gates control what information is stored, forgotten, and output.

### Gates

All gates use sigmoid activation `σ` to produce values in [0,1] — controlling information flow.

#### Forget gate

Decides what information to discard from cell state:

```
f_t = σ(W_f · [h_{t-1}, x_t] + b_f)
```

`f_t` ∈ [0,1]: 0 = completely forget, 1 = completely keep.

#### Input gate

Decides what new information to store:

```
i_t = σ(W_i · [h_{t-1}, x_t] + b_i)     (input gate)
C̃_t = tanh(W_C · [h_{t-1}, x_t] + b_C)   (candidate cell state)
```

#### Cell state update

```
C_t = f_t ⊙ C_{t-1} + i_t ⊙ C̃_t
```

Forget old info, add new info.

#### Output gate

Decides what to output:

```
o_t = σ(W_o · [h_{t-1}, x_t] + b_o)
h_t = o_t ⊙ tanh(C_t)
```

### Information flow

```
Cell state C_t: long-term memory, additive updates (gradients flow easily)
Hidden state h_t: short-term memory, output at each step
Gates: control information flow (sigmoid activations)
```

### Why LSTM works

- **Additive cell state**: gradients flow through cell state without vanishing (no repeated multiplication).
- **Gates**: learn what to remember/forget — selective memory.
- **Constant error carousel**: cell state can maintain information over long periods.

## GRU architecture

GRU is simplified LSTM with fewer gates:

### Gates

#### Update gate

Controls how much past information to keep:

```
z_t = σ(W_z · [h_{t-1}, x_t] + b_z)
```

#### Reset gate

Controls how much past information to forget:

```
r_t = σ(W_r · [h_{t-1}, x_t] + b_r)
```

#### Candidate hidden state

```
h̃_t = tanh(W · [r_t ⊙ h_{t-1}, x_t] + b)
```

#### Hidden state update

```
h_t = (1 - z_t) ⊙ h_{t-1} + z_t ⊙ h̃_t
```

### GRU vs. LSTM

| Aspect | LSTM | GRU |
|--------|------|-----|
| Gates | 3 (forget, input, output) | 2 (update, reset) |
| Cell state | Separate C_t | Merged into h_t |
| Parameters | More | Fewer |
| Performance | Slightly better on some tasks | Comparable, faster |
| Interpretability | More interpretable | Simpler |

GRU often performs comparably to LSTM with fewer parameters — preferred for resource-constrained applications.

## Training considerations

### Gradient clipping

Essential to prevent exploding gradients:

```
if ||∇L|| > threshold:
    ∇L ← ∇L · threshold/||∇L||
```

Common threshold: 1.0-5.0.

### Learning rate

Typically smaller than feedforward networks: 0.001-0.01 for Adam.

### Sequence length

For very long sequences:
- Truncate to manageable length (100-500 steps).
- Use attention mechanism (transformers).
- Process in chunks with state carryover.

### Dropout

Apply between layers, not within recurrence. Variational dropout (same mask across time) works better.

## Applications

### Natural language processing

- **Machine translation**: encoder-decoder LSTM/GRU (before transformers).
- **Language modeling**: predict next word.
- **Text classification**: sentiment analysis.
- **Named entity recognition**: sequence labeling.

### Speech recognition

- **Acoustic modeling**: audio features → phonemes.
- **Speech synthesis**: text → audio.

### Time series

- **Stock prediction**: financial forecasting.
- **Weather forecasting**: meteorological prediction.
- **Energy demand**: consumption forecasting.

### Video analysis

- **Action recognition**: classify actions in video.
- **Video captioning**: generate descriptions.

## Bidirectional LSTM/GRU

Process sequence in both directions:

```
Forward: x_1 → x_2 → ... → x_T
Backward: x_T → x_{T-1} → ... → x_1
```

Concatenate hidden states for output. Captures future context — useful when entire sequence available.

## Encoder-decoder architecture

Standard for sequence-to-sequence tasks (translation, summarization):

**Encoder**: processes input sequence, produces context vector.
**Decoder**: generates output sequence conditioned on context.

```
Input sequence → Encoder LSTM → Context vector → Decoder LSTM → Output sequence
```

**Limitation**: fixed-size context vector bottleneck — addressed by attention mechanism (see transformer treatise).

## LSTM/GRU vs. Transformers

| Aspect | LSTM/GRU | Transformer |
|--------|----------|-------------|
| Parallelization | Sequential | Parallel |
| Long-range deps | Good (gates) | Excellent (attention) |
| Training speed | Slow (sequential) | Fast (parallel) |
| Memory | Fixed hidden state | Attention over all positions |
| Scalability | Limited | Scales well |
| Current usage | Specific tasks | Dominant for NLP |

Transformers have largely replaced LSTM/GRU for NLP, but LSTM/GRU still used for:
- Real-time/streaming applications.
- Resource-constrained devices.
- Specific time series tasks.

## Interpretability

### Gate activations

Visualize gate values over time:
- Forget gate ≈ 1: remembering information.
- Forget gate ≈ 0: forgetting information.
- Input gate ≈ 1: storing new information.

Provides some interpretability of what network remembers/forgets.

### Cell state visualization

Cell state `C_t` shows long-term memory content over time.

## Historical context

- **1997**: LSTM introduced by Hochreiter & Schmidhuber.
- **2014**: GRU introduced by Cho et al.
- **2014-2017**: LSTM/GRU dominate NLP (machine translation, speech recognition).
- **2017**: Transformer architecture introduced — begins replacing RNNs.
- **Present**: LSTM/GRU still used but transformers dominant.

## References within the treatise

Hochreiter & Schmidhuber (1997); Cho et al. (2014); Gers & Schmidhuber (2000) LSTM forget gate; Graves (2013) speech recognition; Goodfellow, Bengio & Courville (2016).

## Detailed derivation: how LSTM gates preserve gradients

### The cell-state path

Unroll the cell-state recursion `C_t = f_t ⊙ C_{t-1} + i_t ⊙ C̃_t` over `τ` steps. If gates and candidate values were frozen, the dependence of `C_{t+τ}` on `C_t` is the diagonal matrix `Π_{k=1}^{τ} diag(f_{t+k})`. Because `f ∈ [0,1]` element-wise and the gate is *learned*, the network can set `f ≈ 1` for dimensions carrying long-term information — making the product ≈ identity rather than exponentially decaying. Contrast with the vanilla RNN where the recurrence matrix `W_hh` is fixed by training and its singular values determine decay for *all* dimensions uniformly.

### Gate activation functions

Sigmoid `σ(x) = 1/(1+e^{-x})` gives smooth [0,1] gates. Its derivative `σ'(x) = σ(x)(1-σ(x))` is largest at 0 and vanishes at saturation — gates that are confidently open or closed receive little gradient, which stabilizes decisions once learned but slows early learning. Some variants replace sigmoid with hard sigmoid or use `tanh`-scaled gates; the original formulation remains standard.

### Candidate cell state `C̃_t`

`tanh` bounds the candidate to `(-1, 1)`, preventing cell-state magnitude from exploding under additive accumulation. This bound is essential: without it, repeated `i_t ⊙ C̃_t` additions could grow `C_t` without limit.

## LSTM variants and extensions

### Peephole connections (Gers & Schmidhuber, 2000)

Allow gates to look at the current cell state:

```
f_t = σ(W_f · [h_{t-1}, x_t, C_{t-1}] + b_f)
i_t = σ(W_i · [h_{t-1}, x_t, C_{t-1}] + b_i)
o_t = σ(W_o · [h_{t-1}, x_t, C_t] + b_o)
```

Small but consistent improvements on some tasks; adds `3·hidden` parameters per gate connection.

### Coupled-input-forget LSTM

Set `i_t = 1 - f_t` — one fewer gate. Motivated by the observation that remembering and forgetting are complementary; works comparably with fewer parameters.

### GRU design rationale

GRU merges the cell state and hidden state. The update gate `z_t` interpolates between old state `h_{t-1}` and candidate `h̃_t`; the reset gate `r_t` controls how much of `h_{t-1}` enters the candidate computation. Intuitively: `r_t ≈ 0` makes the unit behave like a feedforward network on `x_t` alone (forget context); `r_t ≈ 1, z_t ≈ 0` copies the old state forward (pure memory). This two-knob control approximates LSTM's three gates with ~25% fewer parameters.

## Pseudocode: LSTM cell

```
def lstm_step(x_t, h_prev, C_prev, W, b):
    combined = concat(h_prev, x_t)              # [h;x]
    f = sigmoid(W_f @ combined + b_f)           # forget gate
    i = sigmoid(W_i @ combined + b_i)           # input gate
    o = sigmoid(W_o @ combined + b_o)           # output gate
    c_tilde = tanh(W_c @ combined + b_c)        # candidate
    C_t = f * C_prev + i * c_tilde              # cell update
    h_t = o * tanh(C_t)                         # hidden output
    return h_t, C_t
```

```
def gru_step(x_t, h_prev, W, b):
    combined = concat(h_prev, x_t)
    z = sigmoid(W_z @ combined + b_z)           # update gate
    r = sigmoid(W_r @ combined + b_r)           # reset gate
    h_tilde = tanh(W_h @ concat(r * h_prev, x_t) + b_h)
    h_t = (1 - z) * h_prev + z * h_tilde
    return h_t
```

## Encoder-decoder with attention: the bridge to transformers

The fixed context vector bottleneck of seq2seq LSTMs was solved by **Bahdanau attention** (2015): at each decoder step, compute alignment scores over all encoder hidden states and take a weighted sum as an additional input. This let the decoder "look back" at relevant source positions, dramatically improving long-sentence translation. Luong attention simplified the scoring to a dot product. These mechanisms are the direct ancestors of transformer self-attention — the companion attention treatise covers the full derivation.

## Worked example: gate values on a memory task

Consider copying task: sequence `x_1...x_T` must be reproduced at output. An LSTM trained on this learns:

- During input phase: `i_t ≈ 1`, `C̃_t ≈ x_t` (write each token into cell state), `f_t ≈ 1` (retain all previous).
- During output phase: `o_t ≈ 1`, `f_t` selectively erases positions already emitted, `i_t ≈ 0` (no new writes).

Gate activation plots over time show characteristic block structure — interpretable evidence that the network learned an explicit memory buffer. This is one of the clearest demonstrations of LSTM's selective memory in the literature (Graves et al., 2014, on handwriting generation showed similar gate specialization).

## Numerical considerations

- **Gradient clipping**: threshold 1–5 on global norm is standard; LSTMs can still explode via the `W_hh` recurrent path even though the cell path is stable.
- **Initialization**: orthogonal initialization of `W_hh` preserves norm through recurrence; for LSTM, initializing forget-gate bias to a positive value (~1.0) encourages long memory by default — a widely used trick.
- **CuDNN vs. naive**: framework LSTM implementations fuse the four gate matmuls into one GEMM — roughly 4× faster than naive loops.
- **Sequence packing**: for variable-length batches, pack sequences and mask states at boundaries — avoids padding waste.

## LSTM/GRU in modern pipelines

- **On-device ASR**: QuartzNet/RNNT-style models and small LSTMs still power wake-word and low-latency transcription.
- **Time-series forecasting**: N-BEATS, N-HiTS, and simple LSTM baselines remain competitive on tabular temporal data where transformers overfit.
- **Bioinformatics**: early protein structure predictors (pre-AlphaFold) used bidirectional LSTMs for per-residue labeling.
- **Hybrid tokenizers/models**: some efficiency-focused LLMs use short convolutions or recurrent layers for the bulk of computation with attention only at intervals.

## Exercises

1. Implement LSTM and GRU cells in NumPy; verify parameter counts differ by ~25% for hidden size 128.
2. Train a character-level LSTM on a tiny corpus; visualize forget/input gate activations for a repeated-pattern sentence.
3. Implement the forget-gate-bias initialization trick and measure time-to-learn on a copy task of length 50.
4. Compare LSTM vs. GRU vs. vanilla RNN on the adding problem (sequences of random numbers with two marked positions) at lengths 50, 100, 200.
5. Derive the gradient of `C_T` with respect to `C_0` for an LSTM assuming all gates fixed at 1; explain why this differs from the RNN case.
6. Research and summarize the "hierarchical multiscale RNN" or clockwork RNN idea for very long sequences.

## Gate interpretability in practice

Visualizing gate activations is the most direct window into LSTM internals:

- **Forget gate ≈ 1 sustained**: the unit is holding information — look for this pattern on delimiter tokens, sentence boundaries, or topic shifts.
- **Input gate spikes**: moments of writing — typically coincide with content words or numerals.
- **Output gate modulation**: controls when memory is read out — often anti-correlated with forget (read then clear).
- **Cell state magnitude**: `|C_t|` tracks accumulated information; near-zero regions indicate the unit is idle.

In practice, individual units specialize — some act as "quote markers," others as "counting" or "delimiter detection." This interpretability is a genuine advantage over transformers, whose distributed representations are harder to localize.

## Seq2seq attention recap

The attention mechanism that bridged RNNs and transformers:

```
# Decoder step t, encoder states h_1..h_S
score_i = vᵀ tanh(W_q · s_t + W_k · h_i)   # alignment score
α_i = softmax(score_i)                     # attention weights
c_t = Σ_i α_i · h_i                        # context vector
s_{t+1} = LSTM([y_t, c_t], s_t)            # decoder consumes context
```

The decoder state `s_t` queries each encoder position; high `α_i` means "this source word matters for the next output word." For translation, attention weights visibly align source and target words — the famous alignment plots from Bahdanau et al. (2015).

## Numerical stability and edge cases

- **Cell state drift**: additive updates can slowly grow `|C_t|`; gradient clipping on `C` (not just `h`) helps on very long sequences.
- **Gate saturation**: sigmoid gates saturate → zero gradient → frozen decisions. Leaky sigmoid or `tanh`-scaled gates mitigate.
- **Forget-gate bias init**: `b_f = 1.0` at init gives `σ(1) ≈ 0.73` — a bias toward remembering, which helps long tasks early in training.
- **Sequence bucketing**: sort by length and batch similar lengths — reduces padding waste ~3× on variable-length corpora.

## GRU vs. LSTM: when each wins

Empirically the two are close, but patterns emerge:

- **GRU**: slightly better on smaller datasets and shorter sequences; fewer parameters → less overfitting; faster per-step.
- **LSTM**: better on tasks requiring precise long-term storage (copy tasks, counting); the separate cell state gives finer control.
- **Both**: lose to transformers on most NLP benchmarks at scale; remain competitive on resource-constrained or streaming tasks.

## Exercises (continued)

7. Visualize forget-gate activations for an LSTM trained on a copy task; identify which units act as "memory holders."
8. Implement attention over encoder states in a seq2seq LSTM and verify alignment weights correlate with word alignments on a tiny translation pair.
9. Compare wall-clock training time of LSTM vs. GRU at hidden sizes 128, 256, 512 — does the parameter advantage translate to speed?
10. Derive the gradient of the cell state `C_T` w.r.t. an early gate `f_k` and explain why the forget gate can learn to preserve information.

## LSTM/GRU vs. modern sequence models: a decision framework

| Scenario | Best choice | Reason |
|---|---|---|
| Long document NLP | Transformer | Parallel training, global attention |
| Streaming speech/ASR | LSTM/GRU or RNN-T | O(1) state, causal, low latency |
| Real-time control | Small LSTM/GRU | Deterministic timing, tiny footprint |
| Irregular time series | Neural ODE / CT-RNN | Continuous-time dynamics |
| Very long sequences (1M+) | Mamba/S4 | Linear-time recurrence, parallel scan |
| Resource-constrained edge | GRU | Fewest parameters of the gated family |
| Copy/counting tasks | LSTM | Explicit cell state excels |
| Baseline before transformers | BiLSTM | Strong, well-understood reference |

## Training recipe summary

A practical LSTM/GRU training configuration:

```
optimizer:   Adam, lr=1e-3 (or SGD+momentum 0.9, lr=1e-2)
schedule:    reduce on plateau or cosine
clip:        global norm 5.0
init:        orthogonal W_hh; forget bias +1.0 (LSTM)
dropout:     0.2–0.5 between layers (variational preferred)
batch:       32–128, length-sorted
hidden:      128–512, 1–3 layers
bidirectional: when full sequence available
```

## Theoretical status

LSTMs occupy an interesting theoretical niche: they are provably capable of learning long-term dependencies (the constant error carousel gives constant-gradient paths), they are Turing-complete in principle (with infinite precision and unbounded layers — Siegelmann & Sontag, 1995), and they remain the simplest architecture with a clear mechanistic account of memory. Transformers surpassed them on empirical benchmarks, not on any proven theoretical limitation — the field's preference is for parallelizability and scale, not capability.

## Further reading

- Olah, *Understanding LSTM Networks* — the definitive visual walkthrough of gate mechanics.
- Gers, Schmidhuber & Cummins (2000), *Learning to forget* — the forget-gate addition.
- Chung et al. (2014), *Empirical evaluation of gated recurrent neural networks* — the GRU paper's comparison study.
- Gers & Schmidhuber (2001), *LSTM recurrent networks learn simple context-free and context-sensitive languages* — theoretical capability results.
- Kolen & Kremer (2000), *Recurrent networks with alternating optimization* — convergence analysis for RNN training.

## Summary: what makes gated RNNs work

The LSTM and GRU solved the vanishing-gradient problem not by eliminating recurrence but by *re-engineering the gradient path*. The vanilla RNN forces all information through a fixed recurrent matrix `W_hh`, so gradient decay is determined by `W_hh`'s spectral properties for every dimension uniformly. Gated architectures introduce learnable, element-wise control over information flow: the LSTM's additive cell state provides a constant-gradient highway when `f_t ≈ 1`, while the GRU's update/reset gates approximate the same control with fewer parameters. Both retain the sequential, O(1)-memory-per-step efficiency that made recurrence attractive — and both remain the right tool when the application demands streaming, causal, or memory-constrained sequence processing, even as transformers dominate offline benchmarks.

The practical takeaway for practitioners: reach for LSTM when the task involves precise long-range storage or counting; reach for GRU when parameter efficiency matters and sequences are moderate; and reach for a transformer when you have the compute and data to exploit parallel training and global attention. The gated RNN family is not obsolete — it is specialized, and its niche (real-time, edge, streaming, and resource-constrained deployment) is permanent. Understanding *why* the gates work — the additive cell path, the learned forget behavior, the bounded candidate state — is what separates rote application of these architectures from principled sequence-model design.

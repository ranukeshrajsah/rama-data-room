---
id: rnns
title: "Recurrent Neural Networks: Sequence Modeling and Temporal Dependencies"
domain: deep_learning
subdomain: architectures
abstract: "A detailed treatise on recurrent neural networks: hidden state dynamics, backpropagation through time, vanilla RNN limitations, and applications in sequence modeling."
keywords: ["RNN", "recurrent neural network", "sequence modeling", "temporal dependencies", "hidden state", "BPTT"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Rumelhart, D. E., Hinton, G. E., & Williams, R. J. (1986). Learning representations by back-propagating errors. Nature, 323, 533–536."
  - "Elman, J. L. (1990). Finding structure in time. Cognitive Science, 14(2), 179–211."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/27_DEEP_LEARNING/07_rnns.md
document_type: document
last_reviewed: 2026-11-25
---

# Recurrent Neural Networks

## Sequence modeling problem

Many tasks involve sequences: text, speech, time series, video. Standard feedforward networks process fixed-size inputs independently — they can't handle variable-length sequences or temporal dependencies.

**Recurrent neural networks (RNNs)** process sequences by maintaining a **hidden state** that carries information across time steps.

## RNN architecture

### Hidden state dynamics

At each time step `t`:

```
h_t = σ(W_hh h_{t-1} + W_xh x_t + b_h)
y_t = σ(W_hy h_t + b_y)
```

where:
- `h_t` = hidden state at time t (memory)
- `x_t` = input at time t
- `y_t` = output at time t
- `W_hh` = hidden-to-hidden weights
- `W_xh` = input-to-hidden weights
- `W_hy` = hidden-to-output weights
- `σ` = activation function (tanh, ReLU)

The hidden state `h_t` summarizes all previous inputs — acts as memory.

### Unrolling in time

RNN can be viewed as deep network unrolled over time:

```
x_1 → [RNN] → h_1 → y_1
x_2 → [RNN] → h_2 → y_2
x_3 → [RNN] → h_3 → y_3
...
```

Same weights shared across time steps — parameter efficient for sequences.

## Backpropagation through time (BPTT)

Training RNNs requires computing gradients through time — essentially backpropagation on unrolled network.

### Forward pass

Compute hidden states and outputs for all time steps, store for backward pass.

### Backward pass

Compute gradients w.r.t. weights by propagating backward through time:

```
∂L/∂W_hh = Σ_t (∂L/∂h_t) (∂h_t/∂h_{t-1}) ... (∂h_1/∂W_hh)
```

The gradient involves products of Jacobian matrices `∂h_t/∂h_{t-1}` across time steps.

### Vanishing/exploding gradients

For long sequences, gradient involves product of many Jacobian matrices:

- **Vanishing**: if eigenvalues < 1, gradient → 0 → early time steps don't learn.
- **Exploding**: if eigenvalues > 1, gradient → ∞ → unstable training.

This is the fundamental limitation of vanilla RNNs for long-term dependencies.

## Variants of RNNs

### Vanilla RNN

Simple recurrence, suffers from vanishing gradients.

### Bidirectional RNN (BiRNN)

Process sequence in both directions:
- Forward RNN: processes `x_1, x_2, ..., x_T`
- Backward RNN: processes `x_T, x_{T-1}, ..., x_1`
- Concatenate hidden states for output.

Captures future context, useful for tasks where entire sequence available (not real-time).

### Deep RNN

Stack multiple RNN layers:

```
Input → RNN_1 → RNN_2 → ... → RNN_L → Output
```

Learns hierarchical temporal features. Each layer processes output of previous layer.

### Echo state networks (ESN)

Reservoir computing: random fixed recurrent connections, only train output layer. Efficient training but limited capacity.

## Applications

### Natural language processing

- **Language modeling**: predict next word.
- **Machine translation**: encode source, decode target.
- **Text classification**: sentiment analysis, topic classification.
- **Named entity recognition**: identify entities in text.

### Speech recognition

- **Acoustic modeling**: map audio features to phonemes.
- **Sequence-to-sequence**: audio → text transcription.

### Time series prediction

- **Stock prediction**: forecast future prices.
- **Weather forecasting**: predict weather variables.
- **Energy consumption**: predict demand.

### Video analysis

- **Action recognition**: classify actions in video.
- **Video captioning**: generate descriptions.

## Limitations

### Vanishing gradients

Cannot learn long-term dependencies (>10-20 time steps) effectively.

### Exploding gradients

Unstable training for long sequences.

### Sequential processing

Cannot parallelize across time steps — slow for long sequences.

### Limited memory

Hidden state compresses entire history into fixed-size vector — information loss.

## Solutions: LSTM and GRU

**Long Short-Term Memory (LSTM)** and **Gated Recurrent Unit (GRU)** address vanishing gradients via gating mechanisms.

See companion treatise on LSTM/GRU for details.

## Modern perspective

RNNs have been largely replaced by **transformers** for most sequence tasks:

- **Parallelization**: transformers process all positions simultaneously.
- **Long-range dependencies**: attention mechanism directly connects distant positions.
- **Scalability**: transformers scale better with compute/data.

RNNs still used for:
- **Real-time processing**: streaming data where future unknown.
- **Resource-constrained devices**: smaller memory footprint.
- **Specific tasks**: some time series applications.

## Practical considerations

### Training

- **Gradient clipping**: essential to prevent exploding gradients.
- **Learning rate**: typically smaller than feedforward networks.
- **Sequence length**: truncate for very long sequences or use attention.
- **Batch size**: smaller batches for memory efficiency.

### Architecture selection

- **Hidden size**: 128-512 typical, tune via validation.
- **Number of layers**: 1-3 for simple tasks, more for complex.
- **Bidirectional**: use when entire sequence available.
- **Dropout**: apply between layers, not within recurrence.

### When to use RNNs

- Sequential data where order matters.
- Real-time/streaming applications.
- Resource-constrained environments.
- Baseline before trying transformers.

## References within the treatise

Rumelhart et al. (1986); Elman (1990); Hochreiter & Schmidhuber (1997) LSTM; Cho et al. (2014) GRU; Goodfellow, Bengio & Courville (2016).

## Formal analysis of the hidden-state dynamics

### Jacobian products and gradient flow

Write the hidden-state recurrence as `h_t = φ(W_hh h_{t-1} + W_xh x_t + b)`. The derivative of the loss with respect to an early hidden state is a product of per-step Jacobians:

```
∂L/∂h_1 = (∂L/∂h_T) · J_T · J_{T-1} ··· J_2
where  J_t = ∂h_t/∂h_{t-1} = diag(φ'(z_t)) · W_hh
```

If `φ = tanh`, each `J_t` is a matrix whose singular values are bounded by `||W_hh||₂` (since `|tanh'| ≤ 1`). The product's norm therefore behaves roughly like `||W_hh||₂^T` times activation derivatives:

- `||W_hh||₂ < 1` or saturated tanh → product → 0: **vanishing gradients**. Time step 1 receives almost no learning signal.
- `||W_hh||₂ > 1` with unsaturated activations → product → ∞: **exploding gradients**, requiring clipping.

For a sequence of length `T = 100`, even a mild per-step contraction of 0.95 gives `0.95^100 ≈ 0.006` — a ~170× attenuation. This is why vanilla RNNs effectively learn dependencies only over ~10–30 steps.

### Why the cell state of an LSTM escapes this

The LSTM cell update `C_t = f_t ⊙ C_{t-1} + i_t ⊙ C̃_t` is **additive** rather than a repeated matrix product. When the forget gate stays near 1 (`f_t ≈ 1`), the gradient path through `C` satisfies `∂C_t/∂C_{t-1} ≈ diag(f_t) ≈ I` — an identity-like map over arbitrarily many steps, so no exponential decay occurs. This "constant error carousel" (Hochreiter & Schmidhuber's term) is the formal reason LSTMs solve the long-dependency problem where vanilla RNNs fail.

## Pseudocode: vanilla RNN forward and backward

```
# Forward (store cache)
for t in 1..T:
    z_t = W_xh @ x_t + W_hh @ h_{t-1} + b_h
    h_t = tanh(z_t)
    y_t = W_hy @ h_t + b_y
    cache[t] = (x_t, h_{t-1}, h_t, z_t)
loss = Σ_t CE(y_t, target_t)

# Backward (BPTT)
dh_next = 0
for t = T down to 1:
    dy = softmax(y_t) - onehot(target_t)
    dW_hy += dy ⊗ h_t ; db_y += dy
    dh = W_hyᵀ @ dy + dh_next          # dh_next carries future gradient
    dz = dh ⊙ (1 - tanh(z_t)²)        # tanh derivative
    dW_xh += dz ⊗ x_t ; db_h += dz
    dW_hh += dz ⊗ h_{t-1}
    dh_next = W_hhᵀ @ dz               # propagate to previous step
```

Note `dh_next` accumulates across the loop — this is the mechanism by which gradients either vanish or explode over long unrollings.

## Sequence-to-sequence training details

The encoder-decoder RNN recipe that dominated NMT before attention (Sutskever et al., 2014):

1. **Encoder**: bidirectional LSTM reads source sentence, final states form context.
2. **Decoder**: LSTM generates target autoregressively, initialized from encoder state.
3. **Teacher forcing**: during training, decoder input at step `t` is the *ground-truth* previous token, not its own prediction — prevents error accumulation and speeds convergence. At inference, the decoder feeds back its own outputs (exposure bias).
4. **Deep transition / reversed source**: processing the source sentence in reverse reportedly helped because the first generated word depends most on the last source word, shortening the effective dependency distance.

## Reservoir computing and echo state networks

ESNs keep `W_hh` fixed at random sparse values, scaled so the spectral radius `ρ(W_hh) < 1` (typically ~0.9). Only `W_hy` (readout) is trained — usually by ridge regression, which is closed-form and fast. The reservoir's fading memory acts as a temporal kernel: recent inputs influence `h_t` strongly, distant inputs decay geometrically. This makes ESNs strong baselines for chaotic time-series prediction but limits their ability to learn task-specific temporal structure.

## Bidirectional RNNs: details and limitations

A BiRNN concatenates `h_t^→` (forward) and `h_t^←` (backward) at each position. It roughly doubles parameters and cannot run causally — it requires the whole sequence before producing output at any position. This makes it unsuitable for real-time tasks but ideal for offline tagging (POS, NER) where future context disambiguates the present.

## Worked example: detecting a long dependency

Task: predict whether a sequence ends with token class A given a marker token at position 1 and 50 filler tokens. A vanilla RNN with `||W_hh||₂ ≈ 0.9` attenuates the marker signal by `0.9^50 ≈ 0.005` by the final step — effectively invisible. An LSTM can keep `f_t ≈ 1` on the cell state throughout the filler span, preserving the marker at full strength. This toy example captures the qualitative difference that made LSTMs the standard for decade-scale sequence tasks.

## RNNs today

Transformers displaced RNNs in NLP and vision, but recurrent structure persists in:

- **State-space models** (S4, Mamba): linear recurrences with learned dynamics — parallelizable like transformers, memory-efficient like RNNs.
- **Streaming/edge inference**: O(1) memory per step vs. O(n) KV cache.
- **Continuous-time models**: neural ODEs generalize the recurrence to irregularly sampled data.
- **Hybrid architectures**: Jamba-style models interleave transformer and Mamba layers.

## Exercises

1. Implement a vanilla RNN in NumPy and reproduce vanishing gradients: train on a parity-like task with dependencies at distance 30 vs. 5 and compare learning curves.
2. Compute the spectral radius of a random `W_hh` and show how scaling it changes gradient flow over 100 steps.
3. Implement teacher forcing vs. scheduled sampling for a character-level RNN and compare sample quality.
4. Build a minimal echo state network with ridge-regression readout; evaluate on a sine-wave prediction task.
5. Explain why bidirectional RNNs cannot be used for real-time speech recognition, and what architecture change fixes this.
6. Derive the BPTT update for `W_hh` step by step for `T = 3` and identify where the Jacobian product appears.

## Sequence task taxonomy

RNNs apply to four canonical sequence-task shapes:

| Task | Input | Output | Example | Architecture |
|---|---|---|---|---|
| Many-to-one | sequence | single label | Sentiment analysis | RNN → final h → softmax |
| One-to-many | single input | sequence | Image captioning | Image encoder → RNN decoder |
| Many-to-many (synced) | sequence | sequence | POS tagging, NER | BiRNN per position |
| Many-to-many (unsynced) | sequence | sequence | Machine translation | Encoder-decoder |

The unsynced case is the hardest — input and output lengths differ and alignment is unknown. This motivated attention: instead of compressing the source into one vector, the decoder queries encoder states per output step.

## Exposure bias and scheduled sampling

Teacher forcing trains the decoder on ground-truth prefixes but at inference it consumes its *own* predictions. Small early errors compound — the decoder drifts off-distribution. **Scheduled sampling** (Bengio et al., 2015) mixes teacher forcing with the model's own samples during training, annealing the mix over time. It reduces exposure bias at the cost of a harder, higher-variance training objective.

## Deep RNNs and skip connections

Stacking RNN layers multiplies the effective recurrence depth — gradients must traverse both time and layer dimensions. Techniques that help:

- **Skip connections** across layers (residual RNNs) shorten gradient paths.
- **Layer normalization** on hidden states stabilizes deep stacks.
- **Zoneout** (Krueger et al., 2017): randomly drop hidden-state updates — a recurrent analog of dropout that regularizes without breaking temporal coherence.
- **Clockwork RNNs**: different layers update at different frequencies — slow layers capture long-term structure cheaply.

## Sequence modeling evaluation pitfalls

- **Teacher-forced metrics overestimate quality**: perplexity measured with ground-truth prefixes is optimistic; sequence-level metrics (BLEU, exact match) reveal exposure bias.
- **Length generalization**: RNNs trained on short sequences often fail on longer ones — hidden-state dynamics tuned to a specific timescale.
- **State saturation**: tanh hidden states saturate for long inputs, losing information — LSTM's separate cell state mitigates this.

## Historical lineage

- **1982–86**: Hopfield networks and backpropagation-through-time foundations (Rumelhart, Hinton, Williams).
- **1990**: Elman's simple recurrent network for grammar learning — first demonstration that RNNs learn temporal structure.
- **1997**: Hochreiter & Schmidhuber's LSTM — constant error carousel solves long dependencies.
- **2010–12**: Graves' LSTM speech recognition; Mikolov's RNN language models revive interest.
- **2014**: GRU (Cho et al.); seq2seq with attention (Bahdanau; Sutskever).
- **2017**: Transformer — recurrence begins its displacement.

## Further reading

- Goodfellow, Bengio & Courville (2016), *Deep Learning*, Chapter 10 — canonical RNN treatment.
- Olah's *Understanding LSTM Networks* — best intuitive walkthrough of gate dynamics.
- Sutskever et al. (2014), *Sequence to Sequence Learning with Neural Networks* — the seq2seq breakthrough.
- Mikolov et al. (2010), *Recurrent neural network based language model* — early RNN-LM results.

## RNN cell anatomy: a comparison

| Cell | State | Gates | Params (hidden h, input d) | Gradient path |
|---|---|---|---|---|
| Vanilla RNN | `h_t` only | none | `(d+h)h + h` | `W_hh` product — vanishing |
| LSTM | `h_t`, `C_t` | f, i, o (3) | `4(d+h)h + 4h` | cell path additive — stable |
| GRU | `h_t` only | z, r (2) | `3(d+h)h + 3h` | reset/update blend — mostly stable |
| Minimal RNN | `h_t` only | 1 forget-like | `2(d+h)h + 2h` | simplified gating |
| MRU | multi-state | 3 independent | varies | parallel memory units |

The parameter counts explain GRU's appeal: ~25% fewer than LSTM for similar expressiveness.

## Worked example: BPTT gradient magnitudes

Take `T = 50`, `W_hh` with spectral radius 0.95, tanh activations in linear regime (`φ' ≈ 1`). The gradient reaching `h_1` from `h_50` is attenuated by roughly `0.95^50 ≈ 0.077` — about 13× smaller. At `T = 200`: `0.95^200 ≈ 3.5e-5` — effectively zero. This is the quantitative version of "RNNs can't learn dependencies beyond ~30 steps." LSTM's additive cell path replaces this geometric decay with a learned gate product that can stay near 1.

## Training dynamics: why RNNs are finicky

- **Curvature**: the loss surface over `W_hh` is highly non-convex; BPTT gradients have high variance across time.
- **Scale sensitivity**: hidden-state activations must stay in tanh's sensitive range; too large → saturation, too small → vanishing signal.
- **Ordering matters**: permutations of the input sequence produce different hidden trajectories — RNNs are not permutation-invariant, which is a feature for sequences but a limitation for set-like data.
- **Batching**: variable-length sequences need padding/masking or packed sequences; naive padding wastes compute proportional to max length.

## When RNNs still win

- **Sub-quadratic long contexts**: an RNN processes `n` tokens in `O(n)` time and `O(1)` memory per step; a transformer needs `O(n²)` attention (or approximate variants). For million-token streams, linear recurrence is the only tractable exact option.
- **Online/streaming**: hidden state updates causally — no need to store the full sequence (though transformers with KV cache also stream, at `O(n)` memory).
- **Continuous-time**: neural ODEs and continuous-time RNNs handle irregularly sampled medical/financial data natively.

## Exercises (continued)

7. Implement an LSTM from scratch in NumPy (no framework) and verify it learns the copy task at length 100 where a vanilla RNN fails.
8. Analyze gate saturation: instrument an LSTM's forget gate during training on a long-dependency task and plot its distribution over time.
9. Compare BPTT memory usage: for `T = 1000, hidden = 512`, estimate activation storage for full BPTT vs. truncated BPTT (window 50).
10. Implement a minimal GRU and show it uses ~25% fewer parameters than an equivalent LSTM.

## RNN regularization techniques

- **Dropout between layers**: standard dropout on the *outputs* of RNN layers (not within the recurrent connections) — dropping recurrent weights breaks temporal coherence.
- **Variational dropout**: the same dropout mask is applied at every time step — Gal & Ghahramani (2016) showed this approximates Bayesian inference over RNN weights and improves uncertainty estimates.
- **Zoneout**: randomly preserve hidden-state updates (`h_t = h_{t-1}` with prob `p`) — stochastic depth for recurrence.
- **Weight noise / recurrent dropout**: small Gaussian noise on `W_hh` during training regularizes the recurrent dynamics.
- **Gradient clipping**: norm clipping at 1–5 is near-mandatory for vanilla RNNs; less critical for LSTM/GRU but still recommended.

## Sequence bucketing and packing

Variable-length sequences waste compute under naive padding. Two standard solutions:

- **Length bucketing**: sort sequences by length, batch similar lengths — padding waste drops to near zero; slight loss of batch randomness, usually fine.
- **Sequence packing**: concatenate multiple sequences into one long stream, reset hidden state at boundaries via a mask — maximum efficiency; used in modern LLM training (though transformers dominate there now).

## A note on naming and lineage

"RNN" covers a family, not a single architecture: Elman's SRN (1990), Jordan's network (output fed back), LSTM (1997), GRU (2014), echo state networks (2000s), and modern linear-recurrence/state-space models (S4, 2021; Mamba, 2023). The unifying abstraction is a **recurrent state update** `s_t = f(s_{t-1}, x_t)` — everything else is a choice of `f`. This framing is why RNNs keep resurfacing in new forms: the efficiency of recurrence is fundamental, only the parameterization keeps changing.

## Further reading

- Werbos (1990), *Backpropagation Through Time* — the original BPTT formulation.
- Bengio, Simard & Frasconi (1994), *Learning long-term dependencies with gradient descent is difficult* — the vanishing-gradient analysis that motivated LSTM.
- Kolen & Kremer (2001), *Gradient flow in recurrent nets* — eigenvalue analysis of `W_hh`.
- Gu, Goel & Ré (2022), *Efficiently Modeling Long Sequences with Structured State Spaces* — the S4 revival of recurrence.
- Gu & Dao (2023), *Mamba* — selective state-space models as a modern RNN successor.

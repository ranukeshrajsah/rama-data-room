---
id: rf-021
title: "New Computing Paradigms and Architectures Beyond Transformers and GPUs"
domain: research_frontiers
subdomain: new_paradigms
abstract: "The transformer+GPU+backprop paradigm may not be the end state of computing. This dossier covers alternative architectures (state-space models, RWKV, hybrid architectures), alternative learning rules (forward-forward, equilibrium propagation, predictive coding), alternative substrates (neuromorphic, photonic, analog, DNA storage), alternative compute (optical, quantum-inspired classical), and honest assessment of which could matter."
keywords: [new architectures, state-space models, Mamba, neuromorphic, photonic computing, analog computing, DNA storage, forward-forward, alternative learning rules]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Gu & Dao, 'Mamba' (2023)", "Hinton, 'The Forward-Forward Algorithm' (2022)", "Mehonic & Kenyon, 'Brain-inspired computing needs a master plan' (2022)", "Strubell et al., 'Energy and Policy Considerations' (2019)"]
evidence_class: experimentally_demonstrated
related: [rf-009, rf-007]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/48_RESEARCH_FRONTIERS/rf-021_new_paradigms_architectures.md
document_type: document
last_reviewed: 2026-11-25
---

# New Computing Paradigms and Architectures Beyond Transformers and GPUs

## Problem statement

The transformer+GPU+backpropagation paradigm dominates AI but faces scaling limits (energy, memory, quadratic attention). What alternative paradigms could matter?

## Formal formulation

- **Paradigm axes**: model architecture, learning rule, hardware substrate, memory/storage medium.
- **Evaluation**: capability per FLOP/Joule, scalability, programmability, maturity.

## History of paradigm candidates

- **RNN/LSTM/GRU** (1990s–2010s): sequential state; lost to transformers on parallelism.
- **CNNs** (2012–): dominated vision; transformers encroaching.
- **Graph networks, capsules, GNNs**: niche successes.
- **Neuroevolution, reservoir computing**: niche; never scaled.
- **Spiking neural networks (SNNs)**: brain-inspired; research stage.

## Current candidates

### Architectures

- **State-space models / linear attention**: Mamba (2023), RWKV, S4, Hyena—O(n) sequence modeling vs. O(n²) attention; competitive on language modeling; LLM-scale adoption ongoing (Jamba hybrid, Zamba).
- **Hybrid architectures**: sliding window + global attention (Mistral, Gemma 2); mixture of architectures.
- **Test-time compute models**: reasoning models spend FLOPs at inference (o1/R1)—paradigm shift from scale to inference-time search.

### Learning rules

- **Forward-Forward (Hinton 2022)**: replace backprop with local goodness functions; biologically plausible; scales poorly so far.
- **Equilibrium propagation, predictive coding**: energy-based alternatives; research stage.
- **Hebbian/three-factor rules**: neuromorphic learning; limited scale.
- **In-context learning as implicit SGD**: transformers may implement learning in forward pass—active theory.

### Substrates

- **Neuromorphic**: Intel Loihi, IBM NorthPole/s Rainier—spiking, event-driven, ultra-low power; niche (edge, anomaly detection); no transformer-scale results.
- **Photonic**: Lightmatter, Lightelligence—optical matrix multiply; promising for inference energy; scaling unproven.
- **Analog/in-memory**: ReRAM crossbars, phase-change—compute-in-memory for edge AI; precision/noise issues.
- **DNA data storage**: extreme density (~exabytes/gram), millennia stability; write/read slow/expensive; archival niche, not compute.

### Alternative compute

- **Optical computing**: free-space optics for linear algebra; research.
- **Quantum-inspired classical**: tensor networks, simulated bifurcation machines for optimization; narrow wins.
- **Specialized ASICs**: Groq, Cerebras, Trainium—already mainstream "new" paradigm (domain-specific silicon).

## Assessment

Most paradigm challengers fail at scale or programmability. The realistic trajectory: transformers persist, augmented by linear-attention hybrids, MoE, and inference-time compute; hardware diversifies (GPUs + NPUs + optical + neuromorphic niches). A true paradigm replacement (non-transformer, non-GPU) remains speculative.

## Confidence level

**High confidence incremental architectural/hardware evolution continues; low-moderate confidence on a true paradigm break this decade.** Watch Mamba-class models and optical/neuromorphic hardware as the most credible challengers.

## Formal foundations: sequence modeling complexity

The transformer bottleneck is well-defined mathematically. For a sequence of length $T$ with hidden dimension $d$, self-attention computes $QK^T$ at cost $O(T^2 d)$ — quadratic in sequence length. For long documents, video, or genomes, this dominates. Three families of alternatives reduce this:

### State-space models (SSMs)

The continuous-time linear SSM:

$$\dot{h}(t) = Ah(t) + Bu(t), \quad y(t) = Ch(t)$$

Discretized (e.g., zero-order hold with step $\Delta$):

$$h_t = \bar{A}h_{t-1} + \bar{B}u_t, \quad y_t = Ch_t$$

where $\bar{A} = \exp(\Delta A)$, $\bar{B} = (\Delta A)^{-1}(\exp(\Delta A) - I)\Delta B$. The recurrence is linear and can be computed in parallel via prefix sums (like linear attention) or sequentially for inference. **S4** (Structured State Space) made this practical by constraining $A$ to a diagonal-plus-low-rank form that admits fast convolution. **Mamba** adds *selectivity*: $\Delta$, $B$, $C$ become input-dependent, allowing the model to filter relevant information — at the cost of losing the pure-convolution parallelization (requires a custom scan kernel).

### Linear attention

Replaces softmax attention $\text{softmax}(QK^T)V$ with a kernel approximation: $\phi(Q)(\phi(K)^T V) / (\phi(Q)\phi(K)^T \mathbf{1})$ where $\phi$ is a feature map (e.g., elu+1). Cost drops from $O(T^2 d)$ to $O(T d^2)$ — linear in $T$. The catch: linear attention loses the sharp content-based retrieval that softmax provides, hurting performance on tasks requiring precise recall.

### Hybrid architectures

Combine local/linear layers for efficiency with periodic global attention layers for retrieval. Mistral's sliding window, Gemma 2's local-global alternation, and Jamba's Mamba+attention mixture all follow this pattern. The empirical sweet spot so far: mostly-linear with sparse global attention every few layers.

## Mamba's selective scan: a worked derivation

Mamba's key innovation is making the SSM parameters input-dependent:

$$B_t = W_B x_t, \quad C_t = W_C x_t, \quad \Delta_t = \text{softplus}(W_\Delta x_t)$$

This means the model can decide, per token, how much to remember ($\Delta_t$ controls the discretization step — larger $\Delta$ = faster forgetting) and what to store/retrieve ($B_t$, $C_t$). The selective scan computes:

$$h_t = \exp(\Delta_t A) h_{t-1} + (\Delta_t A)^{-1}(\exp(\Delta_t A) - I)\Delta_t B_t x_t$$

Because $\Delta_t$, $B_t$ vary per token, the computation can't be expressed as a simple convolution — Mamba uses a parallel scan algorithm (associative operator on cumulative states) that achieves $O(T)$ work with $O(\log T)$ depth on GPU. The custom CUDA kernel is essential: naive implementations are slower than transformers despite the asymptotic advantage.

**Why it matters**: Mamba achieves transformer-quality language modeling with linear sequence scaling, making it attractive for long-context tasks (documents, genomes, video). Adoption is growing but not dominant — transformers' ecosystem, tooling, and proven scaling laws are hard to displace.

## Comparison: architecture paradigms

| Paradigm | Sequence cost | Parallelizable | Recall ability | Maturity | Best for |
|---|---|---|---|---|---|
| Transformer (softmax) | $O(T^2 d)$ | Yes (training) | Excellent | Dominant | General purpose |
| Linear attention | $O(T d^2)$ | Yes | Weaker | Research | Long sequences |
| SSM (S4) | $O(T)$ conv or $O(T)$ scan | Yes (conv) | Moderate | Research | Long sequences |
| Mamba | $O(T)$ scan | Partial (custom kernel) | Good | Emerging | Long context, efficiency |
| RNN/LSTM | $O(T)$ sequential | No | Moderate | Legacy | Streaming, edge |
| RWKV | $O(T)$ (linear attention variant) | Partial | Moderate | Emerging | Efficient LLMs |

## Worked example: attention vs. SSM on a long-document task

Consider processing a 1M-token document (a codebase, a book, a genome):

- **Transformer**: attention matrix is $10^{12}$ entries — infeasible on current hardware even with FlashAttention's IO-aware tiling. Must use sparse/blocked attention or chunked processing.
- **Mamba**: recurrent scan is $O(T)$ — 1M tokens is trivially fast in theory. But the hidden state is fixed-size, so information must be *compressed* as it flows — the model can't revisit early tokens unless it stored them in the state. This is the fundamental trade-off: transformers have perfect recall (all tokens accessible), SSMs have bounded memory (state size $N$).

The practical resolution: hybrid models use SSM/linear layers for the bulk and sparse attention for retrieval. Or use transformers with efficient attention approximations (FlashAttention, Ring Attention, sparse patterns) that reduce the constant factor even if asymptotic complexity remains quadratic.

## Learning rules beyond backpropagation

### Forward-Forward (Hinton, 2022)

Replaces backprop with two forward passes:

1. **Positive pass**: input with correct label → maximize "goodness" (sum of squared activations in chosen layer).
2. **Negative pass**: input with wrong label → minimize goodness.

Each layer learns locally: adjust weights to increase goodness for positive data, decrease for negative. No backward pass, no weight transport — biologically plausible.

**Limitation**: scales poorly. Current results are on MNIST-scale; matching backprop on ImageNet remains unproven. The local learning rule lacks the global credit assignment that backprop provides through the chain rule.

### Equilibrium propagation

Uses energy-based models: the network settles to an equilibrium (fixed point of dynamics), then a small nudge toward the target and re-settling provides the learning signal. The contrast between equilibria estimates gradients. Elegant but requires careful energy function design; limited to small networks so far.

### Predictive coding

Brain-inspired: each layer predicts the activity of the layer below; learning minimizes prediction error locally. Hierarchical predictive coding has some neuroscience support but hasn't scaled to deep learning benchmarks.

### In-context learning as implicit SGD

A provocative theory: transformers may implement gradient descent *inside* the forward pass — attention heads act as learning algorithms that adapt to the context. If true, this explains few-shot learning without weight updates. Evidence is suggestive but not conclusive; alternative explanations (kernel regression, retrieval) also fit.

## Hardware substrates in detail

### Neuromorphic computing

- **Intel Loihi 2**: spiking neural network chip, ~1M neurons, event-driven, microjoule energy per inference. Pro: ultra-low power for sparse workloads. Con: programming model is alien to ML practitioners; no transformer-scale results.
- **IBM NorthPole/Rainier**: digital neuromorphic, claims 25× energy efficiency vs. GPUs for inference. Con: still requires conversion to spiking or event-driven representations.
- **Applications**: anomaly detection, always-on sensing, robotics — domains where power budget is measured in milliwatts, not kilowatts.

### Photonic computing

- **Principle**: light does matrix multiplication via interference/diffraction at speed of light, potentially orders of magnitude more energy-efficient than electronics for linear algebra.
- **Companies**: Lightmatter (Passage), Lightelligence, Optalysys. Claims of 100× energy efficiency for inference.
- **Limitations**: noise, precision (analog vs. digital), integration with electronics, scaling manufacturing. Best suited for inference, not training.

### Analog and compute-in-memory

- **Resistive RAM (ReRAM) crossbars**: store weights as conductance, compute matrix-vector products via Ohm's law + Kirchhoff's laws — $O(1)$ time for the multiply-accumulate regardless of matrix size.
- **Challenges**: device variability, limited precision (4–8 bits typical), write endurance, thermal noise. Companies: Mythic, Rain Neuromorphics, EnCharge.
- **Sweet spot**: edge AI inference where power is constrained and precision requirements are modest.

### DNA data storage

- **Density**: ~1 exabyte per gram (vs. ~1 TB per gram for HDD) — million-fold improvement.
- **Stability**: DNA lasts thousands of years under proper storage.
- **Limitations**: write speed (hours per MB), read requires sequencing (expensive, slow), random access is difficult. Best for archival cold storage, not active compute.

## The "paradigm" that already happened: test-time compute

The most consequential recent shift isn't a new architecture but a new *inference paradigm*: reasoning models (o1, R1, DeepSeek-R1) spend orders of magnitude more compute at inference time — generating long chains of thought, self-verifying, backtracking. This is test-time compute scaling vs. the traditional train-time scaling.

**Why it matters**: it decouples capability from model size. A smaller model with extensive test-time search can outperform a larger model with single-pass inference. This is algorithmic progress within the transformer paradigm, not a paradigm break — but it changes the economics of deployment (inference cost becomes the bottleneck, not training cost).

## Exercises

1. Derive the discretized SSM equations from the continuous form using zero-order hold. Show where the matrix exponential comes from.
2. Compare the memory requirements of transformer attention ($O(T^2)$ or $O(Td)$ with FlashAttention) vs. Mamba's recurrent state ($O(Td)$ or $O(Nd)$). For a 1M-token sequence with $d=4096$, which fits on a single GPU?
3. Explain why linear attention loses the "sharp retrieval" capability of softmax attention. What task would expose this difference?
4. Design a hybrid architecture that uses Mamba for 90% of layers and attention for 10%. Where should attention layers go and why?
5. Forward-Forward requires positive and negative examples. For an unsupervised task like language modeling, how would you construct the negative pass?

## Further reading

- Gu & Dao (2023), "Mamba" — the selective state-space model paper.
- Gu et al. (2022), "Efficiently Modeling Long Sequences with Structured State Spaces" (S4).
- Guo et al. (2022), "RWKV" — RNN+Transformer hybrid with linear attention.
- Katharopoulos et al. (2020), "Transformers are RNNs" — linear attention derivation.
- Hinton (2022), "The Forward-Forward Algorithm" — alternative learning rule.
- Scellier & Bengio (2017), "Equilibrium Propagation" — energy-based learning.
- Frémaux & Gerstner (2016), "Neuromodulated STDP" — three-factor learning rules.
- Davies et al. (2018), "Loihi" — neuromorphic chip architecture.
- Shen et al. (2017), "Deep Learning with Coherent Nanophotonic Circuits" — photonic NN.
- Goldman et al. (2013), "Towards practical, high-capacity, solid-state DNA-based data storage" — DNA storage.
- Surveys: "A Survey on State Space Models for Deep Learning" (2024), "Neuromorphic Computing: A Comprehensive Survey" (2024).

## Worked example: pseudocode for Mamba's forward pass

```
def mamba_forward(x):  # x: [T, d]
    # Project input
    x_proj = W_x(x)                    # [T, d_inner]
    z = W_z(x)                         # gating branch [T, d_inner]

    # Input-dependent SSM parameters (selectivity)
    B = W_B(x_proj)                    # [T, N]
    C = W_C(x_proj)                    # [T, N]
    dt = softplus(W_dt(x_proj))        # [T, d_state]

    # Discretize: A_bar = exp(dt * A), B_bar = dt * B (simplified)
    A_bar = exp(dt.unsqueeze(-1) * A)  # [T, d_state, d_state]
    B_bar = dt.unsqueeze(-1) * B.unsqueeze(-2)  # [T, d_state, N]

    # Parallel scan over time (associative operator)
    h = selective_scan(A_bar, B_bar, x_proj)  # [T, d_state]
    y = (h * C.unsqueeze(-1)).sum(-1)         # [T, d_state] -> [T, N]

    # Output gating
    y = y * silu(z)
    return W_out(y)
```

The `selective_scan` is the critical kernel: it computes the recurrence in parallel using an associative scan operator, achieving $O(T)$ work with $O(\log T)$ parallel depth. Without this custom kernel, Mamba would be slower than transformers despite better asymptotics.

## Worked example: why softmax attention enables in-context learning

A transformer layer computes:

$$\text{Attention}(Q,K,V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d}}\right)V$$

For a prompt containing examples $(x_1, y_1), \dots, (x_k, y_k)$ and query $x$, the attention mechanism can implement *kernel regression*: the softmax weights act as similarity scores, and $V$ contains the $y_i$ values. The model effectively computes a weighted average of example outputs, weighted by input similarity. This is why transformers do few-shot learning without weight updates — the "learning" happens in the forward pass via attention.

Linear attention approximates this but with a different kernel (elu-based instead of exponential), which loses the sharp discrimination needed for precise retrieval. This is one reason transformers remain dominant despite quadratic cost.

## Counterexamples: when alternatives fail

- **Mamba on retrieval-heavy tasks**: models that need exact recall (e.g., "what was the third item in the list?") struggle with SSMs because the fixed-size state compresses information. Transformers' perfect recall is a feature, not just a cost.
- **Neuromorphic on standard benchmarks**: spiking networks match ANN accuracy on small tasks but lag significantly on ImageNet-scale classification. The energy advantage doesn't compensate for the accuracy gap in most applications.
- **Photonic on training**: optical computing excels at inference (matrix-vector products) but can't easily do backpropagation — training still requires electronics. Photonic is an inference accelerator, not a full computing paradigm.
- **Forward-Forward on complex tasks**: local learning rules work for simple pattern recognition but fail on tasks requiring long-range credit assignment (e.g., "which pixel caused this classification error 10 layers ago?").
- **DNA storage on active workloads**: write speed of hours per MB makes it useless for anything requiring frequent updates; read cost (sequencing) is prohibitive for random access.

## The economics of paradigm shifts

Historical pattern: paradigm shifts in computing happen when (a) the incumbent hits a fundamental limit, (b) the alternative offers order-of-magnitude improvement on a metric that matters, (c) the ecosystem (software, talent, tooling) can adapt.

- **Transistors → GPUs**: happened because parallel workloads (graphics, then ML) needed massive parallelism that CPUs couldn't provide.
- **CPU → TPU/NPU**: happening now for ML inference/training because transformers have predictable structure that specialized silicon exploits.
- **Silicon → optical/neuromorphic**: hasn't happened at scale because the improvement is incremental (2–10× energy) not order-of-magnitude, and programmability is poor.
- **Digital → quantum**: hasn't happened for general computing because quantum advantage is limited to specific problem classes and error correction overhead is enormous.

The realistic near-term trajectory: transformers persist as the dominant architecture, augmented by linear-attention hybrids, MoE for efficiency, and test-time compute for capability. Hardware diversifies — GPUs for training, NPUs for edge inference, optical for datacenter networking, neuromorphic for ultra-low-power sensing. A true paradigm break (non-transformer, non-GPU, non-digital) remains speculative.

## Exercises

6. Implement a simplified selective scan in PyTorch (sequential version, ignoring parallelization). Compare its output to a naive loop implementation for a small input.
7. Estimate the energy cost of running a 70B-parameter transformer inference vs. a hypothetical optical implementation. What assumptions matter?
8. Design a benchmark that would fairly compare transformer, Mamba, and hybrid architectures on long-context tasks. What metrics beyond accuracy?
9. Explain why in-context learning might be better understood as kernel regression than as "learning." What evidence supports each view?
10. A company claims their neuromorphic chip is "1000× more efficient" than GPUs. What questions would you ask to evaluate this claim?

## Further reading

- Dean (2014), "The First Computer Made of DNA" — early DNA computing.
- Shalf (2020), "The future of computing beyond Moore's Law" — comprehensive survey.
- Waldrop (2016), "More Than Moore" — computing after CMOS scaling.
- Markov (2014), "Limits on fundamental limits to computation" — thermodynamic bounds.
- IEEE IRDS (2023), "International Roadmap for Devices and Systems" — official scaling roadmap.
- Horowitz (2014), "Computing's energy problem" — energy analysis of computing.
- Thompson & Parhami (2002), "Computation in molecular electronics" — molecular computing survey.
- Cooling et al. (2018), "A guide to high-performance computing for scientists" — practical HPC.

## Synthesis: what actually matters

The proliferation of "paradigm" candidates can obscure the signal. A disciplined evaluation framework:

1. **Metric that matters**: capability per joule for inference, capability per dollar for training, or time-to-solution for specific problems. If a paradigm doesn't win on a metric that matters, it doesn't matter.
2. **Ecosystem readiness**: does it have compilers, libraries, talent, and tooling? A technically superior paradigm without ecosystem is a research curiosity.
3. **Incremental deployability**: can it be adopted gradually (e.g., hybrid models) or does it require wholesale replacement? Gradual adoption wins more often.
4. **Fundamental vs. engineering limits**: is the advantage fundamental (new physics) or engineering (better algorithms on same hardware)? Engineering advantages diffuse; fundamental advantages persist.

Applying this framework: test-time compute is already winning (incremental, deployable, wins on capability); Mamba-class models are winning niches (long context, efficiency); neuromorphic/photonic are winning specific edge cases (ultra-low power, inference acceleration); DNA storage is winning archival niches. None has displaced the transformer+GPU+backprop paradigm at scale — and none is likely to this decade. The paradigm is evolving, not breaking.

## The role of specialization

A subtle but important trend: the "paradigm" is fragmenting by workload. Training large models uses one stack (GPUs/TPUs, backprop, transformers); inference at scale uses another (NPUs, quantization, distillation); edge AI uses a third (neuromorphic, tinyML, quantized transformers); scientific computing uses a fourth (analog, quantum-inspired, specialized solvers). The future isn't one paradigm but a *portfolio* of paradigms, each optimized for its domain. This fragmentation is itself a paradigm shift — from general-purpose computing to domain-specific acceleration.

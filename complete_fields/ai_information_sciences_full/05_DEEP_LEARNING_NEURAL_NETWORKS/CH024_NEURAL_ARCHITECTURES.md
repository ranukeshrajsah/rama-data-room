---
domain_id: AIIS-05-024
title: "Neural Network Architectures: CNNs, RNNs, Transformers, GNNs, VAEs, and State-Space Models"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div04rem-05
keywords: [neural architectures, CNN, convolutional neural network, ResNet, RNN, LSTM, GRU, transformer, attention, GNN, graph neural network, VAE, autoencoder, state-space model, Mamba]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/05_DEEP_LEARNING_NEURAL_NETWORKS/CH024_NEURAL_ARCHITECTURES.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Neural Network Architectures: CNNs, RNNs, Transformers, GNNs, VAEs, and State-Space Models

## Abstract

The choice of neural architecture encodes the inductive bias that makes learning tractable: convolutional networks exploit spatial locality and translation equivariance for images; recurrent networks exploit temporal order for sequences; transformers exploit content-based attention for arbitrary dependencies; graph neural networks exploit relational structure; VAEs and autoencoders impose bottlenecks for representation learning; and state-space models offer a linear-time alternative to attention. This chapter surveys the major architecture families, giving for each the mathematical formulation, representative designs (LeNet→ResNet for vision, LSTM/GRU for sequences, the transformer and its variants for everything, GNN message-passing, VAE's evidence lower bound), computational complexity, and known strengths and weaknesses. It closes with the trend toward unified architectures—transformers absorbing vision, audio, and control—and open problems of positional encoding, long-context scaling, and architecture search.

## Keywords

neural network architectures, CNN, ResNet, recurrent neural network, LSTM, GRU, transformer, attention mechanism, graph neural network, variational autoencoder, autoencoder, state-space model, Mamba

## 1. Why Architecture Matters: Inductive Bias

A neural network is a function approximator; its **architecture** determines which functions are easy to represent and learn [ESTABLISHED]. The inductive bias—the set of assumptions built into the structure—must match the data's structure:

- **Images:** spatial locality (nearby pixels are related), translation equivariance (a cat is a cat anywhere), hierarchical composition (edges → textures → parts → objects) [ESTABLISHED].
- **Sequences:** temporal order, variable length, long-range dependencies [ESTABLISHED].
- **Graphs:** relational structure, permutation invariance, multi-hop dependencies [ESTABLISHED].
- **Tabular data:** no spatial/temporal structure; feature interactions are irregular [ESTABLISHED].

A mismatch causes poor sample efficiency: an MLP applied to images must learn translation invariance from scratch, requiring vastly more data than a CNN that encodes it architecturally [ESTABLISHED].

## 2. Convolutional Neural Networks (CNNs)

### 2.1 The convolution operation

A **convolutional layer** applies learned filters $K \in \mathbb{R}^{k \times k 	imes c_{in} \times c_{out}}$ to local patches of the input:

$$y_{i,j,c} = \sum_{u,v,d} K_{u,v,d,c} \cdot x_{i+u, j+v, d} + b_c,$$

with padding and stride controlling output size [ESTABLISHED]. Key properties:

- **Translation equivariance:** a feature detected at position $(i,j)$ is detected at $(i+1,j)$ by shifting the filter—built-in spatial structure [ESTABLISHED].
- **Local connectivity:** each output depends only on a local patch, reducing parameters from $O(d_{in} \cdot d_{out})$ to $O(k^2 \cdot c_{in} \cdot c_{out})$ [ESTABLISHED].
- **Weight sharing:** the same filter applies everywhere, further reducing parameters and enforcing translation invariance [ESTABLISHED].

### 2.2 Pooling and hierarchical features

**Pooling** (max or average) downsamples spatial dimensions, providing approximate translation invariance and reducing computation [ESTABLISHED]. Early CNNs used aggressive pooling; modern designs (ResNet, DenseNet) rely on strided convolutions instead [ESTABLISHED].

### 2.3 Architectural evolution

- **LeNet (1998):** foundational CNN for digit recognition; conv → pool → conv → pool → FC [ESTABLISHED/HISTORICAL].
- **AlexNet (2012):** deep CNN + ReLU + dropout + GPU training; triggered the deep learning revolution [ESTABLISHED/HISTORICAL].
- **VGG (2014):** uniform $3 \times 3$ convolutions stacked deep; showed depth matters [ESTABLISHED].
- **GoogLeNet/Inception (2014):** parallel multi-scale convolutions (inception modules) capturing features at multiple resolutions [ESTABLISHED].
- **ResNet (2015):** residual connections enabling 50–152+ layer training; the residual block $y = F(x) + x$ is now ubiquitous [ESTABLISHED].
- **DenseNet (2017):** each layer connects to all subsequent layers; feature reuse, parameter efficiency [ESTABLISHED].
- **EfficientNet (2019):** compound scaling of depth/width/resolution via neural architecture search [ESTABLISHED].
- **Vision Transformer (ViT, 2020):** patches as tokens + transformer; pure attention can match CNNs given enough data, but needs more data/augmentation [ESTABLISHED].

### 2.4 CNN strengths and limitations

Strengths: excellent for images, medical imaging, satellite imagery; translation equivariance gives sample efficiency; mature ecosystem (PyTorch, TensorFlow, ONNX) [ESTABLISHED]. Limitations: poor for non-spatial data; fixed input size (or heavy padding/resize); pooling loses spatial precision (mitigated by U-Net skip connections for segmentation); adversarially fragile [ESTABLISHED].

## 3. Recurrent Neural Networks (RNNs)

### 3.1 Vanilla RNN

An RNN processes sequences by maintaining a hidden state $h_t$ updated at each step:

$$h_t = \tanh(W_{hh} h_{t-1} + W_{xh} x_t + b_h), \quad y_t = W_{yh} h_t + b_y.$$

The same weights are applied at every timestep, giving **weight sharing across time** and native handling of variable-length sequences [ESTABLISHED]. Training via **backpropagation through time (BPTT)** unrolls the network over the sequence and applies backprop; gradients either vanish (long sequences) or explode (clipped) [ESTABLISHED].

### 3.2 LSTM and GRU

**Long Short-Term Memory (LSTM, Hochreiter & Schmidhuber, 1997)** adds a cell state $c_t$ and three gates:

$$\begin{aligned}
f_t &= \sigma(W_f [h_{t-1}, x_t] + b_f) & \text{(forget gate)} \\
i_t &= \sigma(W_i [h_{t-1}, x_t] + b_i) & \text{(input gate)} \\
\tilde{c}_t &= \tanh(W_c [h_{t-1}, x_t] + b_c) & \text{(candidate)} \\
o_t &= \sigma(W_o [h_{t-1}, x_t] + b_o) & \text{(output gate)} \\
c_t &= f_t \odot c_{t-1} + i_t \odot \tilde{c}_t \\
h_t &= o_t \odot \tanh(c_t)
\end{aligned}$$

The cell state provides a constant-error carousel that mitigates vanishing gradients over long sequences [ESTABLISHED]. **Gated Recurrent Unit (GRU, Cho et al., 2014)** simplifies to two gates (update and reset) with fewer parameters, often matching LSTM performance [ESTABLISHED].

### 3.3 Limitations and successors

RNNs process sequences **sequentially**—$O(T)$ time that cannot be parallelized across timesteps—making them slow for long sequences [ESTABLISHED]. They struggle with very long-range dependencies despite gating [ESTABLISHED]. Transformers (Section 4) largely displaced RNNs for NLP by enabling parallel training and direct long-range attention [ESTABLISHED]; RNNs persist in streaming/real-time settings where their $O(1)$-per-step inference is advantageous, and state-space models (Section 6) offer a middle ground [EMERGING].

## 4. Transformers and Attention

### 4.1 Self-attention

The **transformer** (Vaswani et al., 2017) replaces recurrence with **self-attention**: each position attends to all positions, computing a weighted sum of value vectors where weights come from query–key compatibility:

$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right)V,$$

with $Q = XW_Q$, $K = XW_K$, $V = XW_V$ projections of the input sequence $X$ [ESTABLISHED]. Multi-head attention runs $h$ parallel attention operations with different projections and concatenates results, allowing the model to attend to different representation subspaces [ESTABLISHED].

Key properties [ESTABLISHED]:

- **Parallelizable:** all positions computed simultaneously; training scales to thousands of cores.
- **Direct long-range dependencies:** any position can attend to any other; no vanishing gradient over distance.
- **Permutation equivariance without positional encoding:** attention itself is order-invariant; **positional encodings** (sinusoidal or learned) inject order information [ESTABLISHED].
- **Quadratic complexity:** $O(T^2)$ attention cost and memory in sequence length—motivates efficient variants (Section 4.4).

### 4.2 The transformer block

Each block: **multi-head self-attention** → residual connection → **layer normalization** → **position-wise feed-forward network** ($d_{model} \to 4d_{model} \to d_{model}$ with GELU) → residual + layer norm [ESTABLISHED]. Stacking $N$ blocks (e.g., 12 for BERT-base, 96 for GPT-3) creates deep hierarchical representations [ESTABLISHED].

### 4.3 Variants and extensions

- **Encoder-only (BERT):** bidirectional attention for understanding tasks; masked language modeling pretraining [ESTABLISHED].
- **Decoder-only (GPT):** causal (masked) attention for generation; autoregressive language modeling [ESTABLISHED].
- **Encoder-decoder (T5, BART):** for translation/summarization [ESTABLISHED].
- **Vision Transformer (ViT):** image patches as tokens [ESTABLISHED].
- **Multimodal transformers:** CLIP (contrastive image–text), Flamingo (gated cross-attention for vision-language), and unified models processing text/image/audio/video as token sequences [ESTABLISHED/EMERGING].
- **Efficient attention:** sparse attention (Longformer, BigBird), linear attention (Performer, Linear Transformer), low-rank (Linformer), FlashAttention (IO-aware exact attention, 10×+ speedup), sliding-window, and hybrid architectures [ESTABLISHED/EMERGING].

### 4.4 The transformer dominance

Transformers have become the default architecture for language, vision, audio, protein folding (AlphaFold's Evoformer), and increasingly robotics and reinforcement learning [ESTABLISHED]. Their scalability—parallel training, clean hardware mapping, and compatibility with massive datasets—drives the "bitter lesson" trend: general-purpose architectures + more compute beat domain-specific engineering [ESTABLISHED as empirical trend; HYPOTHESIS as universal law].

## 5. Graph Neural Networks (GNNs)

### 5.1 Message passing

**GNNs** operate on graph-structured data $G = (V, E)$ where nodes have features $h_v$ and edges may have features $e_{uv}$ [ESTABLISHED]. The core operation is **message passing**: each node aggregates information from neighbors, updates its representation, and repeats for $K$ hops:

$$h_v^{(k)} = \sigma\left( W^{(k)} \cdot \text{AGG}\left(\{h_u^{(k-1)} : u \in \mathcal{N}(v)\}\right) + b^{(k)} \right),$$

where AGG is a permutation-invariant aggregation (sum, mean, max) [ESTABLISHED]. After $K$ iterations, each node's representation captures its $K$-hop neighborhood [ESTABLISHED].

### 5.2 GNN variants

- **GCN** (Kipf & Welling, 2017): spectral graph convolution approximated by normalized adjacency $\hat{A} = \tilde{D}^{-1/2}\tilde{A}\tilde{D}^{-1/2}$; $H^{(k)} = \sigma(\hat{A} H^{(k-1)} W^{(k)})$ [ESTABLISHED].
- **GraphSAGE:** inductive learning via sampling and aggregating neighbor features—generalizes to unseen nodes [ESTABLISHED].
- **GAT:** attention-weighted message passing—nodes learn which neighbors matter [ESTABLISHED].
- **GIN:** maximally expressive GNN, as powerful as the Weisfeiler–Lehman test for distinguishing graph structures [ESTABLISHED].
- **Heterogeneous GNNs:** for graphs with multiple node/edge types (knowledge graphs, molecules) [ESTABLISHED].

### 5.3 Applications and limitations

Applications: molecular property prediction (drug discovery), recommendation (user–item graphs), social networks, knowledge graphs, traffic forecasting, materials science [ESTABLISHED]. Limitations: over-smoothing (node representations converge to similar vectors with many layers), over-squashing (information bottlenecks in sparse graphs), scalability to billion-edge graphs, and inability to handle dynamic graphs without retraining [EMERGING/ESTABLISHED].

## 6. Autoencoders, VAEs, and State-Space Models

### 6.1 Autoencoders

An **autoencoder** learns a compressed representation by reconstructing its input: encoder $z = f_\theta(x)$, decoder $\hat{x} = g_\phi(z)$, trained with reconstruction loss $\|x - \hat{x}\|^2$ [ESTABLISHED]. The bottleneck $z$ (lower-dimensional than $x$) forces learning of salient features [ESTABLISHED]. Variants: **denoising autoencoders** (reconstruct clean from corrupted input), **contractive autoencoders** (penalize Jacobian norm), **masked autoencoders (MAE)** (reconstruct masked patches—powerful for self-supervised vision pretraining) [ESTABLISHED].

### 6.2 Variational autoencoders (VAEs)

**VAEs** (Kingma & Welling, 2014) make the latent space probabilistic: encoder outputs $q_\phi(z|x) = \mathcal{N}(\mu, \sigma^2)$, decoder $p_\theta(x|z)$, prior $p(z) = \mathcal{N}(0, I)$ [ESTABLISHED]. Training maximizes the **evidence lower bound (ELBO)**:

$$\log p_\theta(x) \ge \mathbb{E}_{q_\phi(z|x)}[\log p_\theta(x|z)] - D_{KL}(q_\phi(z|x) \| p(z)),$$

where the first term is reconstruction and the second is a regularizer keeping the posterior close to the prior [ESTABLISHED]. The **reparameterization trick** $z = \mu + \sigma \odot \epsilon$, $\epsilon \sim \mathcal{N}(0,I)$, makes sampling differentiable [ESTABLISHED]. VAEs generate diverse samples, interpolate smoothly in latent space, and support semi-supervised learning; limitations include blurry reconstructions and posterior collapse (latent variables ignored) [ESTABLISHED/EMERGING].

### 6.3 State-space models (SSMs) and Mamba

**State-space models** offer a linear-time alternative to quadratic attention. A continuous-time SSM $\dot{h}(t) = Ah(t) + Bx(t)$, $y(t) = Ch(t) + Dx(t)$ is discretized and implemented as a structured recurrent/convolutional layer [EMERGING]. **Mamba** (Gu & Dao, 2023) introduces input-dependent selection (S6) making the SSM parameters functions of the input, achieving transformer-quality language modeling with linear-time sequence processing [EMERGING/ESTABLISHED empirically]. SSMs are the leading challenger to transformer dominance for long sequences, though their generality beyond language is unproven [EMERGING].

## 7. Comparative Architecture Summary

| Architecture | Data type | Inductive bias | Complexity | Strengths | Weaknesses |
|---|---|---|---|---|---|
| MLP | Tabular/vectors | None (universal) | $O(Ld^2)$ | Simple, universal | Needs huge data, no structure |
| CNN | Images/grids | Spatial locality, translation equivariance | $O(k^2 cd)$ per layer | Sample-efficient vision | Poor for non-spatial data |
| RNN/LSTM/GRU | Sequences | Temporal order, recurrence | $O(T)$ sequential | Streaming, variable length | Slow training, long-range issues |
| Transformer | Sequences/sets | Content-based attention | $O(T^2)$ attention | Parallel, long-range | Quadratic cost, needs positions |
| GNN | Graphs | Relational, permutation-invariant | $O(E)$ per layer | Structured data | Over-smoothing, scaling |
| Autoencoder/VAE | Any (unsupervised) | Bottleneck/compression | Varies | Representation learning, generation | Blurry VAE reconstructions |
| SSM (Mamba) | Sequences | Linear recurrence + selection | $O(T)$ | Linear-time, long context | Emerging, less proven |

## 8. Open Problems

- **Long-context modeling:** attention's quadratic cost limits context to ~100K–1M tokens; efficient attention and SSMs are active research [EMERGING].
- **Architecture unification:** can one architecture handle all modalities optimally, or are specialized inductive biases necessary? The "one architecture" trend (transformers everywhere) vs. "right tool for the job" debate is unsettled [CONTESTED].
- **Positional encoding:** how to best encode order/position for transformers remains an open design question [EMERGING].
- **GNN expressiveness:** overcoming over-smoothing/squashing while scaling to massive graphs [EMERGING].
- **Neural architecture search:** automated architecture design (Chapter 027) could find better inductive biases than human-designed ones [EMERGING].

## 9. Worked Comparisons: Parameters, FLOPs, and Receptive Fields

### 9.1 Why CNNs are parameter-efficient on images

A fully connected layer mapping a $224 \times 224 \times 3$ image to 512 features requires $224 \cdot 224 \cdot 3 \cdot 512 \approx 77$M parameters and ignores spatial structure entirely. A $3\times3$ convolutional layer with 64 output channels uses $3 \cdot 3 \cdot 3 \cdot 64 = 1{,}728$ parameters—roughly 45,000× fewer—because weight sharing applies the same filter at every position [ESTABLISHED]. Stacking such layers grows the **receptive field** (the input region influencing one output) roughly linearly with depth: each $3\times3$ conv adds 2 pixels of radius, so a 20-layer stack sees a ~41×41 patch, and downsampling multiplies this geometrically [ESTABLISHED]. This is why CNNs learn translation-equivariant features with orders-of-magnitude fewer samples than MLPs on vision tasks [ESTABLISHED].

### 9.2 Transformer cost arithmetic

For a sequence of length $T$, hidden size $d$, and $L$ layers, self-attention costs $O(T^2 d)$ per layer for the $QK^\top$ product plus $O(T^2)$ memory for the attention matrix; the feed-forward blocks cost $O(T d^2)$ [ESTABLISHED]. At $T = 100{,}000$ and $d = 4096$, the attention matrix alone is $10^{10}$ entries (~40 GB in FP32), which is why long-context models rely on FlashAttention's IO-aware tiling (never materializing the full matrix), sparse/sliding-window attention, or linear-complexity alternatives [ESTABLISHED/EMERGING]. The feed-forward cost grows only linearly in $T$, so at extreme lengths attention dominates total compute unless approximated [ESTABLISHED].

### 9.3 RNN vs. transformer on the same task

An LSTM processing $T = 10{,}000$ tokens performs $T$ sequential steps, each a small matrix-vector product—latency-bound, poor GPU utilization, no parallelism across time [ESTABLISHED]. A transformer processes all tokens in parallel: on modern hardware it is dramatically faster to *train* despite higher total FLOPs, because matrix-matrix parallelism saturates the GPU [ESTABLISHED]. The tradeoff: RNN inference is $O(1)$ memory per step and naturally streaming (process token $t$ as it arrives); transformer inference with KV-caching is $O(T)$ memory and effectively requires the full prefix [ESTABLISHED]. This is why RNNs persist in embedded/streaming audio and why hybrid architectures (Mamba, RWKV, sliding-window transformers) are actively researched [EMERGING].

## 10. Choosing an Architecture: Decision Framework and Failure Modes

### 10.1 Selection heuristics

| Data structure | Default choice | Alternatives worth testing |
|---|---|---|
| Images (natural, medical, satellite) | CNN (ResNet/EfficientNet) or ViT | ConvNeXt, hybrid CNN-transformer |
| Text/language | Decoder-only transformer | Encoder-decoder for seq2seq; SSM for long context |
| Tabular | GBM (Chapter 021) — often beats deep nets | MLP with embeddings, TabTransformer, FT-Transformer |
| Graphs/molecules | GNN (GAT/GIN/heterogeneous) | Transformer on serialized graph, kernel methods |
| Sequences needing streaming | RNN/LSTM or SSM | Chunked transformer with KV cache |
| Unsupervised representation | VAE, MAE, contrastive encoder | Normalizing flows, diffusion autoencoders |
| Reinforcement learning | CNN/MLP actor-critic, transformers for LLM agents | World models, decision transformers |

[ESTABLISHED as engineering consensus; specific winners are task-dependent]

### 10.2 Common architecture failure modes

- **Inductive-bias mismatch:** applying a transformer to small tabular datasets ($n < 10^4$) underperforms GBMs because attention has no useful prior for irregular features [ESTABLISHED].
- **Over-smoothing in deep GNNs:** beyond ~4–6 message-passing layers, node embeddings become indistinguishable; mitigations include residual connections, jumping knowledge, and shallow models [ESTABLISHED].
- **ViT data hunger:** pure transformers on images need large datasets or heavy augmentation to match CNNs; hybrid designs (CvT, CoAtNet) recover the gap [ESTABLISHED].
- **Positional encoding extrapolation:** transformers trained at length $T$ often fail at $T' > T$ unless positional encodings are designed for extrapolation (ALiBi, RoPE scaling) [EMERGING].
- **Mode collapse in VAEs:** the KL term can force the posterior to the prior, ignoring latent information; mitigations include free-bits, KL annealing, and $eta$-VAE tuning [ESTABLISHED].

## 11. Hybrid and Emerging Architectures

### 12.1 Why hybrids are emerging

No single inductive bias fits all data; real-world tasks often mix modalities and structures [ESTABLISHED]. Hybrid architectures combine biases: CNN front-ends for local feature extraction feeding transformers for global reasoning; GNN layers inside transformers for relational structure; state-space layers for efficient long-sequence processing [EMERGING]. The design question is where to place the boundary—too much specialization loses generality, too little loses efficiency [EMERGING].

### 12.2 Notable hybrid families

- **ConvNeXt / CoAtNet:** modernized CNNs borrowing transformer design choices (LayerNorm, larger kernels, GELU) to close the gap with ViTs while retaining convolutional efficiency [ESTABLISHED].
- **CvT / LeViT:** transformers with convolutional token embedding and hierarchical stages—CNN's inductive bias + transformer's attention [ESTABLISHED].
- **Graph-transformer hybrids:** Graphormer adds spatial/edge encodings to self-attention for molecular graphs; GPS (General, Powerful, Scalable) interleaves message-passing and global attention layers [EMERGING].
- **Mamba/SSM hybrids:** Jamba, Zamba interleave transformer attention layers with Mamba SSM layers—attention for precise retrieval, SSM for efficient long-context scanning [EMERGING].
- **RWKV:** linear-attention RNN with transformer-like parallel training; claims transformer-quality language modeling at RNN inference cost [EMERGING].
- **RetNet / linear attention:** recursive linear attention variants achieving constant-memory inference with parallel training [EMERGING].

### 12.3 Mixture-of-experts as architectural scaling

**MoE** replaces dense feed-forward layers with sparse expert layers: a router selects top-$k$ experts per token, activating only a fraction of parameters per forward pass [ESTABLISHED]. This decouples total parameter count from per-token compute—models with 1T+ total parameters but ~10B active per token [ESTABLISHED]. Challenges: load balancing (prevent expert collapse), routing instability, communication overhead in distributed training, and difficulty in fine-tuning (routers resist adaptation) [ESTABLISHED/EMERGING]. MoE is the dominant scaling strategy for frontier LLMs as of 2024–2025 [ESTABLISHED].

### 12.4 When hybrids win vs. lose

Hybrids win when: data has mixed structure (images with global dependencies), compute is constrained (edge devices need CNN efficiency + some attention), or modality requires both local and global reasoning [EMERGING]. They lose when: the added complexity isn't justified by the task (pure transformers often suffice), training infrastructure doesn't support the hybrid ops, or the inductive biases conflict (e.g., convolutional locality assumption violated by globally-structured data) [ESTABLISHED]. The empirical rule: match the hybrid's components to the data's actual structure, not to architectural fashion [ESTABLISHED as engineering guidance].

## 12. State-Space Models in Detail: From S4 to Mamba

### 13.1 The SSM formulation

A continuous-time linear SSM maps input $x(t)$ to output $y(t)$ through latent state $h(t)$:

$$\dot{h}(t) = Ah(t) + Bx(t), \qquad y(t) = Ch(t) + Dx(t),$$

where $A \in \mathbb{R}^{n \times n}$, $B \in \mathbb{R}^{n 	imes 1}$, $C \in \mathbb{R}^{1 \times n}$, $D \in \mathbb{R}$ [ESTABLISHED]. Discretization (zero-order hold with step $\Delta$) yields a recurrent form $h_t = \bar{A}h_{t-1} + \bar{B}x_t$, $y_t = Ch_t + Dx_t$ that can be computed as a parallel scan or as a structured convolution [ESTABLISHED].

### 13.2 S4: the structured breakthrough

The original S4 model (Gu et al., 2021) made SSMs competitive with transformers by: (i) using **HiPPO initialization** for $A$ to capture long-range dependencies; (ii) restricting $A$ to **diagonal plus low-rank (DPLR)** structure enabling $O(n)$ state updates; (iii) computing the convolution kernel in $O(L \log L)$ via FFT; (iv) making parameters input-independent (LTI—linear time-invariant) [ESTABLISHED]. S4 matched transformer quality on language modeling with linear-time complexity [ESTABLISHED].

### 13.3 Mamba: input-dependent selection

Mamba (Gu & Dao, 2023) addresses S4's key limitation—LTI systems can't selectively remember or forget information based on input content. It introduces **selective state spaces (S6)**: $B$, $C$, and $\Delta$ become functions of the input $x_t$ via learned projections [ESTABLISHED]. This gives the model transformer-like content-awareness while retaining linear-time recurrence: the selective scan can be computed in parallel during training (like attention) and recurrently during inference (like RNN) [ESTABLISHED]. Empirically, Mamba matches transformer quality on language modeling while scaling linearly in sequence length [ESTABLISHED].

### 13.4 Practical tradeoffs

SSMs offer: linear-time inference (constant memory per token vs. transformer's growing KV cache), efficient long-context processing, and hardware-friendly recurrent inference [ESTABLISHED]. They lack: the precise content-based retrieval of attention (finding a specific fact in a long context is harder without explicit attention), mature tooling/ecosystem, and proven generality beyond language [EMERGING]. Hybrid models (Jamba, Zamba) interleave attention and SSM layers to get both benefits [EMERGING]. The field is young—SSMs may become the dominant architecture for long-context applications, or remain a niche for efficiency-critical deployments [EMERGING].

## 13. Conclusion / Synthesis

Neural architectures are the embodiment of inductive bias: CNNs encode spatial structure, RNNs encode temporal recurrence, transformers encode content-based attention, GNNs encode relational structure, VAEs encode probabilistic compression, and SSMs encode linear recurrence. The transformer has become the dominant general-purpose architecture due to its parallelizability and scalability, but specialized architectures remain superior for their native domains. The field's trajectory—toward unified, scalable architectures that subsume domain-specific ones—reflects the "bitter lesson" that computation and generality often beat clever engineering.

## Cross-References

- Chapter 016 (Foundations of ML and SLT; AIIS-04-016) — generalization and capacity theory.
- Chapter 023 (NN Foundations; AIIS-05-023) — perceptrons, backprop, and training fundamentals these architectures build on.
- Chapter 025 (Training Neural Networks; AIIS-05-025) — optimizers, distributed training, and techniques for scaling these architectures.
- Chapter 026 (Representation Learning; AIIS-05-026) — what these architectures learn internally.
- Chapter 027 (Advanced Architectures; AIIS-05-027) — scaling, MoE, NAS, and exotic architectures.
- Chapter 031-range (Generative AI; AIIS-06-*) — VAEs, transformers, and diffusion as generative foundations.
- Chapter 032-range (NLP/Speech; AIIS-07-*) — transformers for language and speech.
- Chapter 033-range (Computer Vision; AIIS-08-*) — CNNs and ViTs for vision.

## References / Further Reading

- LeCun, Y., Bengio, Y., & Hinton, G. (2015). "Deep learning." *Nature* 521: 436–444.
- Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press.
- Krizhevsky, A., Sutskever, I., & Hinton, G. E. (2012). "ImageNet classification with deep convolutional neural networks." *NeurIPS*. (AlexNet)
- Simonyan, K., & Zisserman, A. (2015). "Very deep convolutional networks for large-scale image recognition." (VGG)
- Szegedy, C., et al. (2015). "Going deeper with convolutions." (GoogLeNet/Inception)
- He, K., Zhang, X., Ren, S., & Sun, J. (2016). "Deep residual learning for image recognition." *CVPR*. (ResNet)
- Hochreiter, S., & Schmidhuber, J. (1997). "Long short-term memory." *Neural Computation* 9(8): 1735–1780.
- Cho, K., et al. (2014). "Learning phrase representations using RNN encoder-decoder for statistical machine translation." *EMNLP*. (GRU)
- Vaswani, A., et al. (2017). "Attention is all you need." *NeurIPS*. (Transformer)
- Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2019). "BERT: Pre-training of deep bidirectional transformers for language understanding." *NAACL*.
- Radford, A., et al. (2019). "Language models are unsupervised multitask learners." (GPT-2)
- Brown, T., et al. (2020). "Language models are few-shot learners." *NeurIPS*. (GPT-3)
- Dosovitskiy, A., et al. (2020). "An image is worth 16x16 words: Transformers for image recognition at scale." (ViT)
- Kipf, T. N., & Welling, M. (2017). "Semi-supervised classification with graph convolutional networks." *ICLR*. (GCN)
- Hamilton, W. L., Ying, R., & Leskovec, J. (2017). "Inductive representation learning on large graphs." (GraphSAGE)
- Veličković, P., et al. (2018). "Graph attention networks." *ICLR*. (GAT)
- Xu, K., et al. (2019). "How powerful are graph neural networks?" *ICLR*. (GIN)
- Kingma, D. P., & Welling, M. (2014). "Auto-encoding variational bayes." *ICLR*. (VAE)
- Gu, A., & Dao, T. (2023). "Mamba: Linear-time sequence modeling with selective state spaces." arXiv:2312.00752.
- Dao, T., et al. (2022). "FlashAttention: Fast and memory-efficient exact attention with IO-awareness." *NeurIPS*.
- Tay, Y., Dehghani, M., Bahri, D., & Metzler, D. (2022). "Efficient transformers: A survey." *ACM Computing Surveys*.

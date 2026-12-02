---
id: self-supervised-representations
title: "Self-Supervised Representation Learning: Contrastive, Predictive, and Generative Approaches"
domain: deep_learning
subdomain: representation_learning
abstract: "A comprehensive treatise on self-supervised learning: contrastive methods (SimCLR, MoCo, BYOL), masked autoencoders, predictive coding, and applications to vision and language."
keywords: ["self-supervised learning", "contrastive learning", "SimCLR", "MoCo", "BYOL", "masked autoencoder", "representation learning"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Chen, T. et al. (2020). A simple framework for contrastive learning of visual representations. ICML 2020."
  - "He, K. et al. (2020). Momentum contrast for unsupervised visual representation learning. CVPR 2020."
  - "Grill, J.-B. et al. (2020). Bootstrap your own latent. NeurIPS 2020."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/27_DEEP_LEARNING/15_self_supervised_representations.md
document_type: document
last_reviewed: 2026-11-25
---

# Self-Supervised Representation Learning

## The label scarcity problem

Supervised learning requires large labeled datasets — expensive and slow. Self-supervised learning learns representations from unlabeled data by solving **pretext tasks** whose solution requires understanding structure.

## Contrastive learning

Learn embeddings where augmented views of same instance are close, different instances are far apart.

### InfoNCE loss

```
L = -log [ exp(sim(z_i, z_i^+) / τ) / Σ_j exp(sim(z_i, z_j) / τ) ]
```

where:
- `z_i` = embedding of instance i
- `z_i^+` = embedding of augmented view of i (positive)
- `z_j` = embeddings of other instances (negatives)
- `τ` = temperature parameter
- `sim` = cosine similarity

### Key methods

#### SimCLR (Chen et al., 2020)

Simple framework:
1. Apply two random augmentations to each image.
2. Encode both views with shared encoder.
3. Project to embedding space.
4. Minimize contrastive loss.

**Key ingredients**: strong augmentations (crop, color jitter, blur), large batch negatives, projection head.

#### MoCo (He et al., 2020)

Momentum Contrast:
- **Query encoder**: processes current batch.
- **Key encoder**: momentum update of query encoder.
- **Queue**: maintain large queue of negative keys.

Enables large effective batch size without large batch — memory efficient.

#### BYOL (Grill et al., 2020)

Bootstrap Your Own Latent:
- **Online network**: processes augmented view.
- **Target network**: momentum update, processes another augmented view.
- Predict online representation from target representation.

**No negatives needed** — collapse prevented by asymmetric architecture and stop-gradient.

#### SimSiam (Chen & He, 2021)

Simplified BYOL without momentum encoder — stop-gradient prevents collapse.

## Masked autoencoders (MAE)

He et al. (2022): mask 75% of image patches, reconstruct pixels.

### Architecture

1. Divide image into patches.
2. Mask 75% of patches randomly.
3. Encode visible patches only (asymmetric encoder).
4. Decoder reconstructs all patches.

**Loss**: MSE on masked patches only.

**Benefits**:
- Simple, effective.
- Efficient (only encode visible patches).
- Scales well to large models.
- Learns semantic representations.

## Predictive methods

### DINO (Caron et al., 2021)

Self-distillation with no labels:
- **Teacher**: momentum encoder, processes augmented view.
- **Student**: processes another augmented view.
- Predict teacher's output distribution.

Emergent properties: attention maps segment objects without supervision.

### data2vec

Predict latent representations of masked tokens instead of raw pixels/tokens — works across modalities.

### I-JEPA (Image Joint Embedding Predictive Architecture)

LeCun's JEPA: predict representations of masked regions rather than pixels — avoids pixel-level detail, focuses on semantics.

## Language model pretraining

LLMs are ultimate self-supervised learners:

- **Autoregressive**: predict next token (GPT).
- **Masked language modeling**: predict masked tokens (BERT).

Pretraining on massive text provides strong representations for downstream tasks.

## Evaluation

### Linear probe

Freeze learned representations, train linear classifier on top. Measures representation quality without fine-tuning.

### Fine-tuning

Fine-tune entire network on downstream task. Usually better than linear probe but requires more computation.

### Few-shot learning

Evaluate on tasks with very few labeled examples — measures transfer learning ability.

## Applications

### Computer vision

- **Image classification**: pretrained representations improve accuracy.
- **Object detection**: backbone networks use self-supervised pretraining.
- **Segmentation**: encoder pretraining improves segmentation.

### Natural language processing

- **Language models**: pretrained transformers for various tasks.
- **Sentence embeddings**: contrastive learning for semantic similarity.

### Other domains

- **Audio**: wav2vec for speech recognition.
- **Graphs**: self-supervised graph representation learning.
- **Time series**: contrastive learning for forecasting.

## Self-supervised vs. supervised

| Aspect | Self-supervised | Supervised |
|--------|-----------------|------------|
| Labels needed | None | Many |
| Data requirements | Large unlabeled | Large labeled |
| Representation quality | Often better | Task-specific |
| Transfer learning | Excellent | Good |
| Training cost | High (pretraining) | Lower |
| Fine-tuning | Required | Direct use |

## Modern trends

### Scaling laws

Self-supervised learning scales with compute/data — larger models learn better representations.

### Foundation models

Pretrained models (CLIP, GPT, DINO) serve as foundation for downstream tasks — "pretrain once, adapt many."

### Multimodal self-supervision

CLIP contrasts image-text pairs — learns joint vision-language representations without labels.

## Challenges

### Negative sampling

Contrastive methods need negatives — how to choose? Hard negatives improve but expensive to find.

### Collapse

Without proper regularization, models collapse to trivial solutions (all embeddings same). BYOL/SimSiam solve via architecture tricks.

### Domain gap

Pretrained representations may not transfer well to very different domains.

## Historical context

- **2006**: Deep belief networks (Hinton) — early self-supervised.
- **2014**: Word2vec — self-supervised word embeddings.
- **2018**: BERT — masked language modeling.
- **2020**: SimCLR, MoCo — contrastive learning revolution.
- **2021+**: Self-supervised pretraining standard for foundation models.

## References within the treatise

Chen et al. (2020) SimCLR; He et al. (2020) MoCo; Grill et al. (2020) BYOL; Chen & He (2021) SimSiam; He et al. (2022) MAE; Caron et al. (2021) DINO; LeCun (2019) path to autonomous ML.

---

# Part II: Formal Analysis and Worked Examples

## InfoNCE as a bound on mutual information

The contrastive objective has a precise information-theoretic reading. Let $z_i$ and $z_i^+$ be embeddings of two augmented views of instance $i$, and let $z_j$ ($j \neq i$) be embeddings of other instances in the batch. The InfoNCE loss

$$\mathcal{L}_{\text{NCE}} = -\mathbb{E}\left[\log \frac{\exp(\mathrm{sim}(z_i, z_i^+)/\tau)}{\sum_{j=1}^{N} \exp(\mathrm{sim}(z_i, z_j)/\tau)}\right]$$

is, up to a constant, an upper bound on the negative mutual information between the two views:

$$\mathcal{L}_{\text{NCE}} \ge -I(z_i; z_i^+) + \log N.$$

The $\log N$ term is the price of distinguishing one positive among $N$ candidates: with batch size $N = 4096$, even a perfect representation pays at least $\log 4096 \approx 8.3$ nats of loss. Minimizing InfoNCE therefore maximizes a lower bound on the mutual information between augmented views — which is precisely the semantic content that survives augmentation. This explains two empirical facts: larger batches help (more negatives → tighter bound, until saturation), and temperature $\tau$ controls the hardness weighting — small $\tau$ sharpens the softmax, focusing gradient on the hardest negatives and effectively increasing the penalty for confusing similar instances.

**Derivation sketch.** Write the softmax denominator as $\sum_j p(j|i)$ where $p(j|i) \propto \exp(\mathrm{sim}/\tau)$. The loss is the cross-entropy of predicting the positive index $j = i$ given $z_i$; by the standard variational bound on mutual information (the "InfoNCE bound" of Oord et al., 2018, building on Gutmann & Hyvärinen's noise-contrastive estimation), this cross-entropy upper-bounds $-I + \log N$. The bound is tight when the critic $\exp(\mathrm{sim}/\tau)$ is proportional to the true density ratio $p(z_i^+|z_i)/p(z_i^+)$.

## Worked example: InfoNCE with concrete numbers

Take batch size $N = 4$, embeddings on the unit circle with cosine similarity as the metric, temperature $\tau = 0.1$. Suppose instance 1's two views have embeddings at angles $0^\circ$ and $10^\circ$ (cosine similarity $\cos 10^\circ \approx 0.985$), while the other instances' embeddings sit at $90^\circ, 180^\circ, 270^\circ$. For anchor $z_1$ at $0^\circ$:

- Numerator: $\exp(0.985/0.1) = \exp(9.85) \approx 1.9 \times 10^4$.
- Denominator adds $\exp(\cos 90^\circ/0.1) + \exp(\cos 180^\circ/0.1) + \exp(\cos 270^\circ/0.1) = e^0 + e^{-10} + e^0 \approx 1 + 0.00005 + 1 = 2.00005$.
- Probability assigned to the positive: $\approx 1.9\times10^4 / (1.9\times10^4 + 2) \approx 0.9999$, loss $\approx 10^{-4}$.

Now suppose a *bad* representation collapses everything to the same point: all similarities = 1, so each term in the softmax is $e^{10}$ and the positive probability is exactly $1/4$ — loss $= \log 4 \approx 1.386$. The contrastive loss is thus minimized only when positives are closer than *all* negatives, which is exactly the anti-collapse pressure.

## Why BYOL does not collapse: a stability analysis

BYOL and SimSiam achieve contrastive-quality representations **without negatives**, which seems paradoxical: with no repulsive term, what stops all embeddings from collapsing to a constant? The answer is architectural asymmetry plus stop-gradient. Consider the prediction loss $\mathcal{L} = \|q_\theta(z_\text{online}) - z_\text{target}\|^2$ where the target is produced by a momentum-updated (BYOL) or detached (SimSiam) network. If the online network collapsed to output a constant $c$, the loss would be $\|c - z_\text{target}\|^2$, which is minimized only if $z_\text{target}$ is also constant — but the target network's weights are an exponential moving average of the online network's *past* weights. A collapse would have to be self-consistent across the EMA lag, and the moving target continually changes, injecting just enough asymmetry that the only stable fixed point is a non-trivial representation. Empirically, removing either the momentum encoder or the stop-gradient in BYOL/SimSiam leads to collapse within a few epochs — verified by the near-constant pairwise cosine similarities of embeddings. This is sometimes summarized as: **contrastive methods prevent collapse with negatives; non-contrastive methods prevent it with asymmetry**.

## MAE: reconstruction as representation learning

The masked autoencoder objective is deceptively simple: mask fraction $p = 0.75$ of patches, encode the visible $25\%$, decode all positions, minimize per-pixel MSE on masked patches only. Why does this learn semantics rather than texture? Because the encoder never sees masked content — it must infer *what* is missing from context, which forces it to model object-level structure (a dog's ear implies a head, body, legs). The asymmetric encoder–decoder split is crucial: the heavy encoder processes only visible patches (cheap), while the lightweight decoder handles the full sequence for reconstruction. He et al. reported that MAE-pretrained ViTs outperform supervised-pretrained ViTs on downstream detection and segmentation when fine-tuned, particularly in low-label regimes — the reconstruction task acts as a data-efficient prior.

One subtlety: MAE's pixel-space loss ignores the unmasked patches during training, so the decoder's output on visible regions is unconstrained; only masked-region MSE shapes the learned representation. This differs from BERT-style masked modeling, which predicts discrete tokens and therefore implicitly learns a vocabulary-level abstraction rather than raw signal reconstruction.

## Method comparison at a glance

| Method | Signal | Negatives? | Collapse prevention | Best suited for |
|---|---|---|---|---|
| SimCLR | contrastive | yes (batch) | negatives | vision, moderate scale |
| MoCo | contrastive | yes (queue) | negatives + momentum | memory-efficient vision |
| BYOL | predictive | no | asymmetry + EMA | vision without negatives |
| SimSiam | predictive | no | stop-gradient | simplest non-contrastive |
| MAE | generative | n/a | reconstruction target | vision pretraining |
| DINO | self-distillation | implicit | centering + sharpening | ViTs, emergent attention |
| CLIP | contrastive | yes (batch) | negatives | vision–language alignment |
| BERT/MLM | generative | n/a | masked prediction | language understanding |
| JEPA | predictive | n/a | latent targets | avoiding pixel-level detail |

## Training dynamics and practical details

Contrastive methods are sensitive to augmentation strength: too weak and the task is trivial (views already identical), too strong and positives become semantically different (over-cropping removes the object). SimCLR's recipe — random resized crop (scale 0.08–1.0), color jitter, grayscale, blur — was tuned to preserve object identity while destroying low-level statistics. The projection head (a small MLP applied after the encoder) matters more than it appears: it absorbs the contrastive loss's invariances, letting the encoder retain richer features for downstream tasks; discarding the head at evaluation consistently beats keeping it.

For MAE, the masking ratio has a sweet spot around 75% for images — lower ratios make reconstruction too easy and the encoder learns little; higher ratios remove too much context. For videos and other modalities the optimal ratio differs, which is why data2vec's latent-prediction formulation (predict masked *representations*, not raw inputs) generalizes better across modalities.

## Evaluation pitfalls

Linear-probe accuracy is the standard metric but can mislead: a method that learns features aligned with the probe's inductive bias scores well even if representations are poor for other tasks. Few-shot evaluation and k-NN classification on frozen embeddings give complementary signals. Always report the fine-tuned number too, since downstream use almost always involves some adaptation. Beware of comparing methods trained for different numbers of epochs or on different data subsets — SSL methods scale predictably with compute, so undertrained baselines flatter new methods unfairly.

## Exercises

1. Show that with $N$ negatives and perfect similarity separation, the minimum achievable InfoNCE loss is $\log N$. Compute it for batch sizes 256, 4096, 65536.
2. In the BYOL collapse analysis, explain why the EMA target cannot be replaced by a second independently initialized network trained with the same loss — what goes wrong?
3. Implement a minimal SimCLR-style contrastive loss in NumPy for a batch of 8 embeddings and verify that gradients push positives together and negatives apart.
4. For MAE, argue why masking 90% of patches might hurt more than masking 50% or 75% — what information-theoretic quantity is being starved?

## Further reading

- Chen et al. (2020), ICML — SimCLR framework and augmentation study.
- He et al. (2020), CVPR — MoCo momentum contrast and queue.
- Grill et al. (2020), NeurIPS — BYOL non-contrastive learning.
- Chen & He (2021) — SimSiam stop-gradient analysis.
- He et al. (2022), CVPR — Masked Autoencoders.
- Oord et al. (2018), arXiv — Contrastive Predictive Coding (InfoNCE origin).

---

# Part III: Extensions and Research Frontiers

## Cross-modal self-supervision

CLIP extends contrastive learning across modalities: image and text encoders are trained jointly so that matching pairs have high cosine similarity in a shared embedding space. The key insight is that the supervision signal is *free* — every image on the web has an associated caption, alt text, or filename, providing millions of weakly aligned pairs without manual labeling. Two design choices proved critical: (1) a large batch (32k) so each image sees many in-batch text negatives, and (2) training on raw noisy pairs rather than cleaned data — ALIGN demonstrated that scale compensates for noise, reaching strong zero-shot performance with 1.8B pairs collected by simple heuristic matching.

The resulting embeddings support zero-shot classification by computing cosine similarity between an image embedding and text embeddings of candidate class names (e.g., "a photo of a cat" vs "a photo of a dog"). This reframes classification as retrieval in a learned joint space — a paradigm shift from fixed label sets to open-vocabulary recognition.

## Self-supervised learning for language

Language models are the most successful SSL systems in absolute terms. Autoregressive pretraining (GPT-style next-token prediction) and masked language modeling (BERT-style) learn representations from raw text at scales of trillions of tokens. The pretext task differs from vision in a subtle way: predicting the next token requires modeling syntax, semantics, and world knowledge simultaneously, and the sheer scale of text data means the model sees more linguistic structure than any human could in a lifetime. Instruction tuning and RLHF then adapt these base representations to follow human intent — the SSL pretraining provides the knowledge, the post-training provides the alignment.

wav2vec 2.0 applies the same recipe to speech: quantize audio into discrete units via a learned codebook, mask spans, and predict the quantized targets — end-to-end speech recognition with a fraction of the labeled data previously required.

## JEPA and the move beyond pixel prediction

LeCun's Joint Embedding Predictive Architecture (I-JEPA for images, V-JEPA for video) argues that predicting raw pixels wastes capacity on irrelevant detail — textures, lighting, exact pixel values. Instead, predict the *latent representation* of masked regions from visible context, in embedding space. This avoids the "shortcut" solutions generative models can exploit (memorizing local statistics) and focuses learning on semantic content. The trade-off: JEPA models are harder to train stably (latent collapse is a risk mitigated by exponential moving averages and regularization) and lack the generative versatility of diffusion or autoregressive models — they excel at representation learning and planning but cannot directly synthesize outputs.

## Scaling behavior

Self-supervised methods obey predictable scaling laws similar to supervised learning: loss decreases as a power law in compute, model size, and data. For contrastive vision models, accuracy on linear probes improves roughly logarithmically with batch size and model capacity until saturation. For language models, the Chinchilla scaling analysis showed that for a fixed compute budget, model size and training tokens should be scaled proportionally — a finding that reshaped how SSL pretraining budgets are allocated. Practically, this means SSL research is increasingly a question of *efficient scaling*: better data curation, better augmentation strategies, and architectural improvements that extract more learning signal per FLOP.

## Open problems

1. **Theoretical understanding**: why do contrastive methods learn semantically meaningful features rather than exploiting augmentation artifacts? Recent work connects SSL to clustering, spectral methods, and the neural tangent kernel, but a complete theory remains elusive.
2. **Multimodal unification**: can a single SSL objective learn jointly from images, text, audio, video, and sensor data without modality-specific architectures? CLIP-style contrastive alignment is one answer; unified embedding models (e.g., ImageBind, which aligns six modalities through a shared image "pivot") are an active frontier.
3. **Efficiency**: SSL pretraining is compute-hungry; distillation, quantization-aware SSL, and smaller-data recipes (e.g., DINOv2's curated data) aim to democratize access.
4. **Evaluation**: linear probes and fine-tuning accuracy measure task performance but not representation quality per se. Probing for compositionality, causal structure, and robustness remains an open measurement problem.

A useful mental model for practitioners: SSL pretraining is best thought of as *buying a better initialization*. The pretrained encoder encodes generic visual or linguistic structure; downstream fine-tuning then specializes it. The return on investment is highest when labeled data is scarce — with abundant labels, supervised training from scratch can match or exceed SSL+fine-tuning at similar compute. Conversely, in the low-data regime (hundreds to thousands of labels), SSL pretraining routinely provides double-digit accuracy gains, which is why it has become the default first stage of modern vision and language pipelines.

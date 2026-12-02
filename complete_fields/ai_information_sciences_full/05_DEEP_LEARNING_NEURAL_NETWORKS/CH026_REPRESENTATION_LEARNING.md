---
domain_id: AIIS-05-026
title: "Representation Learning: Embeddings, Latent Spaces, and What Neural Networks Learn"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div04rem-05
keywords: [representation learning, embeddings, latent space, feature learning, word embeddings, contrastive learning, disentangled representations, dimensionality reduction, manifold learning, word2vec, BERT embeddings]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/05_DEEP_LEARNING_NEURAL_NETWORKS/CH026_REPRESENTATION_LEARNING.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Representation Learning: Embeddings, Latent Spaces, and What Neural Networks Learn

## Abstract

The central promise of deep learning is that neural networks learn useful representations automatically, replacing hand-engineered features. This chapter examines what representation learning actually means: the shift from hand-crafted features to learned embeddings, the geometry of latent spaces, and the objectives that shape them. It covers word embeddings (word2vec, GloVe, contextual embeddings like BERT), contrastive and self-supervised objectives that produce transferable representations, dimensionality reduction and manifold learning as classical precursors, and the properties that make embeddings useful—linear separability, compositionality, and alignment across modalities. It also addresses the hard open problems: disentanglement, interpretability of latent dimensions, representation collapse, and the geometry underlying emergent abilities in large models.

## Keywords

representation learning, embeddings, latent space, feature learning, word2vec, GloVe, contextual embeddings, contrastive learning, disentangled representations, dimensionality reduction, manifold learning, self-supervised learning

## 1. The Representation Learning Hypothesis

### 1.1 From hand-crafted features to learned representations

Classical ML required domain experts to design features: SIFT for images, bag-of-words for text, hand-tuned descriptors for audio [ESTABLISHED]. **Representation learning** replaces this with learned transformations: a neural network $f_\theta: \mathcal{X} \to \mathbb{R}^d$ maps raw inputs to a latent space where downstream tasks become linearly separable or simple [ESTABLISHED]. The hypothesis: if the representation captures the underlying factors of variation, a simple classifier on top suffices [ESTABLISHED].

The success of deep learning is largely a success of representation learning: CNNs learn hierarchical visual features (edges → textures → parts → objects), transformers learn contextual token representations, and self-supervised objectives learn transferable features without labels [ESTABLISHED].

### 1.2 What makes a representation good?

Properties of useful representations [ESTABLISHED]:

- **Linear separability:** classes/attributes linearly separable in the latent space.
- **Compositionality:** meaningful combinations of concepts form predictable directions (e.g., "king" − "man" + "woman" ≈ "queen").
- **Smoothness:** similar inputs map to nearby points; small input changes cause small representation changes.
- **Invariance:** representations are invariant to irrelevant variations (lighting, pose, synonyms) and sensitive to relevant ones.
- **Disentanglement:** distinct factors of variation (color, shape, size) occupy independent dimensions [EMERGING/HYPOTHESIS].
- **Alignment:** representations from different modalities (text/image/audio) occupy compatible spaces [ESTABLISHED for CLIP-style models].

## 2. Word Embeddings and Distributional Semantics

### 2.1 Distributional hypothesis

The **distributional hypothesis** (Harris, 1954; Firth, 1957): "You shall know a word by the company it keeps"—words appearing in similar contexts have similar meanings [ESTABLISHED/HISTORICAL]. Word embeddings operationalize this: map words to vectors such that distributional similarity becomes geometric proximity [ESTABLISHED].

### 2.2 word2vec

**word2vec** (Mikolov et al., 2013) trains a shallow neural network on word prediction: **CBOW** predicts a target word from context words; **skip-gram** predicts context words from a target word [ESTABLISHED]. The training objective is maximum likelihood of context prediction; the learned hidden-layer weights become the embeddings [ESTABLISHED]. Key results [ESTABLISHED]:

- Semantic and syntactic regularities emerge as linear directions: $\vec{king} - \vec{man} + \vec{woman} \approx \vec{queen}$.
- Embeddings capture analogies as parallelograms in vector space.
- Negative sampling approximates the softmax over the vocabulary for efficiency.

### 2.3 GloVe and other static embeddings

**GloVe** (Pennington et al., 2014) factorizes a word–word co-occurrence matrix via weighted least squares, combining global corpus statistics with local context windows [ESTABLISHED]. Other static methods: fastText (subword information for morphology and rare words), PPMI/SVD factorization [ESTABLISHED].

### 2.4 Contextual embeddings

Static embeddings give one vector per word regardless of context; **contextual embeddings** produce different vectors for the same word in different sentences [ESTABLISHED]. **BERT** (Devlin et al., 2019) uses bidirectional transformer context: each token's representation depends on all other tokens via masked language model pretraining [ESTABLISHED]. Contextual embeddings dominate modern NLP, capturing polysemy ("bank" as financial institution vs. river bank) [ESTABLISHED]. Sentence/document embeddings (SBERT, Universal Sentence Encoder) aggregate token representations for retrieval and similarity [ESTABLISHED].

### 2.5 Multimodal embeddings

**CLIP** (Radford et al., 2021) learns joint image–text embeddings via contrastive learning on 400M image–caption pairs: images and their captions are pulled together, mismatched pairs pushed apart [ESTABLISHED]. This enables zero-shot image classification (embed class names as text, compare to image embedding) and cross-modal retrieval [ESTABLISHED]. Similar approaches extend to audio (CLAP), video, and other modalities [EMERGING].

## 3. Objectives That Shape Representations

### 3.1 Supervised representations

Training a classifier on labels produces representations optimized for that classification task; intermediate layers learn increasingly abstract features [ESTABLISHED]. The penultimate layer (pre-softmax) is often used as a feature embedding for downstream tasks (transfer learning, Chapter 020) [ESTABLISHED].

### 3.2 Self-supervised objectives

Self-supervised learning creates supervision from the data itself [ESTABLISHED]:

- **Contrastive learning:** pull representations of augmented views of the same input together, push different inputs apart (SimCLR, MoCo, BYOL) [ESTABLISHED]. The NT-Xent loss: $\mathcal{L} = -\log \frac{\exp(\text{sim}(z_i, z_j)/\tau)}{\sum_k \exp(\text{sim}(z_i, z_k)/\tau)}$ where $z_i, z_j$ are augmented views [ESTABLISHED].
- **Masked prediction:** predict masked tokens (BERT) or masked image patches (MAE) from visible context [ESTABLISHED].
- **Autoregressive:** predict next token/patch (GPT, PixelCNN) [ESTABLISHED].
- **Jigsaw/rotation prediction:** predict spatial transformations applied to images [ESTABLISHED].

These objectives learn representations that transfer to downstream tasks with minimal fine-tuning [ESTABLISHED].

### 3.3 Dimensionality reduction and manifold learning

Classical methods provide geometric intuition for representation learning [ESTABLISHED]:

- **PCA:** linear projection maximizing variance; finds principal components via eigendecomposition of covariance matrix [ESTABLISHED].
- **t-SNE, UMAP:** nonlinear embeddings preserving local neighborhood structure for visualization; not suitable for downstream ML (no out-of-sample extension for t-SNE) [ESTABLISHED].
- **Isomap, LLE, Laplacian eigenmaps:** manifold learning assuming data lies on low-dimensional manifold; preserve geodesic distances or local linearity [ESTABLISHED].
- **Autoencoder bottleneck:** learned nonlinear dimensionality reduction (Chapter 024) [ESTABLISHED].

Modern representation learning can be viewed as learned manifold learning: neural networks learn to flatten the data manifold into a space where classes are separable [EMERGING as theoretical framing].

## 4. Geometry of Latent Spaces

### 4.1 The manifold hypothesis

Real-world data lies on low-dimensional manifolds embedded in high-dimensional space: images of faces form a manifold parameterized by pose, lighting, identity; text lies on a manifold of grammatical/semantic structure [ESTABLISHED as hypothesis; HYPOTHESIS as precise claim]. Neural networks learn to unfold these manifolds into flat latent spaces where linear classification suffices [EMERGING/HYPOTHESIS].

### 4.2 Linear representations hypothesis

Recent work suggests that large models represent concepts as **linear directions** in activation space: a concept (e.g., "truthfulness," "gender," a specific fact) can be isolated as a direction and manipulated by adding/subtracting it [EMERGING]. Evidence from mechanistic interpretability (Chapter 028) and representation engineering supports this for some concepts but not universally [EMERGING/CONTESTED].

### 4.3 Representation collapse and degeneration

Contrastive and self-supervised methods can suffer **collapse**: all inputs map to the same point, trivially satisfying the contrastive objective [ESTABLISHED]. Prevented by architectural asymmetries (BYOL, SimSiam), stop-gradient, or negative samples [ESTABLISHED]. **Dimensional collapse**: representations use only a subset of available dimensions; mitigated by variance regularization (VICReg) or whitening [EMERGING].

### 4.4 Emergent abilities and representation quality

Large language models exhibit **emergent abilities**—capabilities appearing suddenly at scale (few-shot reasoning, chain-of-thought) [EMERGING]. Whether these emerge from better representations, better optimization, or mere scale is debated [CONTESTED]. Representation quality (measured by linear probing, k-NN accuracy in embedding space) correlates with downstream performance [ESTABLISHED].

## 5. Applications of Representation Learning

- **Retrieval:** embed queries and documents into shared space; nearest-neighbor search (Chapter 016) [ESTABLISHED].
- **Recommendation:** user/item embeddings from interaction data [ESTABLISHED].
- **Clustering:** embeddings + k-means for semantic clustering [ESTABLISHED].
- **Anomaly detection:** distance from normal-data manifold [ESTABLISHED].
- **Transfer learning:** pretrained embeddings as features for downstream tasks [ESTABLISHED].
- **Generative modeling:** latent spaces of VAEs/diffusion models for generation and editing [ESTABLISHED].

## 6. Limitations and Open Problems

1. **Disentanglement:** separating independent factors of variation remains unsolved; most learned representations entangle factors [EMERGING/HYPOTHESIS].
2. **Interpretability:** what individual dimensions or directions encode is often opaque (Chapter 028) [ESTABLISHED].
3. **Bias amplification:** embeddings inherit and can amplify societal biases from training data (e.g., gender stereotypes in word embeddings) [ESTABLISHED].
4. **Domain specificity:** embeddings trained on one domain may not transfer; domain-adaptive embeddings needed [EMERGING].
5. **Theoretical understanding:** why certain objectives produce useful representations is poorly understood; representation learning is more art than science [EMERGING].

## 7. Worked Examples: Probing, Steering, and Measuring Representations

### 7.1 Linear probing as a diagnostic

A standard way to ask "what does a representation encode?" is **linear probing**: freeze the backbone, extract activations $h(x) \in \mathbb{R}^d$, and train a linear classifier (logistic regression or a linear SVM) on top for a target attribute $y$ [ESTABLISHED]. If a linear probe achieves high accuracy, the attribute is *linearly accessible* in the representation; if it fails, the information may still be present nonlinearly [ESTABLISHED]. Probing has caveats: probe capacity must be controlled (a powerful MLP probe can find information a linear probe misses), and high probe accuracy does not imply the model *uses* the attribute for its own decisions [ESTABLISHED/CONTESTED as an interpretability claim]. Control tasks—labels randomized so no real signal exists—estimate the probe's capacity ceiling and prevent over-reading results [ESTABLISHED].

Concretely, probing a BERT layer's [CLS] token representation on sentiment classification yields accuracy close to fine-tuned BERT, suggesting sentiment is linearly decodable early in the network [ESTABLISHED]. Probing studies of vision transformers show object-part information emerging in mid-to-late layers, with texture dominating early layers [ESTABLISHED].

### 7.2 Representation steering and activation addition

If a concept occupies a direction $v$ in activation space, we can manipulate it by **activation addition**: at inference, add $\alpha v$ to selected activations to amplify the concept, or subtract it to suppress it [EMERGING]. This technique—sometimes called representation engineering—has been used to steer sentiment, truthfulness, and refusal behavior in language models [EMERGING]. The procedure:

1. Collect contrastive prompt pairs (e.g., truthful vs. dishonest completions).
2. Run each through the model; record activations at a chosen layer.
3. Compute the mean difference $v = \bar{h}_{\text{pos}} - \bar{h}_{\text{neg}}$.
4. At inference, add $\alpha v$ to activations at that layer during generation.

Empirically, small $\alpha$ values shift behavior measurably while leaving fluency largely intact [EMERGING]. The effect is not perfectly surgical: directions for related concepts (truthfulness, honesty, confidence) are correlated, so steering one perturbs others [CONTESTED as precise claim; ESTABLISHED that entanglement occurs]. Failure modes include incoherent outputs at large $\alpha$, degradation on out-of-distribution prompts, and the direction encoding multiple confounded attributes (e.g., "formal register" rather than "truthfulness") [EMERGING].

### 7.3 Quantifying latent-space geometry

Several scalar measures characterize representation quality beyond probe accuracy [ESTABLISHED]:

- **k-NN accuracy:** fraction of points whose nearest neighbor in embedding space shares their label; measures local neighborhood purity without training a classifier.
- **Linear separability (margin):** train a linear SVM; margin width correlates with robustness and generalization.
- **Intrinsic dimension:** estimate the dimension of the manifold on which embeddings concentrate (e.g., via PCA participation ratio $d_{\text{eff}} = (\sum_i \lambda_i)^2 / \sum_i \lambda_i^2$ over eigenvalues $\lambda_i$ of the covariance matrix); modern LLM embeddings often have intrinsic dimension far below their nominal width [EMERGING].
- **Alignment metrics for multimodal embeddings:** retrieval recall@k on paired image–text data (CLIP's standard evaluation) directly measures cross-modal geometric compatibility [ESTABLISHED].

## 8. A Worked Case Study: Tracing "Bank" Through the Pipeline

Consider the word "bank" and how different representation schemes handle its polysemy. This case study makes concrete the differences between static and contextual embeddings [ESTABLISHED as illustration; numbers illustrative].

**Static embedding (word2vec/GloVe).** Training on a large corpus, "bank" receives a single vector $v_{\text{bank}} \in \mathbb{R}^{300}$. Because the training objective averages over all contexts, $v_{\text{bank}}$ is a compromise between its financial and riparian senses; cosine similarity to "river" and to "loan" are both moderate [ESTABLISHED]. Analogies like $v_{\text{bank}} - v_{\text{money}} + v_{\text{river}}$ produce unreliable results because the vector entangles senses [ESTABLISHED]. This is the polysemy problem that motivated contextual embeddings [ESTABLISHED].

**Contextual embedding (BERT).** For the sentence "I sat on the bank of the river," BERT's final-layer representation of "bank" aggregates attention-weighted information from "river," "sat," and other context tokens [ESTABLISHED]. The resulting vector is close to representations of "shore" and far from "lender" in cosine space; in "the bank approved my loan," the same token's vector shifts toward financial neighbors [ESTABLISHED]. This is verified empirically by clustering token representations by sense (Word Sense Disambiguation probes) [ESTABLISHED].

**Failure illustration.** Contextual embeddings are not perfect: representations of rare senses, long-range dependencies, and domain-specific jargon remain weak; attention sometimes fails to route the disambiguating context to the target token, so "bank" in "I deposited my check at the bank near the river" can still encode both senses simultaneously [EMERGING]. Layer-wise probing shows sense information is encoded progressively, with later layers sometimes *losing* fine-grained sense distinctions as representations become optimized for the pretraining objective rather than lexical semantics [EMERGING].

**Design lesson.** Representation quality is task-relative: the "bank" vector that best supports masked-token prediction need not be the one that best supports sentiment analysis or retrieval. This motivates multi-task pretraining, adapter modules, and probing-based diagnostics as standard practice when deploying embedding-based systems (Chapter 016; Division 16) [ESTABLISHED].

## 9. Representation Learning in Practice: Implementation Notes

### 9.1 Choosing an embedding model

Practical selection criteria [ESTABLISHED]:

- **Task match:** sentence-transformer models fine-tuned on semantic similarity (e.g., MPNet, E5, BGE families) outperform generic BERT [CLS] embeddings on retrieval; masked-LM models fine-tuned on classification excel at classification probes.
- **Dimensionality vs. fidelity:** embeddings of 384–1024 dimensions are typical; Matryoshka-style training produces nested embeddings where truncating dimensions degrades gracefully, enabling storage/speed tradeoffs [EMERGING].
- **Domain fit:** general-purpose embeddings underperform on specialized corpora (legal, biomedical, code); domain-adaptive pretraining or fine-tuning on in-domain pairs recovers much of the gap [ESTABLISHED].
- **License and provenance:** embedding models carry training-data licenses and potential memorization of training text; audit before deployment in regulated settings (Chapters 045, 048) [ESTABLISHED].

### 9.2 Common implementation pitfalls

1. **Comparing incompatible spaces:** embeddings from different models or versions cannot be compared by cosine similarity; spaces must be aligned first (e.g., via orthogonal Procrustes on paired data) [ESTABLISHED].
2. **Forgetting normalization:** cosine similarity assumes unit-normalized vectors; unnormalized dot products reward norm rather than direction [ESTABLISHED].
3. **k-NN at scale:** brute-force nearest-neighbor search is $O(n \cdot d)$ per query; production retrieval uses approximate indexes (HNSW, IVF-PQ) with recall typically >95% at orders-of-magnitude speedup [ESTABLISHED].
4. **Embedding drift:** retraining or updating the embedding model silently changes all stored vectors; version embeddings and plan re-indexing as a first-class operation [ESTABLISHED].
5. **Evaluation leakage:** building evaluation pairs from the same source as training pairs inflates retrieval metrics; hold out by document, not by pair [ESTABLISHED].

### 9.3 When representation learning fails

Embeddings encode what the training objective rewarded: contrastive models trained on image–caption pairs learn style-sensitive features that fail on stylized or adversarial images; language embeddings trained on web text encode demographic and cultural biases of their corpora [ESTABLISHED]. Adversarial examples in embedding space—inputs crafted to land near a target prototype—are well documented for face and fingerprint embeddings [ESTABLISHED]. These failures motivate the robustness and safety chapters in Divisions 21 and 26 [ESTABLISHED].

## 10. Advanced Representation Spaces: Beyond Flat Euclidean Embeddings

### 10.1 Hyperbolic embeddings

Hierarchies (taxonomies, ontologies, syntactic trees, organizational structures) embed poorly in Euclidean space: distances grow polynomially while tree distances grow logarithmically, forcing high-dimensional embeddings or distortion [ESTABLISHED]. **Hyperbolic embeddings** place points in the Poincaré ball or Lorentz model where volume grows exponentially with radius, matching tree-like data geometry [ESTABLISHED]. Learned via Riemannian optimization (projected gradients on the manifold), hyperbolic embeddings achieve lower distortion on WordNet noun hierarchies and improve link prediction on knowledge graphs [ESTABLISHED]. Limitation: optimization is trickier (need Riemannian SGD), and downstream tools expect Euclidean vectors [ESTABLISHED].

### 10.2 Product manifolds and multi-embedding

Real data often has multiple independent factors: a product description has category, price tier, and style axes that don't commute. **Product-manifold embeddings** represent each entity as a tuple of points on different manifolds (e.g., Euclidean × hyperbolic × spherical), combined by a learned scorer [EMERGING]. Alternatively, **multi-embedding** models give each entity several vectors capturing different aspects, matched via Chamfer-like similarity rather than single-vector cosine [EMERGING]. These address the "one vector can't capture everything" limitation of standard embeddings [EMERGING].

### 10.3 Sparse and quantized embeddings

Production systems need compact embeddings: **quantization** to INT8 or binary codes enables billion-scale nearest-neighbor search at ~30× compression with small recall loss [ESTABLISHED]. **Sparse embeddings** (e.g., SPLADE for text) keep only top-$k$ dimensions active, improving interpretability (each dimension corresponds to a token) and enabling inverted-index retrieval without vector databases [EMERGING]. **Binary embeddings** (SimHash-style) allow Hamming-distance search in microseconds but cap expressiveness [ESTABLISHED]. The choice—dense FP32 for accuracy, quantized for scale, sparse for interpretability—is a deployment tradeoff, not a quality ranking [ESTABLISHED].

### 10.4 Temporal and dynamic embeddings

Static embeddings assume a fixed world; **temporal embeddings** add a time dimension so representations evolve (Diachronic word embeddings track semantic drift like "gay" changing meaning over decades) [ESTABLISHED]. **Dynamic knowledge-graph embeddings** update entity representations as facts change—essential for systems that must reflect current reality rather than training-time snapshots [EMERGING]. These connect to continual learning (Chapter 020) and drift monitoring (Chapter 022) [ESTABLISHED].

## 11. Conclusion / Synthesis

Representation learning is the engine of modern AI: neural networks transform raw data into structured latent spaces where downstream tasks become tractable. Word embeddings demonstrated that distributional statistics suffice for semantic structure; contrastive and self-supervised objectives scale this to images, audio, and beyond; contextual embeddings capture meaning in context. The latent spaces are high-dimensional, partially interpretable, and increasingly well-understood through mechanistic analysis—but fundamental questions about disentanglement, causal structure, and the geometry of intelligence remain open.

## Cross-References

- Chapter 016 (Foundations of ML and SLT; AIIS-04-016) — generalization and capacity theory.
- Chapter 018 (Unsupervised/Self-Supervised; AIIS-04-018) — self-supervised objectives that produce representations.
- Chapter 023 (NN Foundations; AIIS-05-023) — the networks that learn representations.
- Chapter 024 (NN Architectures; AIIS-05-024) — CNNs, transformers, VAEs as representation learners.
- Chapter 025 (Training Neural Networks; AIIS-05-025) — objectives and optimization that shape representations.
- Chapter 028 (Interpretability; AIIS-05-028) — probing and analyzing what representations encode.
- Division 07 (NLP/Speech; AIIS-07-*) — embeddings for language.
- Division 08 (Computer Vision; AIIS-08-*) — visual representations.
- Division 16 (Information Retrieval; AIIS-16-*) — embedding-based retrieval.

## References / Further Reading

- Bengio, Y., Courville, A., & Vincent, P. (2013). "Representation learning: A review and new perspectives." *IEEE Transactions on Pattern Analysis and Machine Intelligence* 35(8): 1798–1828.
- Mikolov, T., Chen, K., Corrado, G., & Dean, J. (2013). "Efficient estimation of word representations in vector space." *ICLR*.
- Mikolov, T., Sutskever, I., Chen, K., Corrado, G. S., & Dean, J. (2013). "Distributed representations of words and phrases and their compositionality." *NeurIPS*.
- Pennington, J., Socher, R., & Manning, C. D. (2014). "GloVe: Global vectors for word representation." *EMNLP*.
- Devlin, J., Chang, M.-W., Lee, K., & Toutanova, K. (2019). "BERT: Pre-training of deep bidirectional transformers for language understanding." *NAACL*.
- Radford, A., Kim, J. W., Hallacy, C., et al. (2021). "Learning transferable visual models from natural language supervision." *ICML*. (CLIP)
- LeCun, Y., Bengio, Y., & Hinton, G. (2015). "Deep learning." *Nature* 521: 436–444.
- Hinton, G. E., & Salakhutdinov, R. R. (2006). "Reducing the dimensionality of data with neural networks." *Science* 313(5786): 504–507.
- Roweis, S. T., & Saul, L. K. (2000). "Nonlinear dimensionality reduction by locally linear embedding." *Science* 290(5500): 2323–2326.
- van der Maaten, L., & Hinton, G. (2008). "Visualizing data using t-SNE." *JMLR* 9: 2579–2605.
- McInnes, L., Healy, J., & Melville, J. (2018). "UMAP: Uniform manifold approximation and projection for dimension reduction." *arXiv:1802.03426*.
- Chen, T., Kornblith, S., Norouzi, M., & Hinton, G. (2020). "A simple framework for contrastive learning of visual representations." *ICML*. (SimCLR)
- He, K., Fan, H., Wu, Y., Xie, S., & Girshick, R. (2020). "Momentum contrast for unsupervised visual representation learning." *CVPR*. (MoCo)
- Grill, J.-B., et al. (2020). "Bootstrap your own latent: A new approach to self-supervised learning." *NeurIPS*. (BYOL)
- Bardes, A., Ponce, J., & LeCun, Y. (2022). "VICReg: Variance-invariance-covariance regularization for self-supervised learning." *ICLR*.
- BENGIO, Y. (2012). "Deep learning of representations for unsupervised and transfer learning." *ICML workshop*.
- Lake, B. M., Salakhutdinov, R., & Tenenbaum, J. B. (2015). "Human-level concept learning through probabilistic program induction." *Science* 350(6266): 1332–1338.

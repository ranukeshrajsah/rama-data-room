---
id: embeddings
title: "Embeddings: Dense Vector Representations for Words, Images, and Beyond"
domain: generative_ai
subdomain: representations
abstract: "A comprehensive treatise on embeddings: word embeddings (Word2Vec, GloVe), contextual embeddings (ELMo, BERT), sentence embeddings, image embeddings (CLIP), and their applications."
keywords: ["embeddings", "word2vec", "GloVe", "ELMo", "BERT embeddings", "sentence embeddings", "vector representations", "semantic similarity"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Mikolov, T. et al. (2013). Distributed representations of words and phrases and their compositionality. NeurIPS 2013."
  - "Pennington, J., Socher, R., & Manning, C. D. (2014). GloVe: Global vectors for word representation. EMNLP 2014."
  - "Devlin, J. et al. (2019). BERT: Pre-training of deep bidirectional transformers. NAACL 2019."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/28_GENERATIVE_AI/04_embeddings.md
document_type: document
last_reviewed: 2026-11-25
---

# Embeddings

## What are embeddings?

**Embeddings** are dense vector representations of discrete objects (words, images, users, items) in continuous space. Similar objects have similar embeddings — enables mathematical operations on semantic concepts.

```
word → embedding vector (e.g., 300-dimensional)
"king" - "man" + "woman" ≈ "queen"
```

## Word embeddings

### Word2Vec (Mikolov et al., 2013)

Predict context words from target word (or vice versa):

- **CBOW**: predict target word from context.
- **Skip-gram**: predict context words from target word.

Trained on large text corpus, learns word vectors capturing semantic relationships.

**Key property**: vector arithmetic captures semantic relationships — `king - man + woman ≈ queen`.

### GloVe (Pennington et al., 2014)

Global Vectors: combine global matrix factorization with local context window methods.

**Advantage**: leverages global co-occurrence statistics, efficient training.

### fastText (Bojanowski et al., 2017)

Extends Word2Vec to subword units — handles rare words, morphology, OOV.

## Contextual embeddings

Static embeddings (Word2Vec, GloVe) give same vector for word regardless of context. **Contextual embeddings** vary by context.

### ELMo (Peters et al., 2018)

Deep contextualized word representations:
- Bidirectional LSTM trained on language modeling.
- Produces different embeddings for same word in different contexts.
- "bank" in "river bank" vs. "bank account" → different vectors.

### BERT embeddings

Devlin et al. (2019): transformer-based contextual embeddings.
- Bidirectional attention — sees full context.
- Masked language modeling pretraining.
- Produces context-dependent embeddings for each token.

**Usage**: extract embeddings from hidden layers, use for downstream tasks.

## Sentence embeddings

Aggregate word embeddings into sentence representation:

### Simple averaging

Average word embeddings — baseline, loses word order.

### InferSent (Conneau et al., 2017)

Supervised sentence embeddings trained on natural language inference.

### Universal Sentence Encoder (Google)

Two variants: transformer-based and deep averaging network.

### Sentence-BERT (Reimers & Gurevych, 2019)

Siamese BERT network trained for semantic similarity — efficient sentence embeddings.

### Modern approaches

- **E5** (Wang et al., 2022): text embeddings via contrastive pretraining.
- **GTE** (Alibaba): general text embeddings.
- **OpenAI embeddings**: API for text embeddings.

## Image embeddings

### CNN features

Use pretrained CNN (ResNet, EfficientNet) penultimate layer as image embedding.

### Vision transformers

ViT embeddings — patch tokens aggregated into image representation.

### CLIP embeddings

Radford et al. (2021): joint image-text embedding space:
- Image encoder → image embedding.
- Text encoder → text embedding.
- Matching image-text pairs have similar embeddings.

**Applications**: zero-shot classification, cross-modal retrieval.

## Multimodal embeddings

Joint embeddings across modalities:

- **CLIP**: image + text.
- **ImageBind** (Meta, 2023): image, text, audio, depth, thermal, IMU.
- **AudioCLIP**: audio + image + text.

Enable cross-modal retrieval and understanding.

## Applications

### Semantic search

Find documents similar to query via embedding similarity:

```
query → embedding → nearest neighbors in document embedding space
```

### Recommendation systems

Embed users and items, recommend based on similarity.

### Clustering

Group similar items via embedding clustering.

### Classification

Use embeddings as features for downstream classifiers.

### Anomaly detection

Points far from cluster center = anomalies.

## Embedding properties

### Dimensionality

Typical: 100-1024 dimensions. Tradeoff: higher = more expressive but more compute.

### Normalization

Embeddings often L2-normalized for cosine similarity:

```
sim(a,b) = a·b / (||a||·||b||)
```

### Geometry

Embeddings live in vector space with meaningful geometry:
- Distance = dissimilarity.
- Direction = semantic relationship.
- Linear structure = compositional semantics.

## Training considerations

### Data quality

Embeddings reflect training data — biases, gaps, errors propagate.

### Domain specificity

General embeddings may not work well for specialized domains (medical, legal). Domain-specific embeddings often better.

### Temporal dynamics

Embeddings don't update with new information — "COVID-19" embedding from 2019 won't capture pandemic meaning.

## Modern developments

### Multimodal embeddings

Joint embeddings across text, image, audio — enable cross-modal tasks.

### Graph embeddings

Embed nodes in knowledge graphs, social networks.

### Hyperbolic embeddings

Embed hierarchical data in hyperbolic space — better for tree-like structures.

### Sparse embeddings

Most dimensions zero — efficient for large vocabularies.

## Evaluation

### Intrinsic evaluation

- **Word similarity**: cosine similarity vs. human judgments (WordSim-353, SimLex-999).
- **Analogy tasks**: vector arithmetic (king - man + woman ≈ queen).

### Extrinsic evaluation

- **Downstream tasks**: classification, NER, sentiment analysis.
- **Retrieval**: precision@k, recall@k.

## Historical context

- **2013**: Word2Vec — distributed word representations.
- **2014**: GloVe — global vector methods.
- **2017**: fastText — subword information.
- **2018**: ELMo — contextual embeddings.
- **2019**: BERT — transformer embeddings.
- **2021+**: CLIP, sentence transformers — multimodal, sentence-level.

## References within the treatise

Mikolov et al. (2013); Pennington et al. (2014); Peters et al. (2018) ELMo; Devlin et al. (2019) BERT; Reimers & Gurevych (2019) Sentence-BERT; Radford et al. (2021) CLIP; Gurevych et al. (2024) sentence transformers survey.

---

## Formal framework

An **embedding** is a learned map `f: X → R^d` from a discrete or structured input space `X` (words, sentences, images, nodes) into a dense vector space where geometric proximity approximates semantic similarity. The quality of `f` is judged by how well downstream tasks — classification, retrieval, clustering — can be solved with simple operations (linear probe, nearest neighbor, cosine similarity) on the vectors.

Two properties matter most:

- **Similarity preservation**: related inputs should have high cosine similarity `cos(u,v) = u·v / (‖u‖‖v‖)`.
- **Task utility**: embeddings should be linearly separable for target labels — i.e., a linear classifier on frozen embeddings should approach the performance of end-to-end fine-tuning.

## Word2Vec in depth

### Skip-gram with negative sampling (SGNS)

The skip-gram model predicts context words `c` from a center word `w`. The full softmax over vocabulary `V` is expensive, so negative sampling approximates it. The objective for a (center, context) pair is:

```
L = log σ(v_c · v_w) + Σ_{i=1}^{k} E_{c_i ~ P_n} [log σ(-v_{c_i} · v_w)]
```

where `σ` is the sigmoid, `v_w` is the input (center) embedding, `v_c` the output (context) embedding, and `P_n(c) ∝ freq(c)^{3/4}` is the noise distribution. Intuitively: pull observed context words toward the center; push `k` random "negative" words away.

The `3/4` exponent is a crucial detail — it downweights ultra-frequent words ("the", "of") that would otherwise dominate negatives. Typical `k = 5–20`.

### CBOW

Continuous Bag-of-Words predicts the center word from averaged context embeddings:

```
v_center = softmax(W_out · mean(v_contexts))
```

CBOW is faster to train and works better for frequent words; skip-gram better for rare words and captures finer semantic structure.

### What Word2Vec learns

The famous `king - man + woman ≈ queen` result emerges because the vector differences encode gender as a consistent direction in embedding space. More generally, embeddings learn **distributional semantics**: words appearing in similar contexts get similar vectors. This is the distributional hypothesis (Harris, 1954) made operational.

## GloVe derivation

GloVe (Global Vectors) factorizes a word-word co-occurrence matrix. Let `X_ij` = count of word `j` appearing in context of word `i`, and `X_i = Σ_j X_ij`. The model learns vectors `w_i`, `w̃_j` and biases `b_i`, `b̃_j` such that:

```
w_i · w̃_j + b_i + b̃_j ≈ log(X_ij)
```

weighted by `f(X_ij) = min((X_ij/x_max)^α, 1)` to dampen the dynamic range of counts. The log transform is key: it makes the model learn ratios — "man is to king as woman is to queen" corresponds to vector differences, not raw counts.

## Contextual embeddings: ELMo and BERT

Static embeddings give every occurrence of "bank" the same vector — unable to distinguish riverbank from financial institution. Contextual embeddings solve this:

- **ELMo**: bidirectional LSTM over characters produces context-dependent word representations; a weighted sum of layer outputs gives the final embedding.
- **BERT**: masked-LM pretraining produces contextual embeddings where each token's representation attends to the full sentence. `[CLS]` pooling or mean pooling gives sentence embeddings.

The shift from static to contextual embeddings was the single biggest quality jump in NLP representation learning.

## Sentence embeddings

Sentence-level embeddings must compress variable-length sequences into fixed vectors while preserving meaning. Approaches:

- **Mean pooling**: average token embeddings — simple baseline, surprisingly strong with good token embeddings.
- **InferSent**: supervised training on NLI data with BiLSTM + max pooling.
- **Universal Sentence Encoder**: transformer or DAN encoder trained on diverse tasks.
- **Sentence-BERT**: fine-tune BERT with siamese/triplet networks on NLI + STS data so that cosine similarity of embeddings matches semantic similarity — enables fast semantic search.
- **Modern**: instruction-tuned embedding models (E5, BGE, NV-Embed) trained with contrastive objectives on large query-passage pairs.

## CLIP and multimodal embeddings

CLIP (Radford et al., 2021) trains an image encoder and text encoder jointly with a contrastive objective: within a batch of `N` image-caption pairs, maximize the similarity of matched pairs and minimize mismatched ones:

```
L = -1/(2N) Σ_i [ log exp(s_i·t_i/τ) / Σ_j exp(s_i·t_j/τ) + log exp(s_i·t_i/τ) / Σ_j exp(s_j·t_i/τ) ]
```

where `s_i`, `t_i` are normalized image/text embeddings and `τ` is a learnable temperature. The result is a shared embedding space where `cos(image, text)` measures visual-semantic alignment — enabling zero-shot classification by comparing an image to text prompts like "a photo of a {class}".

## Embedding geometry and evaluation

Embeddings live on a hypersphere after L2 normalization. Key geometric phenomena:

- **Anisotropy**: embeddings cluster in a narrow cone; cosine similarities are all high — a known issue with word2vec/BERT embeddings mitigated by whitening or all-but-the-top removal.
- **Hubness**: some vectors become "hubs" that are nearest neighbors to many points — problematic for k-NN retrieval.
- **Evaluation**: intrinsic (word similarity benchmarks like WordSim-353, analogy tasks) vs. extrinsic (downstream task performance). Modern practice favors extrinsic evaluation.

## Applications in depth

- **Semantic search**: embed queries and documents, retrieve by nearest neighbor — the backbone of RAG systems.
- **Recommendation**: user-item interaction embeddings factorized via matrix factorization or learned jointly.
- **Clustering**: k-means or hierarchical clustering on embeddings for topic discovery.
- **Classification**: linear probe on frozen embeddings — cheap domain adaptation.
- **Anomaly detection**: distance from cluster centroids flags outliers.
- **Deduplication**: MinHash/LSH or embedding similarity to find near-duplicate documents in training corpora.

## Exercises

1. Derive the SGNS gradient with respect to `v_w` and explain why negative sampling approximates the softmax.
2. Compute cosine similarity for two toy embeddings and show how L2 normalization affects the result.
3. Explain why mean pooling of BERT embeddings underperforms Sentence-BERT on STS tasks, and what fine-tuning changes.
4. Design a contrastive learning setup for a custom domain (e.g., legal documents) — what pairs, what loss, what batch size?

## Further reading

Mikolov et al. (2013); Pennington et al. (2014); Reimers & Gurevych (2019); Radford et al. (2021) CLIP; Gao et al. (2021) SimCSE; Reimers & Gurevych (2021) sentence-transformers library; Ethayarajh (2019) on anisotropy.

## Modern embedding models and training recipes

The 2020s shifted embedding training from task-specific fine-tuning to **contrastive pretraining at scale**:

- **E5 / BGE / NV-Embed / GTE**: encoder models trained with InfoNCE-style losses on billions of (query, positive passage, negatives) triples mined from web data, instruction-tuned for retrieval asymmetry (queries vs. passages embedded differently).
- **Jina embeddings**: task-specific LoRA adapters on a shared backbone for classification, clustering, and retrieval.
- **Multimodal embedders** (e.g., CLIP successors, SigLIP, Jina CLIP): extend contrastive training to image-text and video-text.

The dominant recipe: start from a pretrained encoder (BERT/E5 backbone), train with in-batch negatives plus hard negatives mined by an initial retriever, use temperature scaling, and instruction-prefix queries ("Represent this sentence for searching relevant passages: ...") to specialize the embedding space.

### InfoNCE loss (the workhorse)

```
L = -log [ exp(s(q, p+) / τ) / Σ_{j∈batch} exp(s(q, p_j) / τ) ]
```

where `p+` is the positive passage, `p_j` includes in-batch negatives and mined hard negatives, and `τ` is temperature. Larger batches → more negatives → better embeddings, which is why embedding training is batch-size-hungry.

## Embedding dimensions and efficiency

- **Dimensionality**: 384–1024 typical; larger `d` improves quality but increases storage and search cost. Matryoshka embeddings (e.g., OpenAI text-embedding-3) allow truncating dimensions post-training with graceful degradation.
- **Quantization**: embeddings stored as int8 or binary vectors for billion-scale retrieval; product quantization compresses further.
- **ANN indexes**: FAISS, HNSW, ScaNN enable sub-linear nearest-neighbor search over billions of vectors — the systems layer that makes embedding search practical.

## Worked example: semantic search pipeline

1. **Index**: embed 1M documents → vectors `v_i ∈ R^768`; build HNSW index.
2. **Query**: embed user query `q` with instruction prefix.
3. **Retrieve**: find top-10 nearest neighbors by cosine similarity (~ms latency).
4. **Rerank** (optional): cross-encoder scores query-passage pairs for higher precision at higher cost.
5. **Generate**: feed top passages to LLM for grounded answer (RAG).

Failure modes: embedding misses semantically relevant but lexically distant docs; domain mismatch (medical corpus embedded with general model); stale index after corpus updates.

## Exercises (continued)

5. Implement InfoNCE with in-batch negatives for a toy dataset and observe how batch size affects gradient quality.
6. Explain why instruction-tuned asymmetric embeddings (different prefixes for query vs. passage) outperform symmetric encoding for retrieval.
7. Design an experiment comparing mean pooling vs. CLS pooling vs. last-token pooling for sentence embeddings on STS-B.

## Closing synthesis

Embeddings are the connective tissue of modern AI: they turn discrete symbols into geometry, enabling search, clustering, recommendation, and retrieval-augmented generation. The progression from static word vectors to contextual encoders to contrastively-trained multimodal embedders mirrors the broader shift in the field — from task-specific models to general-purpose representations that transfer across applications.

## Practical guidance

For production systems: (1) choose embedding models trained on your domain or fine-tune with contrastive pairs; (2) normalize embeddings and use cosine similarity consistently; (3) benchmark on your own retrieval set — public MTEB scores don't guarantee domain fit; (4) monitor for embedding drift when the underlying model or tokenizer changes; (5) keep the embedding dimension and index in sync with your latency/memory budget. A well-chosen embedding model is often the highest-leverage component in a RAG or search system — more impactful than prompt engineering or generation tweaks.

## Embeddings across modalities and graph structure

Beyond text and images, embeddings now cover: **audio** (speaker verification, speech retrieval), **video** (CLIP-style frame-text alignment), **graphs** (node2vec, GraphSAGE, knowledge-graph embeddings like TransE/RotatE for link prediction), and **code** (CodeBERT, CodeT5 embeddings for clone detection and retrieval). Each modality adapts the same principle — learn a geometry where proximity means relatedness — with modality-specific encoders and contrastive objectives. Knowledge-graph embeddings are notable for imposing algebraic structure: TransE models relations as translations `h + r ≈ t`, RotatE as rotations in complex space, enabling compositional reasoning over entities and relations.

## Worked example: cosine similarity and nearest neighbors

Given normalized embeddings `a = [0.6, 0.8]` and `b = [0.8, 0.6]` (already unit norm), `cos(a,b) = 0.6·0.8 + 0.8·0.6 = 0.96`. For unnormalized `c = [3, 4]` (norm 5) vs `d = [4, 3]` (norm 5): `c·d = 24`, `cos = 24/25 = 0.96` — same angle, different magnitude. This illustrates why normalization matters: embeddings differing only in magnitude should rank identically in retrieval. In practice, all production embedding models output L2-normalized vectors so dot product equals cosine similarity, saving a division per comparison at billion-vector scale.

## Exercises (final set)

8. Show that L2-normalizing both vectors makes dot product equal cosine similarity, and explain why this enables faster ANN search.
9. Compare TransE and RotatE on a toy knowledge graph with a symmetric relation (e.g., "married_to") — which handles symmetry better and why?
10. Given a corpus of 10M documents, estimate storage for 768-dim fp32 vs. int8 quantized embeddings and the recall tradeoff.

## Failure modes worth memorizing

- **Popularity bias**: frequent entities dominate nearest-neighbor results; IDF weighting or hard-negative mining mitigates.
- **Temporal staleness**: embeddings trained on 2023 data don't know 2025 entities; retraining or retrieval augmentation needed.
- **Domain mismatch**: a model trained on web text embeds medical/legal text poorly; domain-adaptive pretraining or contrastive fine-tuning required.
- **Adversarial inputs**: small perturbations (typos, homoglyphs) can shift embeddings significantly — relevant for spam and abuse detection.
- **Multilingual asymmetry**: cross-lingual embeddings align languages imperfectly; low-resource languages cluster separately.

## Summary table: embedding model landscape

| Model | Type | Training | Best for |
|---|---|---|---|
| word2vec/GloVe | Static word | Shallow co-occurrence | Baseline, interpretability |
| BERT/[CLS] | Contextual token | Masked LM | Feature extraction |
| Sentence-BERT | Sentence | Siamese NLI/STS | Semantic similarity |
| E5/BGE/NV-Embed | Sentence | Contrastive retrieval | Search/RAG |
| CLIP/SigLIP | Multimodal | Image-text contrastive | Zero-shot vision |
| TransE/RotatE | Graph | KG link prediction | Knowledge graphs |

## Appendix A: Derivations of the Core Embedding Objectives

### A.1 Skip-gram and negative sampling

Word2Vec's skip-gram objective maximizes the probability of context words given a center word:

P(w_context | w_center) = exp(v'_context · v_center) / Σ_{w ∈ V} exp(v'_w · v_center)

The softmax denominator sums over the entire vocabulary V (millions of terms), which makes every update expensive. Negative sampling (Mikolov et al., 2013) replaces the full softmax with a binary logistic loss over one positive context word and k negative words drawn from a unigram distribution P_n(w) ∝ f(w)^{3/4}:

L = -log σ(v'_pos · v_center) - Σ_{i=1..k} E_{w_i ~ P_n} [ log σ(-v'_i · v_center) ]

where σ is the sigmoid. The negative-sampling distribution is deliberately smoothed (the 3/4 power) so that rare words are sampled more often than their raw frequency would allow; this counteracts the fact that frequent words like "the" appear in almost every context and would otherwise contribute uninformative gradients.

A useful worked example: with embedding dimension d = 100, a vocabulary of 1M words, and k = 5 negatives, each training step requires roughly (k+1) × d = 600 multiply-adds for the dot products versus the ~1M × d = 100M operations of full softmax — a speedup of about five orders of magnitude, which is why Word2Vec trains on billions of tokens on a single machine in hours.

### A.2 GloVe's weighted least-squares objective

GloVe (Pennington et al., 2014) factorizes a log co-occurrence matrix. For word pair (i, j) with co-occurrence count X_ij:

L = Σ_{i,j} f(X_ij) (w_i · w̃_j + b_i + b̃_j − log X_ij)²

with weighting function f(x) = (x/x_max)^α for x < x_max and f(x) = 1 otherwise (typical α = 0.75, x_max = 100). The weighting caps the influence of very frequent pairs — without it, "the dog" would dominate the loss and drown out rare but informative pairs like "otter" and "river". Note that GloVe predicts log-counts rather than probabilities, so its vectors are not normalized; practitioners typically L2-normalize before cosine similarity.

### A.3 InfoNCE and contrastive sentence embeddings

Modern sentence embedders (SimCSE, E5, BGE) use the InfoNCE contrastive loss, also written as the noise-contrastive estimation objective:

L_InfoNCE = -E [ log ( exp(sim(z_i, z_i^+) / τ) / Σ_{j=1..N} exp(sim(z_i, z_j) / τ) ) ]

Here z_i is an anchor embedding, z_i^+ a positive (e.g., a paraphrase or the same sentence under dropout), the z_j are in-batch negatives, and τ is a temperature hyperparameter (often ~0.05–0.1 for normalized embeddings). The temperature controls hardness: small τ sharpens the softmax so the model must separate near-duplicates, large τ flattens it and makes training easier but less discriminative. A worked numeric example: with normalized embeddings and τ = 0.1, a cosine similarity of 0.9 contributes exp(9) ≈ 8103 to the numerator, while a negative at 0.5 contributes exp(5) ≈ 148 — so the model is pushed to make positives nearly collinear.

## Appendix B: Geometry, Norms, and Failure Modes

- **Anisotropy.** Raw word-embedding spaces are not isotropic: embeddings occupy a narrow cone, so cosine similarities between random word pairs are high (often >0.5). Post-processing fixes like all-but-the-top (Mu and Viswanath, 2018) remove the top principal components before evaluation.
- **Frequency artifacts.** Vector norms correlate with word frequency; centering and normalization mitigate but do not eliminate this.
- **Polysemy.** Static embeddings assign one vector per type, so "bank" (river vs. finance) collapses; contextual models fix this at the cost of needing a full forward pass per sentence.
- **Out-of-vocabulary.** Subword tokenization and character-level models handle OOV; hash-based or random vectors are weak baselines.
- **Contrastive collapse.** Without negatives or a stop-gradient (as in BYOL-style image embedders), encoders can map everything to a constant vector and still satisfy weak objectives.

## Appendix C: Further Exercises

11. Derive the gradient of the skip-gram negative-sampling loss with respect to the center vector v_c and show it has the form (σ(v'_pos·v_c) - 1) v'_pos + Σ σ(v'_neg·v_c) v'_neg.
12. Given two normalized 3-D embeddings a = (1,0,0)/1 and b = (0.6, 0.8, 0), compute their cosine similarity; then explain why an InfoNCE temperature of 0.05 makes this pair dominate the denominator over a negative at similarity 0.1.
13. Implement mean-pooled BERT embeddings vs. [CLS] embeddings on a small STS benchmark and report Spearman correlation; which is better and why?

## Further Reading

- Mikolov, T., Sutskever, I., Chen, K., Corrado, G., & Dean, J. (2013). Distributed representations of words and phrases and their compositionality. *NeurIPS*.
- Pennington, J., Socher, R., & Manning, C. D. (2014). GloVe: Global vectors for word representation. *EMNLP*.
- Reimers, N., & Gurevych, I. (2019). Sentence-BERT: Sentence embeddings using Siamese BERT-networks. *EMNLP*.
- Gao, T., Yao, X., & Chen, D. (2021). SimCSE: Simple contrastive learning of sentence embeddings. *EMNLP*.
- Johnson, J., Douze, M., & Jégou, H. (2021). Billion-scale similarity search with GPUs: BERT and the trellis distance. *IEEE TPAMI* (FAISS).
- Mu, J., & Viswanath, P. (2018). All-but-the-top: Simple and effective postprocessing for word representations. *ICLR*.
- Oord, A. van den, Li, Y., & Vinyals, O. (2018). Representation learning with contrastive predictive coding. *arXiv:1807.03748*.

## Further reading additions

Mikolov et al. (2013) word2vec; Pennington et al. (2014) GloVe; Peters et al. (2018) ELMo; Devlin et al. (2019) BERT; Reimers & Gurevych (2019) Sentence-BERT; Gao et al. (2021) SimCSE; Radford et al. (2021) CLIP; Jina AI embedding models; MTEB benchmark (Muennighoff et al., 2023); Wang et al. (2022) Text Embeddings by Weakly-Supervised Contrastive Pre-training; Reimers & Gurevych (2021) sentence-transformers documentation.

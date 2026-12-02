---
domain_id: AIIS-07-037
title: Language Representations — Word, Subword, Contextual, and Document Embeddings
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div06-08
keywords: [word embeddings, subword embeddings, contextual embeddings, sentence embeddings, document embeddings, cross-lingual representations, distributional semantics, representation geometry]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/07_NATURAL_LANGUAGE_SPEECH_INTELLIGENCE/CH037_LANGUAGE_REPRESENTATIONS_AND_EMBEDDINGS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Language Representations — Word, Subword, Contextual, and Document Embeddings

## Abstract

Language representations are the foundation of modern NLP. This chapter surveys the evolution from static word embeddings (Word2Vec, GloVe, fastText) to contextual representations (ELMo, BERT, GPT) to sentence and document embeddings (SBERT, SimCSE, OpenAI embeddings). We examine the theoretical basis—distributional semantics, the distributional hypothesis—and practical applications including semantic similarity, information retrieval, clustering, and downstream task performance. The chapter covers cross-lingual representations, multilingual embeddings, and the geometric properties of embedding spaces (isotropy, anisotropy, hubness). We discuss evaluation methods, limitations (polysemy, bias, domain specificity), and emerging approaches including multimodal embeddings and retrieval-optimized representations. Evidence labels distinguish established findings from emerging research and contested theoretical claims.

## Keywords
word embeddings, subword embeddings, contextual embeddings, sentence embeddings, document embeddings, cross-lingual representations, distributional semantics

## 1. Theoretical Foundations

### 1.1 Distributional Semantics

The distributional hypothesis: "You shall know a word by the company it keeps" (Firth, 1957). Words that appear in similar contexts have similar meanings [ESTABLISHED]. This principle underlies all modern embeddings.

### 1.2 Distributional vs. Symbolic Semantics

- **Distributional**: meaning from usage patterns (statistical).
- **Symbolic**: meaning from logical/formal definitions.
- Modern NLP predominantly uses distributional, but hybrid approaches exist [CONTESTED].

### 1.3 Embedding Spaces

Embeddings map discrete symbols to continuous vectors in ℝ^d such that geometric relationships encode semantic relationships [ESTABLISHED].

## 2. Static Word Embeddings

### 2.1 Word2Vec (2013)

Two architectures [ESTABLISHED]:

- **CBOW**: predict target word from context words.
- **Skip-gram**: predict context words from target word.

Trained on large corpora; captures syntactic and semantic regularities (king - man + woman ≈ queen) [ESTABLISHED].

### 2.2 GloVe (2014)

Global vectors for word representation; factorizes word-word co-occurrence matrix [ESTABLISHED].

### 2.3 fastText (2016)

Extends Word2Vec to subword units (character n-grams); handles out-of-vocabulary words and morphology [ESTABLISHED].

### 2.4 Limitations of Static Embeddings

- **Polysemy**: single vector per word cannot capture multiple meanings ("bank" river vs. financial).
- **Context insensitivity**: same embedding regardless of context.
- **Bias**: embeddings reflect societal biases in training data [ESTABLISHED].
- **Anisotropy**: embeddings occupy narrow cone in vector space, limiting discriminative power [ESTABLISHED].

## 3. Contextual Embeddings

### 3.1 ELMo (2018)

Embeddings from Language Models; deep bidirectional LSTM produces context-dependent representations [ESTABLISHED]. First to show context matters ("bank" differs by context).

### 3.2 BERT (2018)

Bidirectional Encoder Representations from Transformers; masked language modeling produces contextual embeddings for each token [ESTABLISHED]. State-of-the-art on many NLP tasks at release.

### 3.3 GPT and Decoder-Only Models

Autoregressive models produce left-to-right contextual embeddings; GPT-2/3/4 embeddings used for downstream tasks [ESTABLISHED].

### 3.4 Transformer-Based Encoders

- **RoBERTa**: optimized BERT training.
- **ALBERT**: parameter-efficient BERT.
- **DeBERTa**: disentangled attention.
- **Modern encoders**: ModernBERT, Nomic Embed, etc. [EMERGING].

### 3.5 Properties of Contextual Embeddings

- **Context sensitivity**: same word gets different embeddings in different contexts.
- **Polysemy resolution**: implicit disambiguation through context.
- **Task-specific fine-tuning**: embeddings adapted to downstream tasks.
- **Layer-wise information**: lower layers capture syntax, upper layers semantics (general pattern) [ESTABLISHED].

## 4. Sentence and Document Embeddings

### 4.1 Sentence-BERT (SBERT, 2019)

Siamese/triplet network fine-tunes BERT for sentence similarity; enables efficient semantic search [ESTABLISHED].

### 4.2 Contrastive Learning Approaches

- **SimCSE**: contrastive learning with dropout as augmentation.
- **ConSERT**: consistency regularization.
- **PromCSE**: prompt-based contrastive learning.
- **GTR, E5, BGE**: various sentence embedding models [ESTABLISHED].

### 4.3 Document Embeddings

- **Long document models**: Longformer, BigBird for extended context.
- **Hierarchical approaches**: combine sentence embeddings.
- **Late interaction**: ColBERT, SPLADE for retrieval-optimized representations [ESTABLISHED].

### 4.4 Modern Embedding Models

As of late 2026, leading models include (dated snapshot):

- **OpenAI text-embedding-3**: API-based, high-dimensional.
- **Cohere embed**: multilingual, instruction-tuned.
- **Sentence Transformers**: open-source ecosystem.
- **Nomic Embed, Gecko, Arctic Embed**: efficient open models [ESTABLISHED].

## 5. Cross-Lingual and Multilingual Representations

### 5.1 Multilingual Embeddings

- **Multilingual Word2Vec**: aligned across languages.
- **mBERT, XLM-R**: multilingual transformers.
- **LaBSE**: language-agnostic sentence embeddings.
- **SONAR**: fixed-size sentence embeddings for 200 languages [EMERGING].

### 5.2 Cross-Lingual Transfer

- **Zero-shot**: apply model trained on one language to another.
- **Pivot-based**: use English as intermediary.
- **Shared subword vocabulary**: multilingual tokenizers enable transfer [ESTABLISHED].

### 5.3 Challenges

- **Language imbalance**: high-resource languages dominate training.
- **Script differences**: different writing systems hinder alignment.
- **Cultural differences**: concepts may not translate directly.

## 6. Embedding Space Geometry

### 6.1 Isotropy vs. Anisotropy

- **Isotropic**: embeddings uniformly distributed in all directions; ideal for discrimination.
- **Anisotropic**: embeddings concentrated in narrow cone; common in practice [ESTABLISHED].
- **Whitening**: post-processing to improve isotropy.

### 6.2 Hubness

Some vectors become "hubs" that are nearest neighbors to many others, degrading retrieval [ESTABLISHED]. Mitigation: mutual proximity, local scaling.

### 6.3 Semantic Structure

Embeddings encode various relationships:

- **Synonymy**: similar meanings → close vectors.
- **Antonymy**: opposite meanings → sometimes distant, sometimes close (context-dependent).
- **Hypernymy**: generalization relationships (dog → animal).
- **Analogies**: linear relationships (king - man + woman ≈ queen).

## 7. Applications

### 7.1 Information Retrieval

- **Dense retrieval**: embed queries and documents, find nearest neighbors.
- **Hybrid retrieval**: combine dense and sparse (BM25).
- **Reranking**: cross-encoder for precision.

### 7.2 Semantic Search

Find documents by meaning rather than keywords; powers modern search engines [ESTABLISHED].

### 7.3 Clustering and Classification

- **Clustering**: group similar documents/texts.
- **Classification**: use embeddings as features for downstream models.

### 7.4 Recommendation

Embed items and users for collaborative filtering [EMERGING].

### 7.5 Multimodal Embeddings

Align text, image, audio in shared space (CLIP, ImageBind) [ESTABLISHED].

## 8. Training Objectives Behind Embeddings

Different embedding families optimize different objectives, which explains their behavioral differences [ESTABLISHED]:

- **Word2Vec skip-gram/CBOW**: predict context words; captures paradigmatic relations (substitutes) but weak on syntagmatic (collocations).
- **GloVe**: factorize log co-occurrence counts; blends global statistics with local prediction.
- **fastText**: skip-gram over character n-grams; morphology-aware, handles OOV words via subword composition.
- **ELMo/BERT**: masked token prediction (MLM) — predict a token from bidirectional context; produces deep contextualized vectors.
- **GPT-style**: causal next-token prediction; representations optimized for generation rather than similarity.
- **Sentence embeddings (SBERT, SimCSE, E5)**: contrastive/triplet objectives tuned for semantic similarity; often trained on (query, positive, negative) triplets from retrieval or NLI data.
- **Instruction-tuned embedders** (e.g., newer OpenAI/Cohere models): task-conditioned via prompt prefixes like "Represent this sentence for searching: ..."; improves retrieval for specific intents [EMERGING].

The key insight: an embedding is only as good as the objective that trained it. Similarity-tuned embeddings cluster semantically but may lose syntactic detail; MLM embeddings preserve rich token-level information but aren't directly comparable across sentences without pooling [ESTABLISHED].

## 9. Pooling and Composition Strategies

Token-level contextual embeddings must be composed into fixed-size sentence/document vectors [ESTABLISHED]:

- **Mean pooling**: average token embeddings; simple, strong baseline, loses word-order nuance.
- **CLS token**: BERT's special token; requires fine-tuning to be meaningful.
- **Max pooling**: captures salient features; can overfit to frequent tokens.
- **Attention pooling**: learned weighted combination; better for documents with uneven relevance.
- **Late interaction (ColBERT)**: keep token-level embeddings, compute MaxSim over query–document token pairs; state-of-art for retrieval quality at higher storage cost [ESTABLISHED].
- **Hierarchical**: encode sentences, then encode sequences of sentence embeddings for documents.

Pooling choice materially affects downstream retrieval quality—there is no universally best option [EMERGING].

## 10. Embedding Dimensionality and Efficiency

- **Dimensions**: typical range 384–3072; larger isn't always better—higher dimensions can hurt similarity computation via anisotropy and increase storage/index cost [ESTABLISHED].
- **Matryoshka embeddings**: models trained so that truncated prefixes remain useful (e.g., 256-dim subset of 1024-dim) [EMERGING].
- **Quantization**: int8/binary embeddings shrink index size 4–32× with modest recall loss [ESTABLISHED].
- **Product quantization / PQ**: compress vectors for ANN indexes (FAISS IVF-PQ standard) [ESTABLISHED].

These efficiency techniques determine whether embedding-based retrieval is viable at web scale [ESTABLISHED].

## 11. Evaluation

### 8.1 Intrinsic Evaluation

- **Word similarity**: WordSim-353, SimLex-999, RG-65.
- **Analogy**: Google analogy dataset.
- **Correlation**: Spearman correlation with human judgments.

### 8.2 Extrinsic Evaluation

- **Downstream tasks**: classification, NER, QA.
- **Retrieval**: Recall@K, NDCG.
- **Clustering**: purity, NMI.

### 8.3 Challenges

- **Benchmark saturation**: models exceed human agreement on some benchmarks.
- **Domain specificity**: embeddings trained on general text may fail on specialized domains.
- **Bias evaluation**: measure and mitigate demographic biases.

## 12. Limitations and Challenges

1. **Polysemy and homonymy**: static embeddings fail; contextual embeddings partially address.
2. **Bias**: embeddings reflect societal biases; can amplify discrimination [ESTABLISHED].
3. **Domain mismatch**: general embeddings underperform on specialized domains.
4. **Interpretability**: dimensions don't correspond to human-interpretable features.
5. **Computational cost**: large embedding models require significant resources.
6. **Multilingual fairness**: performance disparities across languages.

## 13. Open Problems

1. **True semantic understanding**: embeddings capture statistical patterns, not genuine meaning [CONTESTED].
2. **Compositional semantics**: representing meaning of phrases/sentences compositionally.
3. **Dynamic embeddings**: representations that adapt to context and domain.
4. **Cross-modal alignment**: better integration of text, image, audio, video.
5. **Efficient embeddings**: smaller models with comparable performance.
6. **Bias mitigation**: embeddings free of demographic and cultural biases.

## 14. Theoretical Accounts: What Do Embeddings Encode?

Three competing accounts describe what embeddings represent [CONTESTED]:

- **Distributional semantics (symbolic-leaning)**: embeddings approximate pointwise mutual information between words and contexts; dimensions correspond (loosely) to semantic features. Supported by probing studies showing that embeddings encode syntax, semantics, and world knowledge linearly [ESTABLISHED].
- **Distributed/connectionist**: meaning is the pattern of activations; no localist symbols exist; "meaning" just is the geometry [CONTESTED].
- **Predictive-processing / world-model**: embeddings are compressed world models trained to predict observations; supports reasoning because prediction requires structure [CONTESTED].

Empirical probes (which we summarize, not adjudicate): embeddings linearly encode part-of-speech, syntactic depth, tense, sentiment, and factual attributes (e.g., "capital of France" directions exist in some models) [ESTABLISHED]. Whether this constitutes "understanding" is the same contested question as for LLMs generally (Chapter 35) [CONTESTED].

## 15. Practical Guidance for Embedding Selection

For corpus builders and practitioners, the selection decision tree is roughly [ESTABLISHED]:

1. **Task**: retrieval → contrastive sentence embedders (E5, BGE, Voyage, OpenAI ada/3-large); classification → fine-tune any encoder; similarity → SBERT-family.
2. **Domain**: general web text vs. specialized (legal, medical, code) — prefer domain-fine-tuned embedders or late-interaction models.
3. **Multilingual needs**: multilingual-e5, BGE-M3, LaBSE; verify per-language performance, not just averages.
4. **Latency/cost**: small models (all-MiniLM, bge-small) for edge; API embedders for convenience; self-hosted for privacy.
5. **Versioning discipline**: never mix embeddings from different model versions in one index; re-embed on upgrade.

A common production mistake is using generative LLM hidden states as embeddings without similarity fine-tuning — they underperform dedicated embedders on retrieval benchmarks despite coming from "smarter" models [ESTABLISHED].

## 16. Embeddings as Knowledge Structures

For the information-sciences reader, embeddings deserve explicit treatment as knowledge-organization artifacts [ESTABLISHED]:

- **Semantic indexing**: embeddings convert unstructured text into a metric space where proximity encodes relatedness — a form of automatic thesaurus construction at scale.
- **Clustering as classification**: embedding clusters approximate conceptual categories without labels; cluster quality depends on the embedding objective and data coverage.
- **Analogical reasoning**: vector arithmetic (king − man + woman ≈ queen) works because embeddings encode relational structure linearly — a surprising empirical regularity that has practical uses (e.g., bias measurement: profession embeddings vs. gender directions) [ESTABLISHED].
- **Provenance and lineage**: an embedding is meaningless without its model version, training data, and pooling method; corpus systems storing embeddings must record this metadata for reproducibility — a direct parallel to dataset versioning in data engineering (Division 17).
- **Geometric anomalies**: hubness, anisotropy, and dead dimensions are failure modes invisible in aggregate metrics; embedding-space audits (intrinsic dimensionality, neighbor consistency) are underused diagnostics [EMERGING].

## 17. Embedding Training Pipelines in Practice

### 17.1 From Raw Text to Production Embedder

A production sentence embedder results from a multi-stage pipeline [ESTABLISHED]:

1. **Backbone pretraining**: masked language modeling or causal LM on trillions of tokens produces contextual token representations.
2. **Pooling**: mean/CLS pooling to fixed-size vectors.
3. **Contrastive fine-tuning**: pairs of (query, relevant passage) or (anchor, positive, negative) triplets train the embedding space via InfoNCE; data sources include MS MARCO, NLI datasets, synthetic QA pairs, and distillation from stronger teachers.
4. **Hard negative mining**: selecting challenging negatives (near-misses rather than random) is the single highest-impact training choice; poor negatives yield saturated, uninformative gradients [ESTABLISHED].
5. **Instruction tuning**: prefixing inputs with task descriptions ("retrieve relevant passages for:") improves zero-shot generalization across retrieval tasks [EMERGING].
6. **Evaluation**: MTEB (Massive Text Embedding Benchmark) aggregates dozens of tasks; leaderboard positions shift frequently [ESTABLISHED].

### 17.2 Distillation and Compression

Smaller embedders are trained by distilling larger ones: the student matches teacher similarity distributions or embeddings on large text corpora, achieving 90%+ of teacher quality at 5–10× smaller size [ESTABLISHED]. Techniques include embedding regression, similarity-distribution matching, and contrastive distillation [ESTABLISHED].

### 17.3 Domain Adaptation

General embedders underperform on specialized corpora (legal, biomedical, code). Domain adaptation via continued contrastive pretraining on domain text, or fine-tuning on domain-specific query–document pairs, recovers much of the gap [ESTABLISHED]. Code embeddings (CodeBERT, voyage-code) are a notable success: retrieval over code repositories uses embeddings trained on GitHub-scale data [ESTABLISHED].

## 18. Failure Modes and Diagnostics

Embedding failures are systematic and diagnosable [ESTABLISHED]:

- **Antonym collapse**: antonyms ("good"/"bad") sometimes embed closer than synonyms because they share contexts; contrastive fine-tuning on NLI data (entailment vs contradiction) partially fixes this.
- **Frequency bias**: frequent words dominate neighbor lists; rare entities get poor representations — long-tail knowledge is underrepresented.
- **Compositionality failure**: sentence embeddings can rate "a dog bites a man" and "a man bites a dog" as near-identical despite reversed meaning; bag-of-words-like pooling loses role structure. Late-interaction models (ColBERT) mitigate this by preserving token-level matching [EMERGING].
- **Negation blindness**: embeddings notoriously struggle with negation ("not happy" vs "happy"); documented in probing studies [ESTABLISHED].
- **Cross-lingual misalignment**: "false friends" (words similar across languages but different meanings, e.g., English "gift" vs German "Gift" = poison) reveal imperfect multilingual alignment [ESTABLISHED].

Diagnostics: neighbor inspection, probing classifiers (train linear probe for linguistic properties), CKA similarity between layer representations, and retrieval recall on targeted test sets [ESTABLISHED].

## 19. Embeddings in Production Systems

### 19.1 Index Architecture

Production embedding retrieval requires: (a) batch embedding pipelines with versioning; (b) ANN indexes (HNSW for recall-critical, IVF-PQ for memory-critical, ScaNN for Google-scale); (c) metadata filtering combined with vector search; (d) re-ranking with cross-encoders or LLMs for top-k precision [ESTABLISHED]. Hybrid systems fuse vector scores with BM25 via reciprocal rank fusion — the standard robust pattern [ESTABLISHED].

### 19.2 Operational Concerns

- **Embedding drift**: as corpora update, index staleness grows; scheduled re-embedding and incremental indexing are required.
- **Model upgrades**: new embedder versions produce incomparable vectors; migration requires full re-indexing — plan for it.
- **Cost**: embedding billions of documents is a real compute line item; Matryoshka/quantized embeddings reduce storage and search cost [ESTABLISHED].
- **Multilingual indexes**: mixed-language corpora need either multilingual embedders or per-language indexes with a routing layer [ESTABLISHED].

## 20. Embedding Geometry: A Deeper Look

### 20.1 Anisotropy and the Cone Problem

Word embeddings famously occupy a narrow cone rather than the full space; average pairwise cosine similarity can exceed 0.7 even for unrelated words [ESTABLISHED]. This compresses the effective dimensionality and makes nearest-neighbor search dominated by frequency rather than semantics. Mitigations: all-but-the-top dimension removal, centering, whitening transformations — post-hoc fixes that improve retrieval ~5–15% on some benchmarks [ESTABLISHED].

### 20.2 Hubness

In high dimensions, some points become "hubs" — nearest neighbors to disproportionately many queries — degrading retrieval fairness [ESTABLISHED]. Local scaling (divide similarity by local density) and mutual-proximity metrics mitigate hubness [ESTABLISHED].

### 20.3 Linear Structure

Word embeddings exhibit remarkable linear regularities: analogies solve as vector arithmetic, sentiment directions are approximately linear, and many semantic attributes can be probed with linear classifiers [ESTABLISHED]. This has practical uses — bias measurement via gender/profession directions, controllable generation via activation steering — but also means embeddings can encode and propagate the biases present in training corpora [ESTABLISHED].

## 21. Conclusion / Synthesis

Language representations have evolved from static word vectors to contextual embeddings to sentence and document embeddings. The distributional hypothesis remains foundational, but modern approaches leverage deep neural networks and massive corpora. Contextual embeddings from transformers have become the standard for NLP tasks. Sentence and document embeddings enable semantic search and retrieval. Cross-lingual representations facilitate multilingual applications. Despite progress, challenges remain: bias, polysemy, domain specificity, and the fundamental question of whether embeddings capture genuine meaning or merely statistical regularities.

## Cross-References

- Chapter 033 (Large Language Models; AIIS-06-033) — transformer-based contextual embeddings.
- Chapter 034 (Multimodal Foundation Models; AIIS-06-034) — cross-modal embeddings and retrieval.
- Chapter 036 (Linguistic Foundations; AIIS-07-036) — linguistic theory underlying representations.
- Chapter 040 (Low-Resource and Multilingual NLP; AIIS-07-040) — cross-lingual challenges.
- Division 16 (Information Retrieval) — retrieval applications of embeddings.

## References / Further Reading

- Mikolov, T., et al. "Efficient Estimation of Word Representations in Vector Space." ICLR 2013.
- Pennington, J., et al. "GloVe: Global Vectors for Word Representation." EMNLP 2014.
- Bojanowski, P., et al. "Enriching Word Vectors with Subword Information." TACL 2017.
- Peters, M., et al. "Deep Contextualized Word Representations." NAACL 2018.
- Devlin, J., et al. "BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding." NAACL 2019.
- Reimers, N., & Gurevych, I. "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks." EMNLP 2019.
- Gao, T., et al. "SimCSE: Simple Contrastive Learning of Sentence Embeddings." EMNLP 2021.
- Conneau, A., et al. "Unsupervised Cross-lingual Representation Learning at Scale." ACL 2020.
- Muennighoff, N., et al. "MTEB: Massive Text Embedding Benchmark." EACL 2023.

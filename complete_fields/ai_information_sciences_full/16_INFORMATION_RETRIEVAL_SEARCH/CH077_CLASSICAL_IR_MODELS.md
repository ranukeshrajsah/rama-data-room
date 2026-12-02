---
domain_id: AIIS-16-077
title: "Classical Information Retrieval Models"
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div16-18
keywords: [Boolean retrieval, vector space model, TF-IDF, BM25, probabilistic retrieval, language models, relevance feedback, query expansion, Rocchio, divergence from randomness]
evidence_labels: [ESTABLISHED, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/16_INFORMATION_RETRIEVAL_SEARCH/CH077_CLASSICAL_IR_MODELS.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Classical Information Retrieval Models

## Abstract

Classical information retrieval models define the mathematical machinery that maps a query and a document collection to a ranked list of documents. This chapter develops the principal model families in order of increasing sophistication: Boolean retrieval as exact set matching; the vector-space model with TF-IDF weighting and cosine similarity; probabilistic models culminating in BM25, the dominant production lexical ranker; language-model approaches based on query likelihood and divergence from randomness; and query-side enhancement techniques — relevance feedback (Rocchio), pseudo-relevance feedback, and query expansion — that adapt retrieval to the user's need. For each model we give formal definitions, worked mathematics, complexity and assumptions, strengths, and failure modes, and we explain why BM25-class models remain the backbone of production search even as neural retrievers (Chapter 78; AIIS-16-078) take over semantic matching.

## Keywords

Boolean retrieval, vector space model, TF-IDF, cosine similarity, BM25, probabilistic IR, query likelihood, language modeling, pseudo-relevance feedback, Rocchio, query expansion, term weighting

## 1. The Retrieval Model Framework

A retrieval model consists of: a document representation, a query representation, a scoring function $s(q, d)$, and a ranking rule (descending score). Classical models differ in the semantics of $s$ — set membership, vector similarity, probability of relevance, or likelihood — but share the pipeline of Chapter 76 (AIIS-16-076) [ESTABLISHED].

We write the collection as $D = \{d_1, \dots, d_N\}$ with vocabulary $V = \{t_1, \dots, t_V\}$, and denote term frequency of $t$ in document $d$ by $f_{t,d}$ (often $tf_{t,d}$), document frequency by $df_t$, and collection size $N$.

## 2. Boolean Retrieval

Boolean retrieval treats each document as a set of terms and answers queries built from AND, OR, NOT over terms. Formally, a document matches if the Boolean expression over its term set evaluates true.

### 2.1 Properties

- Exact, predictable semantics: AND queries guarantee all terms present; OR guarantees at least one [ESTABLISHED].
- No ranking in the basic model; commercial systems historically ranked Boolean matches by ad hoc weights.
- Adjacency and phrase operators (e.g., NEAR/k) require positional indexes [ESTABLISHED].

### 2.2 Limitations

Patterson's critique and decades of practice show Boolean retrieval fails on natural queries because users cannot estimate collection statistics and because binary matching ignores term importance and partial matches [ESTABLISHED]. A query "climate change policy" AND-ed strictly misses documents using synonyms. Boolean models survive in faceted enterprise search, legal research with mandatory terms, and as the first stage of hybrid pipelines [ESTABLISHED].

## 3. The Vector Space Model

### 3.1 Formal Definition

The vector-space model (VSM), introduced by Salton et al. (1975), represents each document and query as a vector in $\mathbb{R}^V$: the $t$-th component is the weight of term $t$ [ESTABLISHED]. Documents and queries are compared by a similarity function; the standard is cosine similarity:

$$\text{sim}(q, d) = \frac{\mathbf{q} \cdot \mathbf{d}}{\|\mathbf{q}\|\,\|\mathbf{d}\|} = \frac{\sum_{t \in V} w_{t,q}\, w_{t,d}}{\sqrt{\sum_t w_{t,q}^2}\sqrt{\sum_t w_{t,d}^2}}$$

### 3.2 Term Weighting: TF-IDF

Raw term frequency saturates and overweights repeated terms; the standard weighting combines term frequency with inverse document frequency:

$$w_{t,d} = \frac{f_{t,d}}{\sum_{t' \in d} f_{t',d}} \quad\text{(normalized tf)}, \qquad idf_t = \log\frac{N}{df_t + 1} + 1 \;\text{(or variants)}$$

The combined weight is typically $w_{t,d} = tf_{t,d} \cdot idf_t$ with various normalizations. $idf$ downweights ubiquitous terms ("the", "system") and upweights discriminative ones [ESTABLISHED]. Common variants:

- $idf_t = \log(N/df_t)$ — unbounded for singleton terms;
- Robertson–Sparck Jones smoothings: $\log\frac{N - df_t + 0.5}{df_t + 0.5}$;
- BM25's probabilistic idf: $\log\frac{N - df_t + 0.5}{df_t + 0.5}$ (Section 4.2).

### 3.3 Properties and Limitations

The VSM supports partial matching and real-valued ranking, and its geometry made it the natural substrate for latent semantic analysis (LSA) and, later, dense embeddings [ESTABLISHED]. Limitations [ESTABLISHED]:

- **Term independence:** co-occurrence structure is ignored; "bank" (river/finance) ambiguity is unresolvable without context.
- **Vocabulary mismatch:** synonyms and morphological variants are treated as unrelated dimensions unless stemmed.
- **Length bias:** longer documents accumulate more term matches; cosine normalization mitigates but does not eliminate it.
- **Bag-of-words:** word order and phrase structure are discarded (positional indexes can partially recover this).

### 3.4 Worked Example

Collection: three documents on databases — $d_1$: "database systems transactions", $d_2$: "database transactions isolation", $d_3$: "information retrieval models". Query: "database transactions". With $N=3$: $df_{\text{database}}=2$, $df_{\text{transactions}}=2$, $df_{\text{systems}}=1$, $df_{\text{isolation}}=1$, $df_{\text{information}}=1$, $df_{\text{retrieval}}=1$, $df_{\text{models}}=1$. Using $idf_t = \log(N/df_t)$: $idf_{db} = \log 1.5 \approx 0.405$, $idf_{tx} \approx 0.405$ (base $e$; $\ln 1.5 = 0.405$). Document vectors have unit-normalized term components; $d_1$ and $d_2$ both match both query terms, while $d_3$ scores zero. Cosine ranking places $d_1, d_2$ above $d_3$ regardless of term frequency weighting subtleties — illustrating both the model's robustness and its inability to distinguish $d_1$ from $d_2$ without richer features [ESTABLISHED].

## 4. Probabilistic Retrieval Models

### 4.1 The Binary Independence Model (BIM)

The probabilistic turn — Robertson, Sparck Jones, and colleagues at Cranfield and City University London — treats relevance as a binary latent variable $R$ and ranks by $P(R \mid q, d)$ [ESTABLISHED]. Under the BIM, terms occur independently in relevant and nonrelevant documents:

$$P(d \mid R) = \prod_t P(t \mid R)^{w_{t,d}}\, P(\bar{t} \mid R)^{1 - w_{t,d}}$$

where $w_{t,d} \in \{0,1\}$ indicates term presence. By Bayes' rule and monotonicity of $\log$, ranking reduces to:

$$\log \frac{P(R \mid d, q)}{P(\bar{R} \mid d, q)} = \sum_{t \in q} w_{t,d} \log \frac{P(t \mid R)}{P(t \mid \bar{R})} + \text{const}$$

Estimating $P(t \mid R)$ requires relevance judgments; the Robertson–Spärck Jones formula supplies weights $w_t = \log \frac{(r_t + 0.5)/(R - r_t + 0.5)}{(n_t - r_t + 0.5)/(N - n_t - R + r_t + 0.5)}$ where $r_t$ is the number of relevant documents containing $t$ [ESTABLISHED]. The BIM establishes the principle that retrieval is probabilistic inference under a generative model — the intellectual ancestor of language-model IR.

### 4.2 BM25

BM25 (Robertson & Walker, 1994; Robertson & Zaragoza, 2009) extends the BIM by allowing term frequency and document length:

$$\text{BM25}(q, d) = \sum_{t \in q} \text{idf}_t \cdot \frac{f_{t,d}\, (k_1 + 1)}{f_{t,d} + k_1 \left(1 - b + b \cdot \frac{|d|}{\text{avgdl}}\right)}$$

where $\text{idf}_t = \log \frac{N - df_t + 0.5}{df_t + 0.5}$ (plus a positive variant $\log(1 + \frac{N - df_t + 0.5}{df_t + 0.5})$ used in some implementations), $|d|$ is document length, $\text{avgdl}$ is average document length, and $k_1, b$ are tunable parameters [ESTABLISHED].

Interpretation [ESTABLISHED]:

- The term-frequency component $f_{t,d}(k_1+1) / (f_{t,d} + K)$ saturates: the first occurrence of a term contributes most, and repeated occurrences yield diminishing returns. As $f_{t,d} \to \infty$, the term score approaches $\text{idf}_t (k_1 + 1)$.
- $K = k_1(1 - b + b \, |d|/\text{avgdl})$ implements length normalization: longer documents are penalized relative to average length; $b=0$ disables length normalization, $b=1$ full.
- Typical values: $k_1 \in [1.2, 2.0]$, $b \approx 0.75$ [ESTABLISHED].
- BM25 can be derived as a Bayesian binary relevance model with a specific tf saturation function (Lv & Zhai, 2011), unifying probabilistic and vector-space views [ESTABLISHED].

BM25 is the default lexical ranker in Lucene, Elasticsearch, and most enterprise search stacks [ESTABLISHED]. Its weaknesses are inherited: term independence, no semantic matching, sensitivity to vocabulary mismatch, and additive independence of query terms (no phrase or proximity modeling unless positional fields are added) [ESTABLISHED].

### 4.3 Other Classical Probabilistic Models

- **Divergence from randomness (DFR)** and **PL2** models score documents by the divergence between the document's term distribution and a random distribution [ESTABLISHED].
- **Language-model approaches:** query likelihood $P(q \mid d) = \prod_{t \in q} P(t \mid d)$ with MLE $P(t \mid d) = f_{t,d}/|d|$ plus smoothing (Jelinek–Mercer, Dirichlet, absolute discounting) — see Section 5.
- **Inference networks** (Turtle & Croft, 1991) generalize probabilistic IR into a Bayesian network over evidence; largely historical but conceptually important [HISTORICAL].

## 5. Language-Model Approaches to IR

The LM view treats each document as a language model generating the query. Documents are ranked by the likelihood of the query under the document model, $P(q \mid d)$, with smoothing against a collection model $P(t \mid C)$ [ESTABLISHED]:

$$P(q \mid d) = \prod_{t \in q} P(t \mid d), \qquad P_{\text{JM}}(t \mid d) = \lambda \frac{f_{t,d}}{|d|} + (1 - \lambda) P(t \mid C)$$

(Jelinek–Mercer interpolation) or Dirichlet smoothing $P(t \mid d) = \frac{f_{t,d} + \mu P(t \mid C)}{|d| + \mu}$ [ESTABLISHED]. Zhai and Lafferty (2001) showed query likelihood with Dirichlet smoothing is highly competitive with BM25 and often superior on some collections; smoothing parameter $\mu$ controls the bias toward long documents [ESTABLISHED].

Critiques [ESTABLISHED]: document models treat documents as generative samples, which is a poor metaphor for authored text; smoothing dominates behavior; and the approach remains lexical — it cannot match synonyms. LM IR is nevertheless historically pivotal: it is the direct precursor of neural IR's embedding paradigm, where the "document model" becomes a learned function rather than a term distribution [EMERGING as a framing].

## 6. Relevance Feedback and Query Expansion

### 6.1 Rocchio Feedback

The Rocchio algorithm (1971) moves the query vector toward relevant documents and away from nonrelevant ones:

$$\mathbf{q}_1 = \alpha \mathbf{q}_0 + \beta \frac{1}{|D_R|} \sum_{d \in D_R} \mathbf{d} - \gamma \frac{1}{|D_{\bar{R}}|} \sum_{d \in D_{\bar{R}}} \mathbf{d}$$

with $\alpha + \beta + \gamma = 1$ typically [ESTABLISHED]. Rocchio feedback improves recall by injecting document terms into the query, but suffers from topic drift when feedback documents are off-target [ESTABLISHED].

### 6.2 Pseudo-Relevance Feedback (PRF)

When no explicit judgments exist, the top-$k$ retrieved documents are assumed relevant (Rocchio's "automatic" variant). PRF, implemented in Lucene as the relevance model (Lavrenko & Croft, 2001), estimates a relevance model $R$ as a mixture of the query and top documents:

$$P(t \mid R) = \lambda \frac{f_{t,q}}{|q|} + (1-\lambda) \sum_{d \in D_k} P(d \mid R)\, \frac{f_{t,d}}{|d|}$$

expanded iteratively. PRF helps short or underspecified queries but can amplify first-pass errors (query drift) [ESTABLISHED]. Modern expansion uses learned query rewriters and neural generative expansion instead (Chapter 78) [EMERGING].

### 6.3 Query Reformulation and Thesauri

Manual thesauri and controlled vocabularies (Chapter 15's domain) map query terms to synonyms; automatic expansion learns term associations from corpora or click logs [ESTABLISHED]. The trade-off — recall gain versus precision loss and drift — is the same across all expansion methods [ESTABLISHED].

## 7. Implementation Notes and Worked Examples

### 7.1 Lucene-Style BM25 Scoring

Apache Lucene (the substrate of Elasticsearch, Solr, and many enterprise engines) implements BM25 with per-field statistics. For each query term $t$ and field $f$, the score contribution is approximately:

$$\text{score}(q,d) = \sum_{t \in q} \text{boost}_f \cdot \text{idf}_t \cdot \frac{f_{t,d}(k_1+1)}{f_{t,d} + k_1(1 - b + b \cdot |d|/\text{avgdl})}$$

with coordination factors rewarding documents matching more query terms, and query-time boosts for phrases and slop [ESTABLISHED]. Lucene's default parameters ($k_1 = 1.2$, $b = 0.75$) come from extensive TREC tuning [ESTABLISHED]. Implementations must handle: document-length normalization edge cases (empty documents, single-term documents), score caching for repeated queries, and early termination (WAND/maxscore algorithms) that skip documents that cannot make the top-$k$ [ESTABLISHED].

### 7.2 Term-Weighting Variants

Beyond classic TF-IDF, alternative weighting schemes persist [ESTABLISHED]:

- **BM25+ / BM25L:** modifications to tf saturation and length normalization that improve effectiveness on verbose documents [ESTABLISHED].
- **PL2 and DFR models:** divergence-from-randomness models estimating how surprising a document's term distribution is relative to a random model; competitive with BM25 on TREC collections [ESTABLISHED].
- **Language-model with absolute discounting:** $P(t \mid d) = \frac{\max(f_{t,d} - \delta, 0)}{|d|} + \lambda_t P(t \mid C)$, which handles unseen terms more smoothly than Jelinek–Mercer [ESTABLISHED].

These variants matter less than parameter tuning: BM25's effectiveness depends heavily on $k_1$, $b$, and idf variant choice for a given corpus [ESTABLISHED].

### 7.3 Worked BM25 Example

Collection: 10 documents, average length $\text{avgdl} = 100$ terms. Query: "database transactions" with $k_1 = 1.2$, $b = 0.75$. Suppose $df_{\text{database}} = 4$, $df_{\text{transactions}} = 2$:

$$\text{idf}_{\text{db}} = \log\frac{10 - 4 + 0.5}{4 + 0.5} = \log\frac{6.5}{4.5} \approx \log(1.444) \approx 0.367$$
$$\text{idf}_{\text{tx}} = \log\frac{10 - 2 + 0.5}{2 + 0.5} = \log\frac{8.5}{2.5} \approx \log(3.4) \approx 1.224$$

Document $d$: $|d| = 120$, $f_{\text{db},d} = 2$, $f_{\text{tx},d} = 1$:

$$K = 1.2\left(1 - 0.75 + 0.75 \cdot \frac{120}{100}\right) = 1.2(0.25 + 0.9) = 1.38$$

$$\text{db contribution} = 0.367 \cdot \frac{2 \cdot 2.2}{2 + 1.38} = 0.367 \cdot \frac{4.4}{3.38} \approx 0.477$$
$$\text{tx contribution} = 1.224 \cdot \frac{1 \cdot 2.2}{1 + 1.38} = 1.224 \cdot \frac{2.2}{2.38} \approx 1.131$$

Total $\approx 1.61$. A shorter document ($|d| = 60$) with the same frequencies scores higher (less length penalty), while a document with $f_{\text{db}} = 5$ scores only modestly more than $f_{\text{db}} = 2$ (saturation) — illustrating the model's core behaviors [ESTABLISHED].

### 7.4 Pseudo-Relevance Feedback in Practice

Lucene's `MoreLikeThis` and query-time PRF expand the query with terms from top documents; parameters (number of feedback docs, terms to add, expansion weights) strongly affect outcomes. PRF helps short queries but can hurt precise queries; it is typically disabled by default in modern engines in favor of learned expansion [ESTABLISHED].

## 8. Learning-to-Rank: The Bridge to Modern IR

Before neural retrievers, the state of the art was learning-to-rank: given features $\phi(q, d)$ (BM25 score, field matches, click counts, link features), train a model $f$ to optimize a ranking loss. Pointwise (regression on relevance labels), pairwise (preference classification), and listwise (direct optimization of NDCG-like objectives) formulations are standard [ESTABLISHED]. Gradient-boosted trees (LambdaMART; Burges, 2010) dominated benchmarks through the 2010s [ESTABLISHED]. LTR connects classical models (as feature generators) to machine learning and is the direct ancestor of neural ranking in Chapter 78 [ESTABLISHED].

## 9. Mathematical Foundations and Information-Theoretic Perspectives

### 9.1 Retrieval as Estimation

All classical models can be unified under the view that retrieval estimates the probability of relevance or a surrogate utility. The vector-space model estimates similarity geometrically; probabilistic models estimate $P(R \mid q, d)$ under generative assumptions; language models estimate $P(q \mid d)$ under a document language model [ESTABLISHED]. The differences are in assumptions and inductive biases, not in the fundamental operation of scoring and ranking [ESTABLISHED].

### 9.2 Information-Theoretic Views

Information theory provides alternative framings [ESTABLISHED]:

- **Relevance as information gain:** a relevant document reduces uncertainty about the user's need; metrics like information gain formalize this (Chapter 66; AIIS-14-066).
- **Query likelihood as compression:** documents that "compress" the query well (high likelihood) are ranked higher; this connects LM IR to MDL principles.
- **Divergence from randomness:** DFR models explicitly measure how surprising a document is relative to a random collection model — an information-theoretic divergence measure.
- **Entropy-based weighting:** terms with high entropy (uniform distribution) carry less information; idf is a form of entropy weighting.

These perspectives are elegant but have not displaced practical models; BM25 remains the pragmatic optimum [ESTABLISHED].

### 9.3 The Geometry of Retrieval

The vector-space model's geometry has been extensively studied: term-document matrices are sparse, high-dimensional, and approximately low-rank; latent semantic analysis (LSA) applies SVD to discover latent topics; random indexing offers scalable alternatives [ESTABLISHED]. The geometry explains both the model's strengths (smooth similarity gradients) and weaknesses (hubness — some documents are near everything, and the curse of dimensionality making distances uninformative) [ESTABLISHED]. Modern embeddings inherit and amplify these geometric properties, for better and worse (Chapter 78; AIIS-16-078) [ESTABLISHED].

### 9.4 Assumptions and Their Violations

Every classical model rests on assumptions that real data violates [ESTABLISHED]:

- **Term independence:** violated by phrases, collocations, and semantic dependencies.
- **Bag-of-words:** violated by word order, syntax, and context.
- **Stationary collections:** violated by evolving corpora and queries.
- **Relevance as topicality:** violated by user needs for credibility, novelty, or format.
- **Query as bag of terms:** violated by operators, intent, and context.

Neural methods relax some assumptions (learned representations capture dependencies) but introduce new ones (training distribution matches test, embeddings preserve relevance) [EMERGING].

## 10. Advanced and Hybrid Classical Techniques

### 10.1 Structured and Field-Aware Retrieval

Classical models extend naturally to structured documents: separate indexes per field (title, abstract, body, metadata), field-weighted scoring, and zone weighting (matches near document start weighted higher) [ESTABLISHED]. XML and semi-structured retrieval add path/context constraints — retrieving elements matching structural patterns, not just text [ESTABLISHED]. These techniques remain essential in enterprise search, legal retrieval, and scientific literature search [ESTABLISHED].

### 10.2 Combining Evidence: Data Fusion

Multiple retrieval signals — different fields, different models, different query formulations — must be combined. **CombSUM** and **CombMNZ** fuse ranked lists by summing or max-normalizing scores; **Reciprocal Rank Fusion** (used in modern hybrid systems) is simpler and robust to score scale differences [ESTABLISHED]. The key insight: different signals capture different aspects of relevance; fusion often outperforms any single signal [ESTABLISHED].

### 10.3 Query Performance Prediction

Before running expensive retrieval, systems predict query difficulty: clarity scores (query clarity = divergence between relevant and nonrelevant term distributions), σ-op and WIG baselines, and modern neural predictors [ESTABLISHED]. Performance prediction enables: deciding when to use expensive methods, estimating result quality, and routing queries to appropriate pipelines [EMERGING].

### 10.4 Efficiency: From Theory to Practice

Classical models face efficiency challenges at scale: evaluating every document against every query is infeasible [ESTABLISHED]. Solutions: inverted indexes (only documents containing query terms are scored), early termination (maxscore/WAND skip low-scoring docs), impact-ordered indexes (store upper bounds for pruning), and approximate evaluation [ESTABLISHED]. These techniques make BM25-class scoring practical at web scale [ESTABLISHED].

### 10.5 The Enduring Value of Classical Models

Classical models persist because they are: interpretable (term weights have meaning), efficient (decades of optimization), robust (no training data needed), and complementary to neural methods (lexical precision where embeddings fail) [ESTABLISHED]. The modern hybrid approach — BM25 for recall, dense for semantics, cross-encoder for precision — leverages classical strengths rather than replacing them [ESTABLISHED].

## 11. Classical Models in Modern Context

### 11.1 BM25 in Production

BM25 remains the default lexical ranker in Lucene, Elasticsearch, OpenSearch, and most enterprise search systems [ESTABLISHED]. Its dominance reflects: decades of optimization, no training data requirement, interpretability, and consistent performance across domains [ESTABLISHED]. Even neural-first systems use BM25 for hybrid retrieval — its lexical precision complements embedding recall [ESTABLISHED].

### 11.2 Learning-to-Rank Evolution

LTR evolved from feature engineering (hand-crafted BM25, field matches, click features) to neural approaches (end-to-end learned representations) [ESTABLISHED]. LambdaMART and gradient-boosted trees dominated the 2010s; cross-encoders and bi-encoders now dominate but still use classical scores as features [ESTABLISHED]. The progression shows classical models becoming components rather than competitors [ESTABLISHED].

### 11.3 The Persistence of Simple Models

Occam's razor applies to IR: simple models (BM25, TF-IDF) often match or beat complex models when data is limited or domains are specialized [ESTABLISHED]. The neural era's improvements are largest on large, well-resourced benchmarks; on niche domains with scarce data, classical methods remain competitive [ESTABLISHED]. This "no free lunch" principle guides practical system design: start simple, add complexity only when justified [ESTABLISHED].

### 11.4 Classical Models as Baselines

Classical models serve as essential baselines: any new method must beat BM25 to claim improvement [ESTABLISHED]. This discipline prevents hype and ensures progress is measured against proven alternatives [ESTABLISHED]. The BEIR benchmark explicitly includes BM25 as a baseline, revealing that many neural models underperform on zero-shot tasks [ESTABLISHED].

## 12. Comparative Summary and Limitations

| Model | Score semantics | Handles tf | Handles length | Semantic matching | Training data |
|---|---|---|---|---|---|
| Boolean | membership | no | no | no | none |
| Vector/TF-IDF | cosine similarity | linear | implicit | no | none |
| BM25 | relevance probability (approx.) | saturating | explicit | no | none (params tuned) |
| LM / query likelihood | likelihood | via smoothing | via smoothing | no | collection stats |
| Rocchio/PRF | vector or LM score | yes | yes | limited | feedback docs |
| LTR | learned utility | via features | via features | via features | relevance labels |

Common failure modes [ESTABLISHED]: vocabulary mismatch, polysemy (homonyms conflated), inability to rank by authority or freshness, sensitivity to document length and field structure, and brittleness on queries with operators or rare terms. All are addressed — incompletely — by neural methods in Chapter 78 [EMERGING].

## 13. Conclusion

Classical IR models encode strong inductive biases — term independence, bag-of-words, generative assumptions — that remain remarkably effective. BM25's saturating term-frequency function and length normalization, derived from probabilistic principles, still outperform many learned alternatives on lexical tasks [ESTABLISHED]. The chapter's models supply the feature substrate and baselines that neural retrievers build upon; the transition from estimating $P(R \mid q,d)$ over term statistics to embedding queries and documents jointly is the subject of Chapter 78 (AIIS-16-078).

## Cross-References

- Chapter 76 (IR Foundations and the Retrieval Process; AIIS-16-076) — pipeline, relevance theory, specialized domains
- Chapter 78 (Neural and Semantic Information Retrieval; AIIS-16-078) — dense retrieval, ANN, hybrid ranking, neural reranking
- Chapter 79 (Search Engine Architecture and IR Evaluation; AIIS-16-079) — inverted indexes, ranking pipelines, evaluation metrics
- Chapter 80 (Conversational and Generative Search; AIIS-16-080) — query transformation and grounded generation
- Chapter 16 (Supervised Learning Classical; AIIS-04-016) — ML foundations underlying learning-to-rank
- Chapter 17 (Supervised Learning Classical Algorithms; AIIS-04-017) — gradient-boosted trees used in LambdaMART
- Chapter 66 (Information Foundations; AIIS-14-066) — information-theoretic interpretation of retrieval

## References / Further Reading

- Manning, C. D., Raghavan, P., & Schütze, H. (2008). *Introduction to Information Retrieval*. Cambridge University Press.
- Baeza-Yates, R., & Ribeiro-Neto, B. (2011). *Modern Information Retrieval* (2nd ed.). Addison-Wesley.
- Robertson, S. E., & Walker, S. (1994). Some simple effective approximations to the 2-Poisson model. *SIGIR '94*.
- Robertson, S. E., & Zaragoza, H. (2009). The probabilistic relevance framework: BM25 and beyond. *Foundations and Trends in IR*, 3(4), 333–389.
- Zhai, C., & Lafferty, J. (2001). A study of smoothing methods for language models applied to ad hoc information retrieval. *SIGIR '01*.
- Lavrenko, V., & Croft, W. B. (2001). Relevance based language models. *SIGIR '01*.
- Rocchio, J. J. (1971). Relevance feedback in information retrieval. In *The SMART Retrieval System*. Prentice-Hall.
- Salton, G., Wong, A., & Yang, C.-S. (1975). A vector space model for automatic indexing. *CACM*, 18(11), 613–620.
- Burges, C. J. C. (2010). From rankNet to LambdaRank to LambdaMART: An overview. *Microsoft Research Technical Report*.
- Lv, Y., & Zhai, C. (2011). Lower-bounding term frequency normalization. *CIKM '11*.
- Turtle, H., & Croft, W. B. (1991). Evaluation of an inference network-based retrieval model. *TOIS*, 9(3), 187–222.

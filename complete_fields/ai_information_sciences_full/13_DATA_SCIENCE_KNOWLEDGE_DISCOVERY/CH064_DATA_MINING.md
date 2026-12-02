---
domain_id: AIIS-13-064
title: Data Mining and Pattern Discovery
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-div13-15
keywords: [data mining, association rules, classification, clustering, sequential patterns, anomaly detection, graph mining, text mining, process mining, predictive modeling]
evidence_labels: [ESTABLISHED, EMERGING, CONTESTED]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/13_DATA_SCIENCE_KNOWLEDGE_DISCOVERY/CH064_DATA_MINING.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Data Mining and Pattern Discovery

## Abstract

Data mining is the algorithmic core of knowledge discovery: the automated search for patterns, rules, clusters, anomalies, and predictive models hidden in large datasets. This chapter surveys the principal mining families — association rule mining, classification, clustering, sequential and temporal pattern mining, anomaly/outlier detection, graph mining, text mining, and process mining — giving formal definitions, canonical algorithms, and evaluation metrics for each. It situates classical data mining (the KDD process, Apriori, k-means) alongside modern deep-learning approaches, and stresses the statistical pitfalls that define the field: multiple comparisons, overfitting on mined patterns, the difference between predictive association and causal explanation, and the reproducibility crisis in pattern claims. The chapter concludes with deployment considerations and open problems, connecting forward to EDA/visualization (Chapter 65) and to the information-theoretic foundations of compression and model selection in Chapters 67–69.

## Keywords

data mining, association rules, classification, clustering, sequential patterns, anomaly detection, graph mining, text mining, process mining, KDD, predictive modeling

## 1. The KDD Process

Knowledge Discovery in Databases (KDD) formalizes the cycle: selection → preprocessing → transformation → data mining → interpretation/evaluation [ESTABLISHED — Fayyad et al. 1996]. Modern data science merges KDD with ML pipelines, but the conceptual loop — hypothesize, mine, validate, interpret — persists. Chapter 65 covers the exploratory and interpretive stages; this chapter covers the algorithmic search itself.

## 2. Association Rule Mining

### 2.1 Formalism

Given transaction database $\mathcal{D}$ of itemsets over items $I$, an association rule $X \Rightarrow Y$ ($X, Y \subseteq I$, $X \cap Y = \emptyset$) has:

- **Support**: $\text{supp}(X \Rightarrow Y) = P(X \cup Y) = \frac{|\{t \in \mathcal{D} : X \cup Y \subseteq t\}|}{|\mathcal{D}|}$
- **Confidence**: $\text{conf}(X \Rightarrow Y) = P(Y \mid X) = \frac{\text{supp}(X \cup Y)}{\text{supp}(X)}$
- **Lift**: $\frac{\text{conf}(X \Rightarrow Y)}{\text{supp}(Y)}$ — measures deviation from independence; lift > 1 indicates positive association.

### 2.2 Algorithms

- **Apriori** (1994): candidate generation + pruning via the anti-monotonicity property: if $X$ is infrequent, all supersets are infrequent. Generates $C_{k+1}$ from frequent $k$-itemsets $L_k$.
- **FP-Growth**: compresses transactions into a Frequent Pattern tree, mines without candidate generation — often orders of magnitude faster on dense data.
- **Eclat**: vertical representation using tidset intersections.
- **Closed/maximal itemset mining**: report only boundary patterns to reduce output redundancy.

**Limitations**: exponential search space; minimum-support thresholds trade recall for tractability; confidence is not a causal or probabilistic guarantee — association $\neq$ implication [ESTABLISHED]. Applications: market-basket analysis, recommendation, bioinformatics (gene co-expression), intrusion detection.

## 3. Classification

Supervised learning's oldest mining family [ESTABLISHED]: given labeled examples $(x_i, y_i)$, learn $f: \mathcal{X} \to \mathcal{Y}$.

### 3.1 Algorithm families

- **Decision trees / rule learners**: ID3, C4.5, CART; criteria — information gain $IG(S, A) = H(S) - \sum_v \frac{|S_v|}{|S|}H(S_v)$, Gini impurity $G = 1 - \sum_k p_k^2$. Interpretable but high variance; ensembles (RF, GBM) dominate accuracy.
- **Probabilistic**: Naive Bayes ($P(y \mid x) \propto P(y)\prod_j P(x_j \mid y)$ — the conditional-independence assumption), Bayesian networks, logistic regression.
- **Instance-based**: k-NN — classify by majority of $k$ nearest neighbors under chosen distance.
- **Kernel/large-margin**: SVM — maximize margin $\frac{2}{\|w\|}$ subject to constraints; kernel trick handles nonlinearity.
- **Neural/deep**: MLPs, CNNs, transformers — see Division 05.

### 3.2 Evaluation

Accuracy is misleading under imbalance. Standard metrics [ESTABLISHED]: precision $= TP/(TP+FP)$, recall $= TP/(TP+FN)$, F1 $= 2PR/(P+R)$, ROC-AUC, PR-AUC (preferred under heavy imbalance), log-loss/Brier score for probabilistic calibration. Cross-validation estimates generalization; stratified splits preserve class ratios. Multiple-comparison pitfalls: evaluating many models/configurations on the same test set inflates apparent performance — held-out or nested validation is required [ESTABLISHED].

## 4. Clustering

Unsupervised partition of data into groups maximizing intra-cluster similarity and inter-cluster separation [ESTABLISHED].

### 4.1 Partitional and hierarchical

- **k-means**: minimize $\sum_i \sum_{x \in C_i} \|x - \mu_i\|^2$; Lloyd's algorithm alternates assignment/update; sensitive to initialization (k-means++) and assumes spherical, equal-variance clusters.
- **k-medoids/PAM**: robust to outliers using actual data points as centers.
- **Hierarchical**: agglomerative (single/complete/average linkage) or divisive; produces dendrograms enabling multi-scale structure.
- **DBSCAN**: density-based; discovers arbitrary shapes and noise without specifying $k$; needs eps/minPts tuning.
- **Spectral clustering**: graph Laplacian eigenvectors; handles non-convex clusters.
- **Gaussian mixtures / EM**: soft probabilistic clustering; model selection via BIC.

**Choosing k and validating clusters** remain unsolved in general — cluster validity indices (silhouette, Davies–Bouldin, Calinski–Harabasz) are heuristics, not guarantees; domain interpretation is essential [ESTABLISHED]. High-dimensional clustering suffers from distance concentration (Chapter 61 §2.3).

### 4.2 Modern clustering

Deep clustering (DEC, contrastive clustering), subspace and projected clustering, and clustering with fairness constraints are active research areas [EMERGING]. Foundation-model embeddings have made semantic clustering practical for text and images [EMERGING].

## 5. Sequential, Temporal, and Stream Pattern Mining

- **Sequential pattern mining**: generalizes itemsets to ordered sequences; PrefixSpan, GSP; SPADE uses vertical formats. Applications: click-paths, genomics, fraud sequences.
- **Time-series motif and discord discovery**: recurring shapes vs anomalies.
- **Change-point detection**: CUSUM, Bayesian online changepoint detection — identifies regime shifts in streams.
- **Stream mining**: single-pass algorithms (Count-Min sketch, reservoir sampling, VFDT decision trees) handle unbounded data under memory constraints [ESTABLISHED].

Formal anchors: the Apriori property extends to sequences via prefix-closure; stream algorithms trade exactness for bounded memory using probabilistic sketches with guaranteed error bounds [ESTABLISHED].

## 6. Anomaly and Outlier Detection

Anomalies are patterns deviating from expected behavior — often the most valuable findings (fraud, faults, attacks) [ESTABLISHED]. Families:

- **Statistical**: z-scores, Grubbs' test, extreme value theory.
- **Proximity**: k-NN distance, LOF (local outlier factor — compares local density to neighbors'), isolation forests (anomalies isolate in fewer random splits; path length is the score).
- **Model-based**: autoencoders (high reconstruction error), one-class SVM, Gaussian mixtures.
- **Domain-specific**: spectral methods for graphs, matrix profiles (STUMPY) for time series.

**The fundamental problem**: anomalies are rare, labels scarce, and "anomaly" is often context-dependent — a transaction that is anomalous globally may be normal for a specific user segment [ESTABLISHED]. Evaluation without labels relies on precision-at-investigation-rate and analyst feedback loops [ESTABLISHED].

## 7. Graph Mining

Graphs encode entities and relations; graph mining tasks include:

- **Community detection**: modularity maximization (Louvain), label propagation, spectral methods.
- **Centrality and influence**: PageRank $PR(v) = \frac{1-d}{N} + d\sum_{u \to v} \frac{PR(u)}{L(u)}$ (damping $d \approx 0.85$), betweenness, eigenvector centrality.
- **Link prediction**: common neighbors, Adamic–Adar, matrix factorization, GNNs.
- **Subgraph isomorphism and frequent subgraph mining**: gSpan, gRay.
- **Graph neural networks**: message passing $h_v^{(k)} = \text{AGG}(\{h_u^{(k-1)} : u \in \mathcal{N}(v)\})$ — see Division 05.

Scalability remains the central challenge: exact algorithms are exponential; approximation and sampling are standard [ESTABLISHED].

## 8. Text Mining and Web Mining

- **Text**: TF-IDF vectors, topic models (LDA), sentiment analysis, entity/relation extraction, text classification — foundations in Chapter 64's downstream and Division 07.
- **Web mining**: structure mining (link analysis, PageRank), content mining (classification, clustering of pages), usage mining (clickstream patterns) [ESTABLISHED].
- **Process mining**: discovers process models from event logs — alpha miner, inductive miner — bridging data mining and business process management [ESTABLISHED].

## 9. Predictive Modeling as Mining

Regression and forecasting are often grouped with mining: ARIMA-family models, exponential smoothing, gradient-boosted trees for tabular prediction, and deep sequence models (LSTMs, transformers) for time series [ESTABLISHED]. Forecast evaluation uses proper scoring rules — mean squared error, mean absolute error, and probabilistic scores (CRPS) — with strict temporal validation to avoid leakage [ESTABLISHED].

## 10. Pitfalls and Statistical Discipline

- **Data dredging**: with enough patterns tested, spurious "discoveries" are guaranteed — multiple-testing correction (Bonferroni, FDR/Benjamini–Hochberg) or pre-registration is required for credible claims [ESTABLISHED].
- **Overfitting patterns**: mined rules/clusters may not replicate; holdout validation is essential.
- **Association vs causation**: mining finds correlations; causal claims require design or causal inference methods (Chapter 65).
- **Selection bias in mined data**: the database itself is a sample of some process; representativeness is not guaranteed.
- **Reproducibility**: mined-pattern claims have notoriously poor replication; open data and code are the remedy [ESTABLISHED].

## 11. Open Problems

- **Automated pattern discovery at semantic scale**: foundation models blur the boundary between pattern and meaning; evaluation frameworks lag [EMERGING].
- **Interpretable pattern discovery**: the most useful patterns are often the least compressible; the MDL framework (Chapter 69) provides a principled trade-off.
- **Causal pattern mining**: integrating causal discovery with pattern search is an active frontier [EMERGING].
- **Privacy-preserving mining**: federated and differentially private mining remain immature for complex patterns [EMERGING].

## 12. Worked Examples: Mining with Numbers

### 12.1 Association rules, computed by hand

A mini market-basket dataset of 10 transactions over items {bread, milk, eggs, butter, jam} [ESTABLISHED]:

```
T1: {bread, milk, eggs}     T6: {bread, butter}
T2: {bread, milk, butter}   T7: {milk, eggs, jam}
T3: {bread, eggs}           T8: {bread, milk, eggs, butter}
T4: {milk, jam}             T9: {eggs, butter}
T5: {bread, milk}           T10:{bread, milk, jam}
```

For rule `milk ⇒ bread`: support(milk) = 6/10 = 0.6 (T1,T2,T4,T5,T7,T8,T10 — recount: milk appears in T1,T2,T4,T5,T7,T8,T10 = 7; support = 0.7). Let me recount carefully: milk ∈ T1,T2,T4,T5,T7,T8,T10 → 7 transactions. bread ∈ T1,T2,T3,T5,T6,T8,T10 → 7. Both ∈ T1,T2,T5,T8,T10 → 5. So supp(milk⇒bread) = 0.5, conf = 0.5/0.7 ≈ 0.714, supp(bread) = 0.7, lift = 0.714/0.7 ≈ 1.02 — barely above independence. The rule is frequent and fairly confident but carries almost no *information*: lift ≈ 1 means buying milk tells you almost nothing about bread beyond base rates.

Contrast `eggs ⇒ butter`: eggs ∈ T1,T3,T7,T8,T9 → 5; both ∈ T8,T9 → 2; supp = 0.2, conf = 0.4; butter ∈ T2,T6,T8,T9 → 4, supp = 0.4; lift = 0.4/0.4 = 1.0 — exactly independence. And `bread+milk ⇒ eggs`: supp(bread∧milk) = 0.5 (T1,T2,T5,T8,T10 → 5/10), supp(all three) = T1,T8 → 0.2, conf = 0.4, supp(eggs) = 0.5, lift = 0.8 — *negative* association: baskets with bread+milk are less likely to have eggs than chance. This illustrates §2.2's warning: confidence alone misleads; lift reveals whether the rule carries signal [ESTABLISHED].

### 12.2 k-means trace on a tiny dataset

Six 2-D points: A(1,1), B(1,2), C(2,1), D(8,8), E(9,8), F(8,9); k=2, initial centroids μ₁=(1,1), μ₂=(8,8) [ESTABLISHED]:

- **Assignment**: A,B,C → cluster 1 (distances to μ₁: 0,1,1 vs to μ₂: ~9.9,9.2,9.2); D,E,F → cluster 2.
- **Update**: μ₁ = ((1+1+2)/3, (1+2+1)/3) = (1.33, 1.33); μ₂ = ((8+9+8)/3, (8+8+9)/3) = (8.33, 8.33).
- **Reassignment**: stable — algorithm converged in one iteration.

The trace reveals k-means' assumptions (§4.1): it found the *obvious* two-cluster structure because the data were generated that way; with k=3 it would split arbitrarily; with overlapping clusters it would produce Voronoi partitions regardless of true structure. Within-cluster sum of squares (WCSS) decreases monotonically but has no natural "elbow" guarantee — choosing k remains the open problem noted in §4.1 [ESTABLISHED].

### 12.3 Isolation forest intuition

For anomaly detection (§6), isolation forests exploit a counterintuitive property: anomalies are *easier to isolate* than normal points. Randomly partition the feature space with axis-aligned splits; the number of splits needed to isolate a point (path length) is the anomaly score — anomalies isolate in few splits, normal points require many [ESTABLISHED]. A transaction that is unusual in *any single dimension* (impossible: $50{,}000 charge at 3 AM) isolates quickly; a normal transaction requires isolating along multiple dimensions jointly. This handles high dimensions and mixed data types naturally, requires no labeled anomalies, and is fast — which is why it displaced statistical distance methods in production fraud systems [ESTABLISHED]. Its weakness is the flip side: anomalies that are only unusual *jointly* (normal values, impossible combination) may not isolate quickly — the "contextual anomaly" problem (§6) that motivates sequential and graph-based detectors.

### 12.4 The multiple-comparisons trap, demonstrated

Test 20 independent coin-flip hypotheses at α = 0.05: expected false positives = 1 even if all nulls are true. With 1,000 mined patterns tested (§10), dozens of spurious "discoveries" are guaranteed — this is why lift thresholds alone don't validate rules: a rule with lift 1.5 on 1M transactions can be statistically significant yet practically meaningless, and with enough rules tested, some will show lift 2.0 by chance [ESTABLISHED]. Remedies: Bonferroni correction ($\alpha' = 0.05/1000 = 5 \times 10^{-5}$ — very conservative), Benjamini–Hochberg FDR control (less conservative, controls expected fraction of false discoveries), pre-registration of hypotheses, and — most importantly — *out-of-sample replication*: a pattern that doesn't replicate on held-out data was noise, regardless of its in-sample statistics [ESTABLISHED].

### 12.5 Classification under imbalance: metric choice matters

Fraud detection: 0.1% positive rate — 99.9% of transactions are legitimate. A classifier predicting "all legitimate" achieves 99.9% accuracy while detecting zero fraud [ESTABLISHED]. The metric landscape (§3.2) exists precisely for this: precision = TP/(TP+FP) measures "of flagged transactions, how many are fraud" (analyst workload); recall = TP/(TP+FN) measures "of actual fraud, how much we catch" (loss prevented); PR-AUC is preferred over ROC-AUC under heavy imbalance because ROC's false-positive axis is dominated by the huge negative class [ESTABLISHED]. The F1 score balances them but treats both equally — in fraud, recall (catching fraud) may be worth 10× precision (analyst time) → use weighted F-measure or cost-sensitive thresholds tuned to business costs [ESTABLISHED]. This is why §3.2 insists "accuracy is misleading under imbalance" — and why threshold selection is a business decision, not a statistical one [ESTABLISHED].

### 12.6 Process mining trace

A hospital's patient-flow process: events logged as (patient_id, activity, timestamp) — registration → triage → consult → test → discharge. The alpha miner (§8) discovers a Petri-net-like process model: registration precedes triage, triage precedes consult, but test and consult may parallelize [ESTABLISHED]. Deviations reveal problems: patients who skip triage (protocol violations), loops (readmission cycles), and bottlenecks (long waits at specific activities). Process mining (§8) thus turns event logs into *process intelligence* — not just "what happened" but "where the process deviates from intended flow." The formal foundation: event logs are multiset projections of process executions; discovery algorithms reconstruct the underlying process model as a workflow net, and conformance checking measures how well actual traces fit the model [ESTABLISHED]. This is data mining applied to *behavioral* data — the sequences of actions, not the static attributes — connecting to sequential pattern mining (§5) but with explicit process semantics [ESTABLISHED].

### 12.7 Graph mining at scale

Social network analysis illustrates §7's scalability challenge: a platform with 100M users and 1B edges cannot run exact community detection — Louvain is near-linear but approximate; spectral methods need eigendecomposition of the Laplacian (infeasible at this scale) [ESTABLISHED]. Practical pipeline: sample or partition the graph (e.g., by geography or community seeds), run Louvain per partition, merge overlapping communities; or use label propagation (near-linear, no quality guarantee) for approximate communities [ESTABLISHED]. Link prediction (§7) faces the same scale issue: scoring all $O(n^2)$ pairs is impossible; candidate generation via common-neighbor blocking reduces to tractable sets, then classifiers score candidates — the same blocking-then-classify pattern as entity resolution (CH063 §4.1) [ESTABLISHED]. The unifying theme: exact algorithms don't scale; approximation with bounded error is the engineering answer — but the error bounds are often unknown, making validation essential [ESTABLISHED].

### 12.8 The reproducibility audit

A published data-mining result claims "customers who buy X also buy Y with 80% confidence." Audit (§10): (a) was the dataset representative? (b) was the threshold (min support/confidence) chosen before or after seeing results? (c) does the pattern replicate on a held-out time period? (d) is lift > 1 (not just confidence)? (e) is the sample size sufficient for the claimed effect? Most published patterns fail at least one check — the "80% confidence" may be an artifact of low support (a rule covering 3 transactions can have high confidence by chance) or temporal drift (the pattern existed last year, not now) [ESTABLISHED]. This is why §10 calls mined patterns "hypotheses, not findings" — the audit checklist is the operationalization of that epistemic stance [ESTABLISHED].

## 13. Conclusion / Synthesis

Data mining is hypothesis search at scale: association rules quantify co-occurrence, classifiers learn decision boundaries, clusterers reveal structure, detectors flag the unusual, and graph/text/process miners extract relational patterns. Its mathematical foundations — support/confidence, information gain, density estimation, centrality — are classical; its modern incarnation runs on deep embeddings and massive compute. The discipline's enduring lesson is epistemic humility: patterns found by exhaustive search are hypotheses, not findings, until validated out of sample and, for causal claims, by design.

## Cross-References

- Chapter 61 (Data Foundations; AIIS-13-061) — data structures mined here.
- Chapter 63 (Data Preparation; AIIS-13-063) — upstream cleaning; leakage issues for §10.
- Chapter 65 (EDA, Visualization, Specialized Domains; AIIS-13-065) — human-in-the-loop interpretation of mined patterns; causal inference complement.
- Chapter 69 (Algorithmic Information Theory; AIIS-14-069) — MDL as formal basis for "interesting" pattern compression.
- Chapter 64's downstream consumers in Division 16 (Information Retrieval) — search as applied pattern matching.

## References / Further Reading

- Agrawal, R., & Srikant, R. (1994). "Fast Algorithms for Mining Association Rules." *VLDB*.
- Han, J., Kamber, M., & Pei, J. (2011). *Data Mining: Concepts and Techniques*, 3rd ed. Morgan Kaufmann.
- Fayyad, U., et al. (1996). "From Data Mining to Knowledge Discovery in Databases." *AI Magazine*, 17(3).
- Ester, M., et al. (1996). "A Density-Based Algorithm for Discovering Clusters (DBSCAN)." *KDD*.
- Liu, F. T., et al. (2008). "Isolation Forest." *ICDM*.
- Page, L., et al. (1999). "The PageRank Citation Ranking." Stanford InfoLab.
- Benjamini, Y., & Hochberg, Y. (1995). "Controlling the False Discovery Rate." *JRSS-B*, 57(1), 289–300.
- van der Maaten, L., & Hinton, G. (2008). "Visualizing Data using t-SNE." *JMLR*, 9, 2579–2605.

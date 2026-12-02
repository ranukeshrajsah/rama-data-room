---
domain_id: AIIS-26-136
title: Algorithms Catalog — Canonical Algorithms Across AIIS Divisions
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-refcollections
keywords: [algorithms catalog, search algorithms, machine learning algorithms, optimization algorithms, information retrieval algorithms, complexity analysis]
evidence_labels: [ESTABLISHED, EMERGING, HISTORICAL]
corpus_id: ai_information_sciences
corpus_path: complete_fields/ai_information_sciences_full/26_REFERENCE_COLLECTIONS/CH136_ALGORITHMS_CATALOG.md
document_type: chapter
last_reviewed: 2026-11-29
---

# Algorithms Catalog — Canonical Algorithms Across AIIS Divisions

## Abstract

This chapter is a structured reference catalog of canonical algorithms that recur throughout the AIIS corpus. Each entry records the algorithm's name, entity type (Algorithm), primary division, a concise statement of the problem it solves and its mechanism, its asymptotic complexity where well established, and its evidence status. The catalog is organized by function — search and planning, classical machine learning, deep-learning and optimization, NLP/IR, graph and probabilistic methods, and information-science algorithms — rather than by division, since the same algorithms (e.g., k-means, PageRank, gradient descent) appear across multiple divisions with different emphases. Entries are real, widely documented algorithms with verifiable primary sources; no synthetic or fabricated entries are included. Status labels distinguish established, mature algorithms from historical methods retained for lineage and from emerging variants whose status is unsettled. The catalog is selective rather than exhaustive: it covers the algorithms most frequently cited across Chapters 16–150 of the corpus and serves as an index for readers navigating the corpus's algorithmic content.

## Keywords

algorithms, search, A*, gradient descent, backpropagation, PageRank, k-means, SVM, random forest, BM25, hidden Markov models, catalog

## 1. Purpose, Schema and Reading Conventions

The corpus specification (Section 7 entity types) defines `Algorithm` as a first-class entity. This catalog records each algorithm in a fixed schema: **Name**, **Type**, **Division(s)**, **Problem solved**, **Mechanism in brief**, **Complexity** (where established), and **Status**. Status values are `[ESTABLISHED]` (mature, widely taught, empirically validated), `[HISTORICAL]` (superseded but retained for lineage), `[EMERGING]` (recent variant with unsettled standing), or `[CONTESTED]` (disputed claims about its status or guarantees).

Entries are drawn only from real, verifiable sources — foundational papers, standard textbooks and official documentation. Where complexity bounds are stated they refer to standard analyses (e.g., Cormen et al. for graph algorithms; Shalev-Shwartz & Ben-David for learning theory) and are marked as established. Approximate or average-case bounds are flagged. The catalog intentionally omits trivial primitives (sorting variants, basic data structures) and one-off research artifacts; inclusion implies recurrence across the corpus or canonical status in its subfield.

## 2. Search and Planning Algorithms

**Breadth-First Search (BFS)** — Algorithm; Division 03 (search) and 10 (agents). Explores a state space level by level using a FIFO queue; complete for finite branching, optimal for unit costs, time O(b^d), memory O(b^d) where b is branching factor and d solution depth [ESTABLISHED]. Origin: Moore (1959). Status: [ESTABLISHED].

**Depth-First Search (DFS)** — Algorithm; Division 03. Explores a branch to exhaustion before backtracking using a LIFO stack; memory O(bm), time O(b^m); not optimal without iterative deepening [ESTABLISHED]. Status: [ESTABLISHED].

**Uniform-Cost Search (UCS / Dijkstra search)** — Algorithm; Division 03. Expands nodes in order of path cost g(n); optimal for non-negative costs, O(b^{1+⌊C*/ε⌋}) in the worst case; the search counterpart of Dijkstra's shortest-path algorithm (Dijkstra, 1959) [ESTABLISHED]. Status: [ESTABLISHED].

**A* Search** — Algorithm; Division 03. UCS guided by an admissible heuristic h(n): f(n) = g(n) + h(n); optimal with admissible heuristics and tree search, and with consistent heuristics under graph search; the dominant optimal heuristic-search algorithm [ESTABLISHED]. Origin: Hart, Nilsson & Raphael (1968). Status: [ESTABLISHED].

**IDA* (Iterative Deepening A*)** — Algorithm; Division 03. Depth-first search with a cost bound raised iteratively; memory O(d) with near-optimal time overhead; standard for large state spaces [ESTABLISHED]. Origin: Korf (1985). Status: [ESTABLISHED].

**Greedy Best-First Search** — Algorithm; Division 03. Expands by lowest h(n) alone; incomplete and suboptimal but often efficient in practice [ESTABLISHED]. Status: [ESTABLISHED].

**Minimax with Alpha-Beta Pruning** — Algorithm; Division 03. Two-player zero-sum game-tree search; alpha-beta reduces the effective branching factor from b to approximately √b, enabling deep search in chess engines [ESTABLISHED]. Status: [ESTABLISHED].

**Monte Carlo Tree Search (MCTS)** — Algorithm; Division 03/10. Iterative selection–expansion–simulation–backpropagation balancing exploration and exploitation via UCB1; enabled AlphaGo and general game playing [ESTABLISHED]. Origin: Browne et al. survey (2012); Kocsis & Szepesvári (2006). Status: [ESTABLISHED].

**Backtracking Search / Constraint Propagation (AC-3, arc consistency)** — Algorithm family; Division 03. Systematic CSP search with constraint propagation; AC-3 (Mackworth, 1977) enforces arc consistency in O(ed^3) for domain size d; WalkSAT and Survey Propagation solve SAT-like problems near phase transitions [ESTABLISHED]. Status: [ESTABLISHED].

**STRIPS-style Planning / Partial-Order Planning** — Algorithm family; Division 03. Classical planning operators (preconditions/add/delete effects) solved by state-space search or plan-space refinement; HTN and temporal planners extend the framework [ESTABLISHED]. Origin: Fikes & Nilsson (1971). Status: [ESTABLISHED].

## 3. Classical Machine Learning Algorithms

**Linear Regression / Ordinary Least Squares** — Algorithm; Division 04. Minimizes squared residuals; closed-form solution via normal equations, O(np² + p³) with n samples, p features; the baseline for regression [ESTABLISHED]. Status: [ESTABLISHED].

**Logistic Regression** — Algorithm; Division 04. Binary/multiclass classification via softmax/ sigmoid of a linear score; trained by maximum likelihood with convex optimization; outputs calibrated probabilities [ESTABLISHED]. Status: [ESTABLISHED].

**k-Nearest Neighbors (kNN)** — Algorithm; Division 04. Lazy instance-based classifier/regressor; prediction by majority or average of k nearest neighbors under a distance metric; kd-trees and ball trees reduce query cost [ESTABLISHED]. Status: [ESTABLISHED].

**Naive Bayes** — Algorithm; Division 04. Probabilistic classifier assuming conditional feature independence given the class; variants Gaussian, multinomial, Bernoulli; remarkably effective on text [ESTABLISHED]. Status: [ESTABLISHED].

**Support Vector Machine (SVM) / SMO** — Algorithm; Division 04. Maximum-margin classifier; kernel trick maps features to high-dimensional spaces implicitly; Sequential Minimal Optimization (Platt, 1998) trains in near-linear empirical time; SVR extends to regression [ESTABLISHED]. Status: [ESTABLISHED].

**Decision Trees (CART, ID3, C4.5)** — Algorithm family; Division 04. Recursive partitioning by impurity-reduction criteria (Gini, entropy gain); O(n log n) per level; prone to overfitting without pruning [ESTABLISHED]. Origins: Quinlan (ID3, C4.5), Breiman et al. (CART, 1984). Status: [ESTABLISHED].

**Random Forest** — Algorithm; Division 04. Bagged ensemble of randomized decision trees; O(T·n log n) training with T trees; reduces variance while retaining interpretability via feature importance [ESTABLISHED]. Origin: Breiman (2001). Status: [ESTABLISHED].

**Gradient Boosting (AdaBoost, GBM, XGBoost, LightGBM, CatBoost)** — Algorithm family; Division 04. Sequential additive fitting of weak learners to residuals/gradients; XGBoost (Chen & Guestrin, 2016) added regularization and second-order information; LightGBM and CatBoost optimize histogram/split strategies; dominant tabular-data methods [ESTABLISHED]. Origins: Freund & Schapire (1997); Friedman (2001). Status: [ESTABLISHED].

**k-Means** — Algorithm; Division 04/13. Lloyd's algorithm for k-cluster partition minimizing within-cluster sum of squares; converges to local optimum, O(nkd·i) for i iterations; sensitive to initialization (k-means++ mitigates) [ESTABLISHED]. Origins: MacQueen (1967); Lloyd (1982). Status: [ESTABLISHED].

**Expectation-Maximization (EM)** — Algorithm; Division 04. Iterative maximum-likelihood for latent-variable models (GMMs, HMMs); monotone likelihood ascent to local optima; O(n·k·d) per iteration for GMMs [ESTABLISHED]. Origin: Dempster, Laird & Rubin (1977). Status: [ESTABLISHED].

**DBSCAN / HDBSCAN** — Algorithm family; Division 04/13. Density-based clustering finding arbitrarily shaped clusters and noise; O(n log n) with spatial indexes; HDBSCAN adds hierarchical stability selection [ESTABLISHED]. Origin: Ester et al. (1996). Status: [ESTABLISHED].

**Principal Component Analysis / SVD** — Algorithm; Division 04/02. Dimensionality reduction via eigendecomposition of covariance or truncated SVD; O(nd²) dense; underpins latent semantic analysis and recommender systems [ESTABLISHED]. Status: [ESTABLISHED].

**Apriori / FP-Growth** — Algorithm family; Division 04/13. Association-rule mining with the anti-monotonicity property pruning candidate itemsets; Apriori (Agrawal & Srikant, 1994) suffers candidate explosion; FP-Growth (Han et al., 2000) uses prefix trees [ESTABLISHED]. Status: [ESTABLISHED].

**PageRank** — Algorithm; Division 16/09. Iterative eigenvector-style computation of stationary distribution over a directed graph via random-walk power iteration; O(E) per iteration, typically <100 iterations; the canonical graph ranking algorithm [ESTABLISHED]. Origin: Brin & Page (1998). Status: [ESTABLISHED].

**Hidden Markov Model Forward–Backward / Viterbi** — Algorithm; Division 04/07. Dynamic programming for HMM inference: forward-backward computes posteriors in O(T·S²), Viterbi finds the best state path in O(T·S²) for T observations, S states [ESTABLISHED]. Origin: Baum et al. (1970). Status: [ESTABLISHED].

## 4. Deep Learning and Optimization Algorithms

**Stochastic Gradient Descent (SGD) and Variants** — Algorithm family; Division 04/05/20. Iterative parameter update θ ← θ − η∇L; variants include momentum (Polyak, 1964), Nesterov accelerated gradient, AdaGrad, RMSProp and Adam (Kingma & Ba, 2015), which adapt per-parameter learning rates via moment estimates; Adam is the default optimizer for most deep learning [ESTABLISHED]. Status: [ESTABLISHED].

**Backpropagation** — Algorithm; Division 05. Reverse-mode automatic differentiation through a computation graph computing ∂L/∂θ in time proportional to the forward pass (roughly 2× forward cost); the enabling algorithm of modern neural networks [ESTABLISHED]. Popularized by Rumelhart, Hinton & Williams (1986); the underlying mathematics (reverse-mode AD) predates it substantially [HISTORICAL note]. Status: [ESTABLISHED].

**Mini-batch / Distributed Training Schedules** — Algorithm family; Division 20. Data-parallel and model-parallel training with synchronous/asynchronous gradient aggregation (AllReduce, parameter servers); LAMB, LARS and Adafactor adapt optimizers to large-batch regimes; complexity dominated by communication [ESTABLISHED]. Status: [ESTABLISHED].

**Dropout / Stochastic Depth** — Algorithm; Division 05. Random unit or path deactivation during training as regularization; inverted scaling at inference preserves expectations [ESTABLISHED]. Origin: Srivastava et al. (2014). Status: [ESTABLISHED].

**Batch/Layer/Group Normalization** — Algorithm family; Division 05. Activation normalization stabilizing deep-network training; BatchNorm (Ioffe & Szegedy, 2015), LayerNorm (Ba et al., 2016, standard in transformers), GroupNorm (Wu & He, 2018) [ESTABLISHED]. Status: [ESTABLISHED].

**Attention Mechanism** — Algorithm/Architecture primitive; Division 05/07. Scaled dot-product self-attention (Vaswani et al., 2017) computing softmax(QKᵀ/√d)V in O(n²d) time and O(n²) memory for sequence length n; multi-head attention extends this; variants include linear, sparse and sliding-window attention [EMERGING for variants]. Status: [ESTABLISHED] for standard attention.

**Beam Search / Sampling Decoders** — Algorithm family; Division 07/06. N-best sequence decoding via beam width k; ancestral, top-k, top-p (nucleus) and temperature sampling trade diversity vs quality; greedy decoding is the k=1 special case [ESTABLISHED]. Status: [ESTABLISHED].

**Simulated Annealing** — Algorithm; Division 12. Metropolis-Hastings-style stochastic local search with a temperature schedule accepting worsening moves with probability exp(−ΔE/T); escapes local optima [ESTABLISHED]. Origin: Kirkpatrick et al. (1983). Status: [ESTABLISHED].

**Genetic Algorithms / Evolution Strategies** — Algorithm family; Division 12. Population-based search using selection, crossover and mutation; CMA-ES (Hansen & Ostermeier, 2001) adapts the covariance matrix for continuous optimization and is a strong black-box baseline [ESTABLISHED]. Status: [ESTABLISHED].

**Particle Swarm Optimization / Ant Colony Optimization** — Algorithm family; Division 12. Swarm metaheuristics: PSO updates particles toward personal and global bests; ACO deposits pheromones on good paths (Dorigo, 1992) [ESTABLISHED]. Status: [ESTABLISHED].

**Bayesian Optimization** — Algorithm family; Division 12/04. Surrogate-model (typically Gaussian process) guided search of expensive black-box functions using acquisition functions (EI, UCB); standard for hyperparameter optimization and experimental design [ESTABLISHED]. Origin: Mockus et al.; modern form Jones, Schonlau & Welch (1998). Status: [ESTABLISHED].

**K-Means++ / Spectral Clustering** — Algorithm family; Division 04/13. k-means++ (Arthur & Vassilvitskii, 2007) gives O(log k)-approximation guarantees for seeding; spectral clustering partitions graphs via eigenvectors of the Laplacian [ESTABLISHED]. Status: [ESTABLISHED].

## 5. NLP, IR and Information Algorithms

**TF-IDF / Vector Space Model** — Algorithm family; Division 16. Term weighting by frequency × inverse document frequency; cosine similarity over sparse term vectors; the classical retrieval baseline [ESTABLISHED]. Status: [ESTABLISHED].

**BM25** — Algorithm; Division 16. Probabilistic retrieval function with term-frequency saturation and document-length normalization; the dominant lexical ranking function in production search [ESTABLISHED]. Origin: Robertson & Zaragoza (2009 survey). Status: [ESTABLISHED].

**Inverted Index Construction / Query Processing** — Algorithm; Division 16/17. Maps terms to postings lists with positional, impact and compression encodings (e.g., PForDelta, SIMD-BP128); enables sub-linear retrieval over billions of documents [ESTABLISHED]. Status: [ESTABLISHED].

**BPE / SentencePiece / WordPiece Tokenization** — Algorithm family; Division 07. Subword segmentation learned by iteratively merging frequent symbol pairs (Sennrich et al., 2016) or unigram language-model pruning (Kudo, 2018); balances vocabulary size against sequence length [ESTABLISHED]. Status: [ESTABLISHED].

**TF-IDF Vectorizers / BM25 Rankers in Neural Pipelines** — Algorithm; Division 16. Hybrid lexical-neural retrieval combining sparse and dense signals via reciprocal rank fusion (Cormack, Clarke & Buettcher, 2009) or learned interpolation [EMERGING as hybrid practice]. Status: [ESTABLISHED] for components.

**Crawler / Page Deduplication Algorithms** — Algorithm family; Division 16/17. Frontier scheduling (priority, politeness-aware), near-duplicate detection via SimHash (Charikar, 2002) and content-defined chunking (Rabin fingerprinting); foundational to web-scale corpora [ESTABLISHED]. Status: [ESTABLISHED].

## 6. Graph, Probabilistic and Specialized Algorithms

**Dijkstra / Bellman-Ford / Floyd-Warshall / A*** — Algorithm family; Division 02/17. Shortest-path algorithms with complexities O((V+E)log V), O(VE), O(V³), and heuristic-guided search respectively; underpin routing, planning and graph analytics [ESTABLISHED]. Origins: Dijkstra (1959), Bellman (1958), Floyd & Warshall (1962). Status: [ESTABLISHED].

**Union-Find (Disjoint Set Union)** — Algorithm; Division 02/17. Near-constant amortized α(n) operations for connectivity and Kruskal's MST; foundational to graph and streaming algorithms [ESTABLISHED]. Status: [ESTABLISHED].

**Louvain / Label Propagation Community Detection** — Algorithm family; Division 13. Modularity-maximizing hierarchical community detection (Blondel et al., 2008); near-linear practical complexity; standard in network science [ESTABLISHED]. Status: [ESTABLISHED].

**Belief Propagation / Sum-Product** — Algorithm; Division 09. Message-passing inference on factor graphs; exact on trees, approximate on loopy graphs; underpins LDPC codes and probabilistic graphical models [ESTABLISHED]. Origin: Pearl (1982). Status: [ESTABLISHED].

**Gibbs Sampling / Metropolis-Hastings** — Algorithm family; Division 02/04. Markov chain Monte Carlo samplers for posterior estimation; Gibbs updates conditionals, MH proposes and accepts via acceptance ratios; convergence diagnostics (R̂, ESS) are required practice [ESTABLISHED]. Origins: Metropolis et al. (1953), Geman & Geman (1984). Status: [ESTABLISHED].

**Kalman Filter / Particle Filter** — Algorithm family; Division 11/23. Recursive Bayesian state estimation: Kalman filter is exact for linear-Gaussian systems O(n³) per step; particle filters approximate nonlinear/non-Gaussian posteriors via weighted samples [ESTABLISHED]. Origins: Kalman (1960), Gordon et al. (1993). Status: [ESTABLISHED].

**Q-Learning / SARSA / DQN / Policy Gradient** — Algorithm family; Division 04 (RL). Temporal-difference control and value-function approximation; DQN (Mnih et al., 2015) combined Q-learning with deep networks and experience replay; policy-gradient methods (REINFORCE, PPO) optimize policies directly [ESTABLISHED]. Status: [ESTABLISHED].

**AlphaZero-style Self-Play** — Algorithm; Division 03/04. Combined MCTS with neural-network policy/value evaluation trained by self-play reinforcement learning; generalized across chess, shogi and Go (Silver et al., 2017–2018) [ESTABLISHED]. Status: [ESTABLISHED].

**Louvain–Leiden / Infomap** — Algorithm family; Division 13. Community detection variants improving resolution and connectivity guarantees [EMERGING relative to Louvain]. Status: [ESTABLISHED] for Leiden (Traag, Waltman & van Eck, 2019).

**Sketching / Streaming Algorithms (Count-Min, HyperLogLog, AMS)** — Algorithm family; Division 13/17. Sublinear-memory frequency and cardinality estimation; standard in data engineering and streaming systems [ESTABLISHED]. Origins: Cormode & Muthukrishnan (2005). Status: [ESTABLISHED].

**Denoising Diffusion / Flow Matching Samplers** — Algorithm family; Division 06. Iterative denoising trained by score matching (Ho, Jain & Abbeel, 2020; Song & Ermon, 2019); DDIM accelerates sampling; flow matching (Lipman et al., 2023) learns continuous transport paths [EMERGING/ESTABLISHED]. Status: [EMERGING] for recent variants.

**LoRA / Parameter-Efficient Fine-Tuning** — Algorithm; Division 06/20. Low-rank adapter decomposition ΔW = BA reducing trainable parameters by orders of magnitude; standard practice for adapting large models [EMERGING→ESTABLISHED]. Origin: Hu et al. (2021). Status: [EMERGING].

**RAG Retrieval Pipeline (Hybrid Retrieval + Reranking)** — Algorithm family; Division 06/16. Embedding-based ANN retrieval (HNSW, IVF) fused with lexical search, followed by cross-encoder reranking; an algorithmic pipeline rather than a single algorithm [EMERGING as named pattern]. Status: [EMERGING].

## 7. Cross-Division Selection Guidance

No single algorithm dominates; selection depends on problem structure. For tabular supervised learning, gradient-boosted trees remain the empirical default [ESTABLISHED], while linear/logistic models serve as interpretable baselines (Chapter 21, AIIS-04-021 lineage). For text and multimodal tasks, transformer-based pretrained models dominate (Divisions 05–07); retrieval-augmented generation is the default architecture for grounded generation (Division 06). For sequential decision problems, RL methods span model-free (Q-learning, policy gradients) to model-based (MuZero-style); the choice trades sample efficiency against planning cost [ESTABLISHED]. For retrieval and ranking, BM25 + dense hybrid is the production standard [ESTABLISHED]. For graph problems, shortest-path and community-detection algorithms are mature; for probabilistic inference, exact methods (variable elimination) scale poorly and approximate methods (belief propagation, MCMC, variational) are the practical choice [ESTABLISHED].

## 8. Limitations, Failure Modes and Open Problems

Catalog entries record canonical algorithms, but three caveats apply corpus-wide. First, asymptotic complexity often hides constants that dominate practice — e.g., k-means' O(nkd) is cheap per iteration but convergence to poor local optima is the real failure mode [ESTABLISHED]. Second, many "algorithms" are actually families whose variants differ in guarantees (A* optimality requires admissibility; EM guarantees monotone ascent, not global optimum) [ESTABLISHED]. Third, emerging algorithms (LoRA-style PEFT, linear attention variants, diffusion samplers) are cataloged but their long-term status is unsettled [EMERGING]. Open problems include principled algorithm selection, complexity under distribution shift, and reproducibility of heuristic methods whose performance depends on unstated implementation details [CONTESTED where claims exceed evidence].

## Conclusion / Synthesis

The AIIS algorithmic landscape is a layered stack: classical search and optimization provide the formal foundations; classical ML supplies interpretable baselines and tabular-workhorse methods; deep learning dominates perception and language; retrieval, graph and probabilistic algorithms underpin information infrastructure; and emerging variants continuously test the boundary of what is established. This catalog provides the reference points — names, mechanisms, complexities and statuses — needed to navigate that stack across the corpus's twenty-four divisions.

## Cross-References

- Chapter 16 (Machine Learning Foundations and SLT; AIIS-04-016) — theoretical basis for learning-algorithm guarantees
- Chapter 17 (Supervised Learning Classical; AIIS-04-017) — detailed treatment of regression, trees, ensembles
- Chapter 21 (Classical ML Algorithms; AIIS-04-021) — algorithm-by-algorithm ML coverage
- Chapter 101 (AI Evaluation Foundations; AIIS-21-101) — how algorithms are benchmarked
- Chapter 136 catalog entries cross-reference Chapters 137 (Models), 138 (Architectures), 140 (Software)

## References / Further Reading

- Russell, S. & Norvig, P. (2021). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson. — canonical coverage of search, planning and agents.
- Cormen, T. H., Leiserson, C. E., Rivest, R. L. & Stein, C. (2022). *Introduction to Algorithms* (4th ed.). MIT Press. — graph and algorithmic complexity.
- Shalev-Shwartz, S. & Ben-David, S. (2014). *Understanding Machine Learning*. Cambridge University Press. — learning-theory foundations.
- Hastie, T., Tibshirani, R. & Friedman, J. (2009). *The Elements of Statistical Learning* (2nd ed.). Springer. — classical ML algorithms.
- Manning, C. D., Raghavan, P. & Schütze, H. (2008). *Introduction to Information Retrieval*. Cambridge University Press. — IR algorithms.
- Jurafsky, D. & Martin, J. H. (2024). *Speech and Language Processing* (3rd ed. draft). Stanford. — NLP algorithms and tokenization.
- Kingma, D. P. & Ba, J. (2015). "Adam: A Method for Stochastic Optimization." ICLR 2015.
- Vaswani, A. et al. (2017). "Attention Is All You Need." NeurIPS 2017.
- Chen, T. & Guestrin, C. (2016). "XGBoost: A Scalable Tree Boosting System." KDD 2016.

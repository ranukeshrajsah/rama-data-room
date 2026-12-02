---
domain_id: STAT-13-052
title: Network Statistics — Random Graphs, ERGM, and Stochastic Block Models
version: 1.0
status: draft
created: 2026-11-29
last_updated: 2026-11-29
author_agent: agent-stat-p13-15
keywords: [network statistics, random graph, ERGM, stochastic block model, degree distribution, centrality, community detection, latent space model, graphon, network dependence]
evidence_labels: [ESTABLISHED, EMERGING]
corpus_id: statistics_probability
corpus_path: complete_fields/statistics_probability_full/13_SPATIAL_GEOSTATISTICAL_NETWORK/CH052_NETWORK_STATISTICS.md
document_type: chapter
last_reviewed: 2026-11-29
---
# Network Statistics — Random Graphs, ERGM, and Stochastic Block Models

## Abstract

Network data — observations on a graph of nodes and edges — violate independence assumptions in a different way from spatial data: dependence runs along edges rather than through continuous space. This chapter covers the statistical foundations of network analysis: the Erdős–Rényi random graph as the null model, descriptive network statistics (degree distribution, clustering, path lengths, centrality measures), and the two dominant model-based frameworks — **exponential random graph models (ERGMs)**, which model the probability of the entire observed network as a function of network statistics, and **stochastic block models (SBMs)**, which model nodes as belonging to latent communities with block-structured connection probabilities. We cover latent space models, the computational challenges of ERGM estimation (the normalizing constant is intractable), community detection as model selection, the dependence problems that arise in network inference (the dependence between edges sharing a node), and modern extensions including dynamic networks, relational event models, and graphons. The chapter connects network statistics to spatial statistics through the shared theme of structured dependence.

## Keywords

random graph · ERGM · stochastic block model · degree distribution · centrality · clustering coefficient · community detection · latent space model · graphon · network dependence · transitivity

## 1. Network Data and the Dependence Problem

A network is a graph $G = (V, E)$ with node set $V = \{1, \ldots, n\}$ and edge set $E \subseteq V \times V$ (or weighted/valued edges). Network data differ from standard regression data in that the *units of observation* are edges, but edges are not independent: edges sharing a node are dependent (the "dependence problem" of Robins et al. 2007). This dependence is structural — it arises from the graph topology, not from unobserved heterogeneity in the usual sense — and it breaks the i.i.d. assumption underlying most classical inference.

Network statistics has two broad goals:

1. **Description**: characterize the network's structure (degree distribution, clustering, centrality, communities).
2. **Inference**: test hypotheses about the network-generating process (are edges random? do communities exist? do covariates predict ties?) or predict missing/unobserved edges.

The statistical challenge is that the sample size is ambiguous: is it $n$ nodes or $\binom{n}{2}$ possible edges? Neither is a clean answer, because edges are dependent.

## 2. The Erdős–Rényi Random Graph

The simplest null model is the **Erdős–Rényi (ER) random graph** $G(n, p)$: each of the $\binom{n}{2}$ possible edges is present independently with probability $p$. The ER graph is the network analog of i.i.d. sampling — it has no structure beyond edge density.

### 2.1 Properties

Under $G(n, p)$ with $p$ fixed and $n \to \infty$:

- **Degree distribution**: each node's degree $D_i \sim \text{Binomial}(n-1, p)$, approximately Poisson with mean $(n-1)p$ for sparse graphs ($p \to 0$, $np \to \lambda$).
- **Clustering coefficient**: the probability that two neighbors of a node are themselves connected is $p$ — low for sparse graphs.
- **Path lengths**: the graph is connected with high probability when $np > \log n$, and typical path lengths are $O(\log n)$.
- **Phase transition**: when $np$ crosses 1, a giant component emerges (the Erdős–Rényi phase transition at $c = 1$ in the sparse regime $np \to c$).

Real networks almost never look like ER graphs: they have heavy-tailed degree distributions, high clustering, and community structure. The ER graph is the null against which these features are tested.

### 2.2 Configuration model

A more flexible null is the **configuration model** (Molloy & Reed 1995): fix the degree sequence $(d_1, \ldots, d_n)$ and connect stubs uniformly at random. This preserves the observed degree distribution while randomizing everything else. It is the standard null for testing whether observed clustering or degree assortativity exceeds what the degree sequence alone would produce.

## 3. Descriptive Network Statistics

### 3.1 Degree and degree distribution

The **degree** $d_i$ of node $i$ is its number of edges. The degree distribution $P(D = k)$ is the most basic network summary. Real networks often have **heavy-tailed** (power-law-like) degree distributions: a few hubs with very high degree, many nodes with low degree. The power-law hypothesis $P(D \ge k) \propto k^{-\alpha}$ is contested (Clauset, Shalizi, & Newman 2009 argue that apparent power laws often fit log-normal or other distributions better), but heavy tails are robust.

### 3.2 Clustering and transitivity

The **clustering coefficient** measures the fraction of a node's neighbor pairs that are themselves connected:

$$C_i = \frac{2 \cdot \#\{\text{triangles containing } i\}}{d_i(d_i - 1)}, \qquad C = \frac{1}{n}\sum_i C_i.$$

**Transitivity** (global clustering) is the fraction of connected triples that close into triangles:

$$T = \frac{3 \cdot \#\{\text{triangles}\}}{\#\{\text{connected triples}\}}.$$

High clustering is the signature of **triadic closure** — "friends of friends become friends" — and is a key feature distinguishing real networks from ER graphs.

### 3.3 Path lengths and centrality

- **Shortest path length** $d_{ij}$: the minimum number of edges between $i$ and $j$.
- **Diameter**: the maximum shortest path length.
- **Betweenness centrality**: $C_B(i) = \sum_{s \neq i \neq t} \frac{\sigma_{st}(i)}{\sigma_{st}}$, where $\sigma_{st}$ is the number of shortest $s$–$t$ paths and $\sigma_{st}(i)$ is the number passing through $i$. High betweenness identifies brokers/gatekeepers.
- **Eigenvector centrality**: the principal eigenvector of the adjacency matrix; a node is central if connected to other central nodes.
- **PageRank**: a regularized eigenvector centrality used by Google.

Centrality measures are descriptive, not inferential — they characterize the observed network but do not test hypotheses about the generating process.

## 4. Exponential Random Graph Models (ERGMs)

### 4.1 The ERGM framework

The ERGM (Frank & Strauss 1986; Wasserman & Pattison 1996) models the probability of observing a particular network $G$ as

$$P(G = g \mid \theta) = \frac{\exp\left(\theta' s(g)\right)}{\kappa(\theta)},$$

where $s(g) = (s_1(g), \ldots, s_p(g))'$ is a vector of **network statistics** (edge count, degree distribution features, triangle counts, homophily on covariates, etc.) and $\kappa(\theta) = \sum_{g' \in \mathcal{G}} \exp(\theta' s(g'))$ is the **normalizing constant** — the sum over all possible networks on $n$ nodes, which is computationally intractable for $n > \sim 20$.

The ERGM is an **exponential family** distribution over the space of graphs, with $s(g)$ as sufficient statistics. The parameters $\theta$ have interpretations as log-odds ratios: $\theta_k$ is the change in log-odds of the network per unit increase in statistic $s_k$, holding other statistics fixed.

### 4.2 Common ERGM statistics

- **Edges**: $s(g) = \sum_{i<j} g_{ij}$ — the baseline edge count.
- **Homophily**: $s(g) = \sum_{i<j} g_{ij} \mathbf{1}\{x_i = x_j\}$ — tendency for similar nodes to connect.
- **Triangles**: $s(g) = \#\{\text{triangles}\}$ — transitivity/clustering.
- **K-stars**: $s(g) = \sum_i \binom{d_i}{k}$ — degree distribution shape.
- **Geometrically weighted degree (GWD)**: a curved version of degree effects that avoids degeneracy.
- **Nodal covariates**: $s(g) = \sum_{i<j} g_{ij}(x_i + x_j)$ — tendency for high-$x$ nodes to have more edges.
- **Dyadic covariates**: $s(g) = \sum_{i<j} g_{ij} |x_i - x_j|$ — tendency for similar $x$ to connect.

### 4.3 The computational challenge

Because $\kappa(\theta)$ is intractable, ERGM parameters are estimated by **Markov chain Monte Carlo (MCMC) maximum likelihood** (Hammersley–Clifford algorithm; Snijders 2002). The MCMC samples networks from $P(G \mid \theta)$ at trial parameter values, and the likelihood ratio is approximated by the ratio of the sampled networks' statistics. This is computationally intensive but feasible for moderate $n$ (hundreds of nodes). The `ergm` package in R implements this.

**Degeneracy** is the central pathology: for some parameter values, the ERGM places almost all mass on empty or complete graphs, making MCMC mixing impossible and inference meaningless. Geometrically weighted statistics (e.g., GWD, GWESP for triangles) were introduced to mitigate degeneracy by making the statistic's effect diminish at extreme values.

### 4.4 Interpretation

ERGM parameters are **not** causal effects. A positive triangle parameter means the observed network has more triangles than expected given the other statistics — it indicates transitivity, not that triangles "cause" edges. Interpretation requires care: parameters are conditional on the other statistics in the model, and omitting a relevant statistic can change the interpretation of included ones.

## 5. Stochastic Block Models (SBMs)

### 5.1 The SBM framework

The **stochastic block model** (Holland, Laskey, & Leinhardt 1983) is a latent-variable model: each node $i$ belongs to a latent community $z_i \in \{1, \ldots, K\}$, and edges are independent conditional on community membership:

$$P(g_{ij} = 1 \mid z_i = a, z_j = b) = \omega_{ab},$$

where $\omega = (\omega_{ab})$ is a $K \times K$ matrix of block connection probabilities. The model assumes **conditional independence of edges given block memberships** — a strong but computationally convenient assumption.

The SBM is a **mixture model** over networks: the likelihood is

$$P(G \mid \theta) = \sum_{z \in [K]^n} P(z \mid \pi) \prod_{i<j} \omega_{z_i z_j}^{g_{ij}} (1 - \omega_{z_i z_j})^{1-g_{ij}},$$

where $\pi = (\pi_1, \ldots, \pi_K)$ are the community proportions.

### 5.2 Estimation

The SBM likelihood is intractable due to the sum over $K^n$ possible community assignments. Estimation uses:

- **Variational EM**: approximate the posterior over $z$ with a factorized distribution; fast but approximate.
- **MCMC**: sample community assignments; exact but slow.
- **Spectral methods**: use the eigenvectors of the adjacency or Laplacian matrix to recover communities; fast and consistent under conditions.
- **Belief propagation**: message-passing algorithm for sparse graphs; asymptotically optimal in the sparse regime.

The number of communities $K$ is typically selected by BIC, ICL (integrated completed likelihood), or held-out likelihood.

### 5.3 Degree-corrected SBM

The standard SBM assumes all nodes in a community have the same expected degree — unrealistic for heavy-tailed degree distributions. The **degree-corrected SBM** (Karrer & Newman 2011) adds node-specific degree parameters $\theta_i$:

$$P(g_{ij} = 1 \mid z_i = a, z_j = b) = \theta_i \theta_j \omega_{ab}.$$

This preserves community structure while allowing degree heterogeneity. It is the standard model for community detection in real networks.

### 5.4 ERGM vs. SBM

The ERGM and SBM are complementary, not competing:

- **ERGM** models network statistics directly (triangles, degree, homophily); flexible but computationally hard and prone to degeneracy.
- **SBM** models latent community structure; computationally tractable; assumes conditional independence given communities.

A network can have both community structure and transitivity beyond what communities explain. Hybrid models (e.g., ERGM with block structure, or SBM with additional ERGM terms) exist but are complex.

## 6. Latent Space Models

The **latent space model** (Hoff, Raftery, & Handcock 2002) posits that each node $i$ has a latent position $z_i \in \mathbb{R}^d$, and the probability of an edge decreases with distance:

$$P(g_{ij} = 1 \mid z_i, z_j) = \frac{1}{1 + \exp(-\alpha + \beta \|z_i - z_j\|)} \quad \text{(logistic form)}.$$

Latent space models are more flexible than SBMs (they allow continuous community structure and don't require discrete blocks) and more interpretable than ERGMs (positions have geometric meaning). They are estimated by MCMC or variational methods. The **graphon** model (Lovász 2012) is the nonparametric limit of latent space models: a symmetric measurable function $W: [0,1]^2 \to [0,1]$ such that $P(g_{ij} = 1) = W(u_i, u_j)$ for latent uniforms $u_i, u_j$.

## 7. Inference on Networks: The Dependence Problem

A central challenge in network inference is that standard errors and $p$-values computed under i.i.d. assumptions are invalid. When the outcome is a nodal attribute $Y_i$ and the network is treated as fixed, dependence runs through the network: $Y_i$ and $Y_j$ are dependent if they are connected. This is the **network dependence** problem ( Aronow, Samii, & Assenova 2015; Leung 2022).

Approaches include:

- **Network HAC standard errors**: extend heteroskedasticity-and-autocorrelation-consistent (HAC) estimators to network dependence by weighting observations by network distance.
- **Neighborhood clustering**: define clusters of nodes within network distance $k$ and cluster-robust standard errors.
- **Model-based**: fit a model that explicitly accounts for network dependence (e.g., network autocorrelation models, or ERGM-style models for nodal outcomes).
- **Randomization inference**: permute outcomes within the network structure to test hypotheses without distributional assumptions.

The dependence problem is analogous to spatial dependence: just as spatial autocorrelation violates i.i.d., network dependence violates it along edges. The same logic — model the dependence explicitly or use robust/clustered inference — applies.

## 8. Extensions: Dynamic Networks, Relational Events, and Dependence

### 8.1 Dynamic networks

Networks evolve over time: edges form and dissolve. **Temporal ERGMs (TERGMs)** extend the ERGM framework to dynamic networks by modeling the transition probability $P(G_t \mid G_{t-1}, \theta)$. **Stochastic actor-oriented models (SAOMs / RSiena)** model network evolution as the result of individual actors making optimizing decisions — a game-theoretic, agent-based approach.

### 8.2 Relational event models

**Relational event models** (Butts 2008) treat the network as a sequence of timestamped events (emails sent, calls made, interactions recorded) and model the instantaneous rate of events between pairs of actors as a function of network statistics and covariates. They are the network analog of survival analysis / point processes.

### 8.3 Network dependence in causal inference

When treatment effects spill over along network ties (interference), the stable unit treatment value assumption (SUTVA) is violated. **Network causal inference** methods — including exposure mappings, partial interference models, and network autocorrelation models — extend causal inference to networked populations. This is an active frontier connecting network statistics to causal inference (see the causal inference part of the corpus).

## 9. Goodness of Fit and Model Checking for Network Models

### 9.1 ERGM goodness of fit

ERGM fit is assessed by **goodness-of-fit (GOF) statistics**: simulate networks from the fitted model and compare simulated network statistics to the observed ones. If the observed statistics fall within the simulation envelope, the model captures the relevant structure. Key statistics include degree distribution, clustering coefficient, geodesic distances, and the counts of specific subgraphs (e.g., triangles, two-stars). A model that fits the edge count and triangles but misses the degree distribution is inadequate — the GOF procedure diagnoses which statistics are poorly captured.

### 9.2 SBM goodness of fit

For SBMs, fit is assessed by: (i) held-out likelihood or predictive AUC for missing edges; (ii) comparison of observed vs. expected within-block and between-block edge densities; (iii) posterior predictive checks on degree distribution and clustering. The degree-corrected SBM is preferred when the degree distribution is heavy-tailed, which is almost always in practice.

### 9.3 The fundamental ambiguity of network models

A deeper issue is that network models are often **non-identifiable** in finite samples: different parameter values can produce similar observed networks. This is analogous to the spatial confounding problem — the network structure and the parameters are entangled. The practical consequence is that network model estimates should be interpreted cautiously, with uncertainty quantification (Bayesian posteriors or bootstrap) rather than point estimates alone.

## 10. Network Sampling and Missing Data

Observed networks are rarely complete. **Network sampling** methods include: node sampling (sample nodes, observe all edges among them), edge sampling (sample edges, observe incident nodes), and snowball/crawling sampling (start with seeds, follow edges). Each induces different biases: node sampling underestimates degree of high-degree nodes; snowball sampling overrepresents well-connected regions. **Missing data** in networks — unobserved edges, unobserved nodes, or unobserved edge attributes — requires imputation or likelihood-based methods that account for the missingness mechanism. ERGMs can handle missing data through data augmentation in the MCMC; SBMs handle it naturally through the likelihood. Ignoring missingness can severely bias degree distributions and community detection.

## 11. Computational Considerations

Network statistics is computationally intensive. ERGM estimation via MCMC can take hours for networks of a few hundred nodes; SBM estimation via variational EM is faster but approximate; spectral clustering is the fastest but least principled. The R ecosystem (`statnet` suite: `ergm`, `tergm`, `ergm.count`) and Python (`graph-tool`, `nx`, `igraph`) are the standard tools. For large networks ($n > 10,000$), exact ERGM/SBM inference is infeasible; approximate methods (variational inference, stochastic blockmodel approximations, network embedding methods like node2vec and graph neural networks) are used instead. The choice of method should be guided by network size, the inferential goal, and available computational resources.

## 12. Conclusion / Synthesis

Network statistics is the study of structured dependence along edges. The Erdős–Rényi graph provides the null model; descriptive statistics (degree, clustering, centrality) characterize observed structure; ERGMs model network statistics directly but face computational and degeneracy challenges; SBMs model latent community structure with computational tractability; latent space models offer a continuous, interpretable alternative. The dependence problem — edges sharing nodes are dependent — breaks i.i.d. inference and requires network-aware standard errors or model-based approaches. Network statistics connects to spatial statistics through the shared theme of structured dependence, and to causal inference through interference and spillover effects. The field is active and computationally intensive, with ongoing work on scalability, dynamic networks, and inference under dependence.

## Cross-References

- Chapter 49 (Spatial Data Structures, Spatial Randomness, and Measures of Spatial Autocorrelation; STAT-13-049)
- Chapter 50 (Spatial Autocorrelation Functions, Variograms, and Kriging; STAT-13-050)
- Chapter 51 (Spatial Regression, Gaussian Markov Random Fields, and Bayesian Spatial Models; STAT-13-051)
- Part XIII remaining chapters (dynamic networks, relational events, network causal inference)
- Part IX causal inference chapters (interference, spillover, network effects)
- Part XV statistical learning chapters (graph neural networks, network representation learning)

## References / Further Reading

- Erdős, P., & Rényi, A. (1959). On random graphs I. *Publicationes Mathematicae*, 6, 290–297.
- Frank, O., & Strauss, D. (1986). Markov graphs. *Journal of the American Statistical Association*, 81, 832–842.
- Holland, P. W., Laskey, K. B., & Leinhardt, S. (1983). Stochastic blockmodels: First steps. *Social Networks*, 5, 109–137.
- Hoff, P. D., Raftery, A. E., & Handcock, M. S. (2002). Latent space approaches to social network analysis. *JASA*, 97, 1090–1098.
- Karrer, B., & Newman, M. E. J. (2011). Stochastic blockmodels and community structure in networks. *Physical Review E*, 83, 016107.
- Lovász, L. (2012). *Large Networks and Graph Limits*. AMS.
- Robins, G., Pattison, P., Kalish, Y., & Lusher, D. (2007). An introduction to exponential random graph models for social networks. *Social Networks*, 29, 173–191.
- Snijders, T. A. B. (2002). Markov chain Monte Carlo estimation of exponential random graph models. *Journal of Social Structure*, 3.
- Wasserman, S., & Pattison, P. (1996). Logit models and logistic regressions for social networks. *Psychometrika*, 61, 401–425.
- Clauset, A., Shalizi, C. R., & Newman, M. E. J. (2009). Power-law distributions in empirical data. *SIAM Review*, 51, 661–703.
- Butts, C. T. (2008). A relational event framework for social action. *Sociological Methodology*, 38, 155–200.
- Leung, M. P. (2022). Causal inference under approximate neighborhood interference. *Econometrica*, 90, 267–293.

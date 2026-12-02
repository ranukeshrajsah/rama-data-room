---
id: graph-neural-networks
title: "Graph Neural Networks: Learning on Structured Data"
domain: deep_learning
subdomain: architectures
abstract: "A comprehensive treatise on graph neural networks: message passing, graph convolution, graph attention, and applications to molecular property prediction, social networks, and knowledge graphs."
keywords: ["GNN", "graph neural network", "message passing", "graph convolution", "graph attention", "molecular graphs", "social networks"]
agent: agent_ai_ml
created: "2026-11-24"
version: "0.2"
updated: "2026-11-25"
sources:
  - "Scarselli, F. et al. (2009). The graph neural network model. IEEE Transactions on Neural Networks, 20(1), 61–80."
  - "Kipf, T. N. & Welling, M. (2017). Semi-supervised classification with graph convolutional networks. ICLR 2017."
  - "Veličković, P. et al. (2018). Graph attention networks. ICLR 2018."
evidence_class: experimentally_demonstrated
status: "DRAFT COMPLETE"
related: []
corpus_id: computer_science
corpus_path: complete_fields/cs_main/27_DEEP_LEARNING/13_graph_neural_networks.md
document_type: document
last_reviewed: 2026-11-25
---

# Graph Neural Networks


## Why GNNs?

Many data types are naturally graphs: molecules, social networks, knowledge graphs, recommendation systems, code repositories. Standard neural networks assume grid structure (images) or sequences (text) — GNNs handle arbitrary graph structure.

## Message passing framework

GNNs learn node representations by **message passing**: each node aggregates information from neighbors, updates its representation.

### General message passing layer

```
h_v^{(k+1)} = UPDATE(h_v^{(k)}, AGGREGATE({h_u^{(k)} : u ∈ N(v)}))
```

where:
- `h_v^{(k)}` = representation of node v at layer k
- `N(v)` = neighbors of v
- `AGGREGATE` = combine neighbor messages (sum, mean, max)
- `UPDATE` = update node representation (MLP, GRU)

After k layers, node representation captures k-hop neighborhood information.

## Graph convolutional networks (GCN)

Kipf & Welling (2017): spectral graph convolution simplified.

### Layer operation

```
H^{(l+1)} = σ(D̃^{-1/2} Ã D̃^{-1/2} H^{(l)} W^{(l)})
```

where:
- `H^{(l)}` = node features at layer l
- `Ã = A + I` = adjacency matrix with self-loops
- `D̃` = degree matrix of Ã
- `W^{(l)}` = learnable weights
- `σ` = activation function (ReLU)

**Interpretation**: each node's new representation is weighted average of neighbors' representations, transformed by learnable weights.

### Spectral interpretation

Graph convolution generalizes CNN convolution to graphs via spectral graph theory — operate in eigenbasis of graph Laplacian.

## Graph attention networks (GAT)

Veličković et al. (2018): attention mechanism for message passing.

### Attention coefficients

```
e_{vu} = LeakyReLU(a^T [W h_v || W h_u])
α_{vu} = softmax_v(e_{vu}) = exp(e_{vu}) / Σ_{u'∈N(v)} exp(e_{vu'})
```

where:
- `W` = learnable weight matrix
- `a` = attention vector
- `||` = concatenation
- `α_{vu}` = attention weight of neighbor u for node v

### Aggregation

```
h_v^{(l+1)} = σ(Σ_{u∈N(v)} α_{vu} W h_u)
```

**Multi-head attention**: run multiple attention heads in parallel, concatenate outputs.

**Benefits**:
- Learns which neighbors are important.
- No fixed aggregation (unlike GCN's mean).
- Handles varying node degrees.

## Other GNN architectures

### GraphSAGE

Hamilton et al. (2017): inductive learning for unseen nodes.

Samples fixed number of neighbors, aggregates with learnable function:

```
h_v^{(l+1)} = σ(W · CONCAT(h_v^{(l)}, AGGREGATE({h_u^{(l)} : u ∈ SAMPLE(N(v))}))
```

**Benefits**: inductive (generalizes to new nodes), scalable.

### GIN (Graph Isomorphism Network)

Xu et al. (2019): maximally expressive GNN.

```
h_v^{(l+1)} = MLP((1+ε) h_v^{(l)} + Σ_{u∈N(v)} h_u^{(l)})
```

As powerful as Weisfeiler-Lehman graph isomorphism test — can distinguish graph structures.

### Gated GNN

Uses GRU or LSTM for node updates — handles sequential information in graphs.

### Edge-conditioned convolution

Different weights for different edge types — useful for heterogeneous graphs.

## Applications

### Molecular property prediction

Predict properties of molecules (drug activity, toxicity):
- **Nodes**: atoms.
- **Edges**: chemical bonds.
- **Features**: atom types, bond types.

GNNs achieve state-of-the-art on molecular benchmarks (MoleculeNet).

### Social network analysis

- **Node classification**: predict user attributes.
- **Link prediction**: predict friendships, interactions.
- **Community detection**: find clusters.

### Knowledge graphs

- **Link prediction**: predict missing relations.
- **Entity classification**: classify entities.
- **Question answering**: multi-hop reasoning.

### Recommendation systems

- **User-item graphs**: predict ratings, interactions.
- **Graph-based collaborative filtering**: LightGCN, NGCF.

### Other applications

- **Code analysis**: program graphs, dependency graphs.
- **3D vision**: point clouds, mesh graphs.
- **Brain networks**: fMRI connectivity.
- **Traffic prediction**: road networks.

## Heterogeneous graphs

Graphs with multiple node/edge types (e.g., users + items + interactions):

- **R-GCN**: relation-specific weights.
- **HAN**: hierarchical attention for heterogeneous graphs.
- **HGT**: heterogeneous graph transformer.

## Graph transformers

Apply transformer architecture to graphs:
- **Graphormer**: attention over all node pairs with structural encodings.
- **GPS**: combines message passing + global attention.

## Training considerations

### Mini-batching

Large graphs don't fit in memory — use mini-batches:
- **Node sampling**: sample subset of nodes and their neighborhoods.
- **Layer sampling**: sample neighbors layer by layer (GraphSAGE).
- **Cluster sampling**: partition graph into clusters, batch by cluster.

### Over-smoothing

Deep GNNs suffer from over-smoothing — node representations become indistinguishable after many layers.

**Solutions**: residual connections, jump connections, fewer layers, normalization.

### Over-squashing

Information from distant nodes gets compressed — bottleneck in message passing.

**Solutions**: graph rewiring, virtual nodes, attention mechanisms.

## Interpretability

### Attention visualization

GAT attention weights show which neighbors are important.

### Subgraph explanations

Identify subgraphs responsible for prediction (GNNExplainer, PGExplainer).

## Historical context

- **2009**: First GNN model (Scarselli et al.).
- **2016**: Graph convolutional networks (Defferrard et al.).
- **2017**: GCN (Kipf & Welling), GraphSAGE (Hamilton et al.).
- **2018**: GAT (Veličković et al.).
- **2019**: GIN (Xu et al.).
- **Present**: GNNs standard for graph-structured data.

## Scaling to large graphs

Real-world graphs (social networks, web graphs) have millions to billions of nodes, making full-batch message passing infeasible. Three engineering families address this:

**Neighbor sampling.** GraphSAGE introduced layer-wise sampling: for each node in a mini-batch, sample $k$ neighbors per layer, giving a fixed-size computation graph of size $O(b \cdot k^L)$ for batch size $b$ and $L$ layers. The cost is exponential in depth, which caps practical depth at 2–3 sampled layers.

**Cluster sampling.** METIS-style graph partitioning clusters nodes so that intra-cluster edges dominate; a mini-batch is one or a few clusters, preserving most edges. GraphSAINT and Cluster-GCN use this approach. It preserves local structure better than neighbor sampling but requires a preprocessing partition.

**Subgraph sampling.** GraphSAINT samples random walks to form training subgraphs, computing exact convolutions within each subgraph and normalizing by node appearance counts to debias the estimator.

In all cases, the full adjacency is never materialized in GPU memory; adjacency lists plus gather/scatter operations implement message passing as sparse matrix–dense vector products.

## Heterogeneous and dynamic graphs

**Heterogeneous graphs** contain multiple node and edge types. R-GCN assigns a separate weight matrix per relation type $r$: $h_i^{(l+1)} = \sigma(\sum_{r \in R} \sum_{j \in N_r(i)} \frac{1}{c_{i,r}} W_r^{(l)} h_j^{(l)})$. HGT (Heterogeneous Graph Transformer) replaces fixed aggregation with transformer-style attention conditioned on node and edge type embeddings, letting the model learn which relations matter.

**Dynamic graphs** evolve over time — edges appear and disappear, node features change. Temporal GNNs (TGN, TGAT) maintain a memory vector per node updated by an RNN or GRU as events occur, and compute attention over temporal neighborhoods for link prediction and next-event forecasting.

## Message-passing expressivity beyond 1-WL

The 1-WL ceiling is not absolute. **$k$-GNNs** and **PPGN** lift color refinement to higher-order structures; **Graph Transformers** (Graphormer, GPS) add global attention with structural position encodings, escaping the local neighborhood bottleneck at $O(n^2)$ cost; **subgraph GNNs** (NGNN, DS-GNN) explicitly enumerate rooted subgraphs to capture patterns invisible to WL; and **distance-aware** models like GINE incorporate edge features and distances. In practice, most production systems still use 2–4 layer GCN/GAT/GraphSAGE variants because the WL ceiling rarely binds on real citation, molecular, and recommendation benchmarks.

## References within the treatise

Scarselli et al. (2009); Kipf & Welling (2017); Veličković et al. (2018); Hamilton et al. (2017); Xu et al. (2019); Battaglia et al. (2018) Graph Networks.

---

# Part II: Formal Foundations and Worked Details

## Formal definitions

Let $G = (V, E)$ be a graph with node set $V = \{v_1, \dots, v_n\}$, edge set $E \subseteq V \times V$, and feature matrix $X \in \mathbb{R}^{n \times d}$ where row $x_i$ is the input feature vector of node $v_i$. When edge features matter we write $e_{ij}$ for the attribute of edge $(v_i, v_j)$.

The **adjacency matrix** $A \in \{0,1\}^{n \times n}$ is defined by $A_{ij} = 1$ iff $(v_i, v_j) \in E$ (for undirected graphs $A = A^T$). The **degree matrix** $D = \mathrm{diag}(d_1, \dots, d_n)$ has $d_i = \sum_j A_{ij}$. The **normalized Laplacian** is

$$L = I - D^{-1/2} A D^{-1/2},$$

which is symmetric positive semidefinite with eigenvalues $0 = \lambda_1 \le \lambda_2 \le \dots \le \lambda_n \le 2$. The multiplicity of the zero eigenvalue equals the number of connected components, and the eigenvectors of $L$ form the "Fourier basis" of the graph: low-frequency eigenvectors vary smoothly across edges, high-frequency ones oscillate. A **graph signal** is a vector $x \in \mathbb{R}^n$ assigned to the nodes; graph convolution is multiplication in this spectral domain.

## The spectral view of graph convolution

For a graph signal $x$ and a filter $g_\theta = \mathrm{diag}(\theta)$ in the eigenbasis of $L$, the spectral convolution is

$$(g_\theta \star_G x) = U g_\theta U^\top x,$$

where $U$ is the matrix of eigenvectors of $L$. This is exact but requires eigendecomposition of an $n \times n$ matrix — $O(n^3)$, infeasible for large graphs. Kipf & Welling's key contribution was a **first-order Chebyshev approximation**: truncate the polynomial expansion of $g_\theta$ to degree $K = 1$ and further restrict to $\lambda_{\max} \approx 2$ (true for normalized Laplacians), giving a filter of the form

$$g_\theta \star_G x \approx \theta_0 x + \theta_1 L x.$$

Setting $\tilde{A} = A + I$ (self-loops), $\tilde{D}$ its degree matrix, and reparameterizing yields the propagation rule used in GCN:

$$H^{(l+1)} = \sigma\big(\tilde{D}^{-1/2} \tilde{A} \tilde{D}^{-1/2} H^{(l)} W^{(l)}\big).$$

The matrix $\hat{A} = \tilde{D}^{-1/2} \tilde{A} \tilde{D}^{-1/2}$ is exactly the **random-walk-with-self-loop normalization**: each row of $\hat{A}H$ computes, for every node, a weighted average of its own and its neighbors' features, with weights inversely proportional to the square root of degrees. This is why GCN is often described as "one step of label propagation followed by a linear transform."

## Theorem–proof pair: GCN layer as neighborhood mean + transform

**Theorem.** For a scalar feature ($d = 1$) and weight $w$, the $i$-th component of a GCN layer output (ignoring activation) equals

$$\big(\hat{A} x\big)_i \cdot w = w \sum_{j \in \mathcal{N}[i]} \frac{x_j}{\sqrt{\tilde{d}_i \tilde{d}_j}},$$

where $\mathcal{N}[i]$ denotes node $i$ plus its neighbors and $\tilde{d}_i$ counts self-loop-inclusive degree.

**Proof.** By definition $\hat{A}_{ij} = \tilde{A}_{ij} / \sqrt{\tilde{d}_i \tilde{d}_j}$, and $\tilde{A}_{ij} = 1$ iff $j \in \mathcal{N}[i]$. Hence $(\hat{A}x)_i = \sum_j \hat{A}_{ij} x_j = \sum_{j \in \mathcal{N}[i]} x_j / \sqrt{\tilde{d}_i \tilde{d}_j}$. Multiplying by the scalar weight $w$ gives the claim. For vector features the same holds component-wise with matrix $W$ applied after aggregation. $\square$

**Corollary (label-propagation connection).** If $H^{(0)}$ contains one-hot labels and we omit $W$ and $\sigma$, repeated application of $\hat{A}$ smooths labels across the graph — precisely Zhu et al.'s harmonic label-propagation solution $F = (I - \alpha S)^{-1} Y$ in the limit. GCNs are thus differentiable, learnable versions of classical semi-supervised label spreading.

## Worked example: one GCN layer by hand

Consider a 4-node path graph $1 - 2 - 3 - 4$ with adjacency

$$A = \begin{pmatrix} 0&1&0&0\\1&0&1&0\\0&1&0&1\\0&0&1&0 \end{pmatrix}, \quad X = \begin{pmatrix}1\\2\\3\\4\end{pmatrix}.$$

With self-loops, $\tilde{A} = A + I$ and $\tilde{d} = (2, 3, 3, 2)^\top$. The normalized adjacency is

$$\hat{A} = \tilde{D}^{-1/2}\tilde{A}\tilde{D}^{-1/2},\qquad \hat{A}_{ij} = \frac{\tilde{A}_{ij}}{\sqrt{\tilde{d}_i \tilde{d}_j}}.$$

For node 2 (degree-including-self 3), its neighborhood including itself is $\{1,2,3\}$:

$$(\hat{A}X)_2 = \frac{x_1}{\sqrt{3\cdot2}} + \frac{x_2}{\sqrt{3\cdot3}} + \frac{x_3}{\sqrt{3\cdot3}} = \frac{1}{\sqrt{6}} + \frac{2}{3} + \frac{3}{3} \approx 0.408 + 0.667 + 1.0 = 2.075.$$

Applying $W = 0.5$ and ReLU leaves $1.037$. After $k$ layers, node $i$'s representation depends on nodes within distance $k$ — the **receptive field** of a GNN. A 3-layer GCN on this path lets node 1 "see" node 4 only through the chain of intermediate messages.

## Pseudocode: full GCN forward pass

```
function GCN_forward(X, A, L, W_list, activations):
    # X: n×d features; A: adjacency; L: number of layers
    A_hat = A + I_n                          # add self-loops
    D_hat = diag(rowsum(A_hat))
    S = D_hat^{-1/2} A_hat D_hat^{-1/2}      # normalized adjacency
    H = X
    for l = 1 to L:
        H = activations[l]( S @ H @ W_list[l] )
    return H                                # n×(num_classes) logits
```

For node-level classification, append a softmax over the final layer's rows and minimize cross-entropy on labeled nodes only — the standard semi-supervised recipe from Kipf & Welling's Cora experiments.

## Expressive power and the Weisfeiler–Lehman connection

A **1-WL test** colors nodes by iterated neighborhood aggregation: $c_v^{(k+1)} = \mathrm{HASH}(c_v^{(k)}, \{\!\{c_u^{(k)} : u \in N(v)\}\!\})$. Two graphs are indistinguishable by 1-WL iff they receive identical color histograms at every iteration. Xu et al. (2019) proved that message-passing GNNs whose aggregation is injective (sum + MLP, as in GIN) are **exactly as powerful as 1-WL**: they cannot distinguish graphs that 1-WL cannot, and can distinguish every pair that 1-WL can. The injectivity requirement matters: sum aggregation is injective over multisets of neighbor features, whereas mean is not — for example, mean maps both multisets $\{1, 3\}$ and $\{2, 2\}$ to $2$, so a mean-aggregating GNN cannot tell them apart no matter how many layers are stacked. This motivates GIN's design:

$$h_v^{(l+1)} = \mathrm{MLP}\big((1+\epsilon^{(l)}) h_v^{(l)} + \textstyle\sum_{u \in N(v)} h_u^{(l)}\big),$$

with learnable or fixed $\epsilon$. GIN is the architecture of choice when the task depends on fine structural distinctions (e.g., counting subgraphs, distinguishing regular graphs).

## Comparison of major GNN layers

| Property | GCN | GAT | GraphSAGE | GIN |
|---|---|---|---|---|
| Aggregation | normalized mean | learned attention | sampled mean/LSTM/pool | sum |
| Inductive | transductive | transductive* | inductive | transductive |
| Expressivity | ≤ 1-WL | ≤ 1-WL | ≤ 1-WL | = 1-WL |
| Handles variable degree | yes (via normalization) | yes (softmax) | yes (fixed-size sample) | yes |
| Cost per layer | $O(|E|d)$ | $O(|E|d \cdot heads)$ | $O(n \cdot k \cdot d)$ | $O(|E|d)$ |

*GAT can be applied inductively if trained on a graph large enough to generalize, but it has no explicit sampling mechanism.

## Failure modes with counterexamples

**Over-smoothing.** Consider a $k$-regular graph (every node has the same degree $k$) with GCN layers and no residual connections. Because $\hat{A}$ is a contraction in the subspace orthogonal to the constant vector, repeated multiplication drives all node representations toward the same vector — the projection onto the top eigenvector. Empirically, accuracy on citation networks peaks at 2–4 layers and degrades thereafter. Fixes: residual connections ($H^{(l+1)} = H^{(l)} + \mathrm{layer}(H^{(l)})$), PairNorm/BatchNorm on node features, or simply fewer layers.

**Over-squashing.** On a "barbell" graph — two dense clusters joined by a single bridge edge — information from one cluster must pass through one edge to reach the other. The Jacobian $\partial h_u / \partial h_v$ across the bottleneck decays exponentially with distance, so distant nodes' features are effectively erased. This explains why GNNs fail at tasks requiring long-range dependency (e.g., predicting the color of a node whose only signal is a path of length 20). Remedies include virtual nodes/global attention layers, graph rewiring (adding shortcut edges), and higher-order GNNs.

**Degree bias.** GCN's $1/\sqrt{\tilde d_i \tilde d_j}$ weighting makes high-degree nodes' representations dominated by neighbor averages; a hub node connected to thousands of leaves contributes little discriminative signal. Attention (GAT) and normalization tricks mitigate but do not eliminate this.

## Pseudocode: GAT layer with multi-head attention

```
function GAT_layer(H, adjacency, heads, W, a):
    for h = 1 to heads:
        H'   = H @ W[h]                          # project features
        E[h] = LeakyReLU( (H' @ a_src[h]) + (H' @ a_dst[h])^T )  # n×n scores
        E[h] = E[h] masked to adjacency (+self-loops), -inf elsewhere
        alpha[h] = softmax(E[h], axis=rows)      # per-node neighbor weights
        out[h] = alpha[h] @ H'                   # weighted neighbor sum
    return concat(out[1..heads]) @ W_out
```

## Training recipe for node classification

1. Build $\hat{A}$ once (self-loops + symmetric normalization).
2. Stack 2–3 GCN/GAT layers with hidden dim 64–256, ReLU between layers.
3. Use dropout on features and on the adjacency (DropEdge) for regularization.
4. Loss = cross-entropy on labeled nodes only; optionally add label spreading or pseudo-labeling for unlabeled nodes.
5. Adam optimizer, learning rate ~0.01, weight decay ~5e-4; early stop on validation accuracy.

On Cora/CiteSeer/PubMed citation benchmarks, 2-layer GCNs reach roughly 81% / 70% / 79% accuracy in the standard semi-supervised split (numbers vary by split and preprocessing; treat them as ballpark references, not guarantees).

## Complexity summary

For a graph with $n$ nodes, $m$ edges, feature dimension $d$, and hidden dimension $h$: a GCN layer costs $O(mh + nh^2)$ per forward pass, dominated by the sparse multiply $S H$ ($O(mh)$) and the dense $H W$ ($O(nh^2)$). Stacking $L$ layers multiplies this by $L$, while the receptive field grows as roughly $b^L$ for average degree $b$ — the fundamental reason deep GNNs are both expensive and prone to oversmoothing. Activation memory during training is $O(L \cdot n \cdot h)$ for node features plus $O(L \cdot m)$-sized sparse intermediates unless gradient checkpointing is used. For citation-scale graphs ($n \approx 10^4$–$10^5$, $m \approx 10^5$–$10^6$) full-batch training on a single GPU is routine; billion-edge industrial graphs require the sampling strategies described above plus distributed execution frameworks such as DGL or PyG with multiple workers.

## Exercises

1. Compute $\hat{A}$ for the star graph $K_{1,3}$ and show that the center node's self-loop weight dominates its aggregation.
2. Prove that mean aggregation cannot distinguish the multisets $\{0, 2\}$ and $\{1, 1\}$ while sum aggregation can.
3. Implement a 2-layer GCN in NumPy on a small synthetic graph and verify that increasing depth to 8 collapses node embeddings (measure pairwise cosine similarity).
4. Construct two non-isomorphic graphs that 1-WL cannot distinguish (e.g., two disjoint cycles of different sizes... verify: $C_6$ vs $2 \times C_3$ are 1-WL-indistinguishable). Explain why GIN also cannot distinguish them.

## Further reading

- Scarselli et al. (2009), *The Graph Neural Network Model*, IEEE TNN — original recursive GNN.
- Kipf & Welling (2017), ICLR — GCN derivation from spectral theory.
- Hamilton, Ying & Leskovec (2017), NeurIPS — GraphSAGE inductive framework.
- Xu et al. (2019), ICLR — GIN and the WL-test connection.
- Bronstein et al. (2021), *Geometric Deep Learning: Grids, Groups, Graphs, Geodesics, and Gauges* — unified theory.
- Battaglia et al. (2018), arXiv — Graph Networks relational inductive biases.

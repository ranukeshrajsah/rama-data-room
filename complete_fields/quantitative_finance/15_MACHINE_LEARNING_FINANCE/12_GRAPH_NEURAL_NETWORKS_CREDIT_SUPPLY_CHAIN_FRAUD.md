---
title: "15.12 Graph Neural Networks for Finance: Credit Networks, Supply Chains, Fraud Rings, and Contagion"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/15_MACHINE_LEARNING_FINANCE/12_GRAPH_NEURAL_NETWORKS_CREDIT_SUPPLY_CHAIN_FRAUD.md
document_type: document
last_reviewed: 2026-11-30
---
# 15.12 Graph Neural Networks for Finance: Credit Networks, Supply Chains, Fraud Rings, and Contagion

## 15.12.1 Overview

Financial systems are inherently networked: firms borrow from banks, suppliers sell to customers, counterparties trade with each other, and shocks propagate through interconnected balance sheets. Graph Neural Networks (GNNs) learn directly on graph-structured data — nodes (firms, banks, assets) connected by edges (loans, trades, supply relationships) — capturing relational information that tabular models miss.

This chapter covers:

1. **Graph fundamentals**: representations, message passing, GNN architectures.
2. **Credit networks**: default contagion, systemic risk, lending networks.
3. **Supply chains**: customer-supplier graphs, shock propagation.
4. **Fraud rings**: detecting collusion and money laundering via graph patterns.
5. **Contagion modeling**: financial crises, interbank networks.
6. **Practical applications and pitfalls**.

## 15.12.2 Graph Fundamentals

### 15.12.2.1 Graph Representations

A graph $G = (V, E, X, A)$:
- $V$: nodes (firms, accounts, transactions).
- $E$: edges (relationships, transactions).
- $X \in \mathbb{R}^{|V| \times d}$: node features.
- $A \in \mathbb{R}^{|V| \times |V|}$: adjacency matrix.

**Types**:
- **Homogeneous**: single node/edge type (firm-firm).
- **Heterogeneous**: multiple types (firm-bank-account).
- **Temporal**: edges have timestamps (transaction graphs).
- **Weighted**: edges have weights (loan amounts, trade volumes).

### 15.12.2.2 Message Passing Neural Networks (MPNNs)

The general GNN framework: each node updates its representation by aggregating information from neighbors:

$$
h_v^{(l+1)} = \sigma\left( W^{(l)} \cdot \text{AGG}\left( \{ h_u^{(l)} : u \in \mathcal{N}(v) \} \right) + W_{\text{self}}^{(l)} h_v^{(l)} \right),
$$

where $h_v^{(l)}$ is node $v$'s representation at layer $l$, $\mathcal{N}(v)$ are neighbors, AGG is aggregation (mean, sum, max), and $\sigma$ is activation.

**Key architectures**:
- **GCN** (Kipf & Welling 2017): spectral convolution, mean aggregation.
- **GraphSAGE** (Hamilton et al. 2017): inductive, learnable aggregators — handles unseen nodes.
- **GAT** (Velickovic et al. 2018): attention weights on edges — learns which neighbors matter.
- **GIN** (Xu et al. 2019): most expressive for distinguishing graph structures.
- **HGT** (Hu et al. 2020): heterogeneous graphs with type-specific attention.

### 15.12.2.3 Graph Construction for Finance

Building the graph is often harder than training the GNN:

- **Credit networks**: nodes = firms/banks, edges = loans/debts (from filings, credit registries).
- **Supply chains**: nodes = firms, edges = supplier-customer relationships (from 10-K disclosures).
- **Transaction networks**: nodes = accounts, edges = transactions (from bank data).
- **Correlation networks**: nodes = assets, edges = correlations above threshold.

**Challenges**: incomplete data (many relationships undisclosed), temporal dynamics (edges change), noise (spurious correlations).

## 15.12.3 Credit Networks and Default Contagion

### 15.12.3.1 The Problem

When firm A defaults, its creditors (banks, suppliers) lose money, potentially causing *their* distress — contagion. GNNs can predict which firms are at risk by learning network structure.

### 15.12.3.2 GNN for Default Prediction

Node features: firm fundamentals (leverage, profitability, liquidity).
Edge features: loan amounts, relationship duration, collateral.
Task: binary classification (default within $h$ periods).

**Advantage over tabular models**: captures indirect exposure — firm A may be healthy but connected to distressed firm B through multiple intermediaries.

### 15.12.3.3 Systemic Risk

GNNs can identify **systemically important nodes** — firms whose distress would cascade through the network. This is crucial for:
- Macroprudential regulation (which firms to monitor).
- Stress testing (simulate shocks, propagate through GNN).
- Portfolio risk (avoid concentrated network exposure).

## 15.12.4 Supply Chain Networks

### 15.12.4.1 Graph Construction

Parse 10-K filings for supplier-customer relationships:
- "We purchase X% of components from Supplier Y."
- "Customer Z accounts for Y% of revenue."

Build directed graph: supplier → customer (or customer → supplier depending on shock direction).

### 15.12.4.2 Shock Propagation

When a supplier faces disruption (natural disaster, bankruptcy), downstream customers are affected. GNNs can:
- Predict which firms will be impacted by a supplier shock.
- Identify critical suppliers (high betweenness centrality).
- Estimate revenue impact magnitude.

### 15.12.4.3 Applications

- **Earnings prediction**: supplier shocks → customer earnings misses.
- **Risk management**: concentration risk in supply chain.
- **ESG**: supply chain sustainability risk.

## 15.12.5 Fraud Detection with Graphs

### 15.12.5.1 Fraud Rings

Fraudsters often operate in networks: money mules, shell companies, colluding traders. Graph patterns reveal fraud:
- **Circular flows**: money moves A→B→C→A.
- **Star patterns**: one account connected to many suspicious accounts.
- **Dense clusters**: unusually high connectivity among related accounts.

### 15.12.5.2 GNN for Fraud Detection

Node features: transaction history, account age, KYC data.
Edge features: transaction amounts, frequency, timing.
Task: node classification (fraudulent vs. legitimate) or edge classification (fraudulent transaction).

**Advantage**: captures collusion patterns invisible to individual-transaction models.

### 15.12.5.3 Anti-Money Laundering (AML)

Banks use GNNs to detect:
- **Layering**: rapid movement of funds through multiple accounts.
- **Structuring**: splitting transactions to avoid reporting thresholds.
- **Smurfing**: many small transactions to many accounts.

## 15.12.6 Contagion and Systemic Risk

### 15.12.6.1 Financial Crisis Modeling

During crises, shocks propagate through:
- **Credit networks**: default cascades.
- **Fire sales**: forced asset sales → price declines → more margin calls.
- **Liquidity freezes**: interbank lending stops.

GNNs can simulate contagion by:
1. Modeling the network structure.
2. Applying shock to initial nodes.
3. Propagating through learned message-passing.

### 15.12.6.2 Early Warning Systems

GNNs trained on historical crises can flag pre-crisis network stress:
- Rising clustering coefficients.
- Increasing path lengths (fragmentation).
- Concentration of risk in few nodes.

## 15.12.7 Temporal Graphs

Financial networks evolve: new loans, trades, relationships. **Temporal GNNs** incorporate time:

- **TGAT** (Xu et al. 2020): temporal graph attention.
- **TGN** (Rossi et al. 2020): temporal graph networks with memory.
- **DySAT** (Sankar et al. 2020): dynamic self-attention.

Applications: predicting future relationships, detecting anomalous temporal patterns.

## 15.12.8 Practical Implementation

### 15.12.8.1 Libraries

- **PyTorch Geometric (PyG)**: most popular, integrates with PyTorch.
- **DGL (Deep Graph Library)**: efficient, supports distributed training.
- **Spektral**: Keras-based.
- **GraphGym**: automated GNN experimentation.

### 15.12.8.2 Data Sources

- **Credit**: Compustat, FactSet Revere, credit registries.
- **Supply chain**: 10-K text parsing, Bloomberg SPLC, FactSet Revere.
- **Transactions**: bank data, card networks, cryptocurrency ledgers.

### 15.12.8.3 Training Considerations

- **Class imbalance**: fraud/default are rare; use weighted loss, oversampling.
- **Graph size**: large graphs need mini-batch training (GraphSAGE, Cluster-GCN).
- **Temporal leakage**: ensure edges/features respect time boundaries.
- **Interpretability**: attention weights (GAT) show which neighbors matter.

## 15.12.9 Worked Example: Supply Chain Shock Propagation

Setup: 1000 firms, supplier-customer graph from 10-K filings.

1. **Graph construction**: parse filings → 5000 edges (supplier→customer).
2. **Node features**: firm size, leverage, profitability, geographic exposure.
3. **Task**: predict which firms will see >10% revenue decline if Supplier X shuts down.
4. **Model**: 3-layer GAT, hidden dim 64, attention heads 4.
5. **Training**: binary cross-entropy, class weights for imbalance.
6. **Validation**: hold out historical shocks (e.g., 2021 semiconductor shortage) → test on 2022 events.
7. **Results**: AUC 0.78, identifies 80% of affected firms in top 20% risk scores.

## 15.12.10 Pitfalls

- **Incomplete graphs**: missing edges lead to underestimating contagion.
- **Static assumption**: networks change; temporal models needed for dynamic prediction.
- **Over-smoothing**: deep GNNs make all nodes similar; use residual connections, fewer layers.
- **Scalability**: billion-edge graphs need distributed training or sampling.
- **Interpretability**: GNNs are black boxes; use attention weights, gradient-based explanations.

## 15.12.11 References

- Kipf, T. N. and Welling, M. (2017), "Semi-Supervised Classification with Graph Convolutional Networks," *ICLR* — GCN.
- Hamilton, W. L. et al. (2017), "Inductive Representation Learning on Large Graphs," *NeurIPS* — GraphSAGE.
- Veličković, P. et al. (2018), "Graph Attention Networks," *ICLR* — GAT.
- Xu, K. et al. (2019), "How Powerful are Graph Neural Networks?," *ICLR* — GIN.
- Hu, Z. et al. (2020), "Heterogeneous Graph Transformer," *WWW* — HGT.
- Rossi, E. et al. (2020), "Temporal Graph Networks for Deep Learning on Dynamic Graphs," *ICML Workshop* — TGN.
- Battiston, S. et al. (2016), "Debtrank: Too Central to Fail?," *Scientific Reports* — systemic risk.
- Elliott, M. et al. (2014), "Financial Networks and Contagion," *Annual Review of Economics*.

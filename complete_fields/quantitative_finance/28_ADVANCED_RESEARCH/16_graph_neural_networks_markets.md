---
title: "16 — Graph Neural Networks for Financial Markets"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/16_graph_neural_networks_markets.md
document_type: document
last_reviewed: 2026-11-30
---
# 16 — Graph Neural Networks for Financial Markets

## 16.1 Why Graphs?

Financial markets are inherently **relational**: stocks are connected by supply chains, shared investors, common risk factors, and correlation structure. Traditional ML treats each asset independently — **graph neural networks (GNNs)** exploit the network structure to improve predictions.

The key insight: a stock's return depends not just on its own features but on the features and returns of its **neighbors** in the graph — suppliers, customers, competitors, and correlated assets.

## 16.2 Graph Construction

### 16.2.1 Types of financial graphs

- **Supply-chain graph:** edges between firms that are suppliers/customers (from SEC filings, FactSet Revere).
- **Correlation graph:** edges between assets with correlation above a threshold.
- **Shareholder graph:** edges between firms with common institutional investors.
- **Text-based graph:** edges from co-mentions in news, filings, or earnings calls.
- **Multi-layer graph:** combine multiple edge types with different weights.

### 16.2.2 Node and edge features

- **Node features:** returns, volatility, fundamentals, sentiment, macro exposures.
- **Edge features:** correlation, trade volume, textual similarity, supply-chain strength.
- **Temporal graphs:** edges evolve over time; use temporal GNNs.

## 16.3 GNN Architectures

### 16.3.1 Message passing

The core of GNNs is **message passing**: each node aggregates information from its neighbors:

$$h_v^{(k+1)} = \sigma\left(W \cdot \text{AGG}\left(\{h_u^{(k)} : u \in \mathcal{N}(v)\}\right)\right),$$

where $h_v^{(k)}$ is node $v$'s embedding at layer $k$, $\mathcal{N}(v)$ is its neighborhood, and AGG is an aggregation function (mean, sum, max, or attention).

### 16.3.2 Graph convolutional networks (GCN)

**GCN** (Kipf–Welling 2017) uses spectral graph convolutions:

$$H^{(k+1)} = \sigma\left(\tilde D^{-1/2} \tilde A \tilde D^{-1/2} H^{(k)} W^{(k)}\right),$$

where $\tilde A = A + I$ is the adjacency matrix with self-loops, $\tilde D$ is the degree matrix, and $W^{(k)}$ are learnable weights.

### 16.3.3 Graph attention networks (GAT)

**GAT** learns edge weights via attention:

$$\alpha_{vu} = \frac{\exp(\text{LeakyReLU}(a^T [Wh_v \| Wh_u]))}{\sum_{u' \in \mathcal{N}(v)} \exp(\text{LeakyReLU}(a^T [Wh_v \| Wh_{u'}]))},$$

allowing the model to weight neighbors differently — e.g., stronger supply-chain links get more weight.

### 16.3.4 Temporal GNNs

For time series, use **temporal GNNs** (TGN, DySAT) that update node embeddings as edges and features evolve — capturing dynamic relationships.

## 16.4 Financial Applications

### 16.4.1 Return prediction

GNNs predict stock returns by combining:
- Node features: technical indicators, fundamentals, sentiment.
- Graph structure: supply-chain, correlation, shareholder links.
- Temporal dynamics: how relationships evolve.

**Empirical results:** GNNs outperform linear models and MLPs on cross-sectional return prediction, especially for **small-cap and mid-cap stocks** where information diffuses slowly through networks.

### 16.4.2 Credit risk

GNNs model **contagion** in credit networks — how defaults propagate through interbank lending, trade credit, and supply chains. Used for:
- **Counterparty risk:** predict which counterparties are most exposed.
- **Systemic risk:** identify systemically important nodes.
- **Early warning:** predict defaults before they happen.

### 16.4.3 Fraud and anomaly detection

GNNs detect **unusual patterns** in transaction networks — money laundering, market manipulation, insider trading. The graph structure reveals coordinated behavior that point-wise models miss.

### 16.4.4 ESG and supply-chain risk

GNNs trace **supply-chain exposure** to ESG risks — e.g., which companies are exposed to deforestation, child labor, or sanctions through their suppliers.

## 16.5 Worked Example: Supply-Chain Return Prediction

**Setup:** predict next-day returns for S&P 500 stocks using a supply-chain graph.

**Graph:** nodes = stocks; edges = supplier-customer relationships from FactSet Revere (average degree ~5).

**Model:** 3-layer GAT with 64 hidden units; node features = 20 technical + 10 fundamental indicators; trained on 2015–2020, tested on 2021–2023.

**Results:**
- IC (information coefficient): 0.035 vs. 0.025 for linear model — **40% improvement**.
- Sharpe ratio: 1.8 vs. 1.2 — significant improvement.
- Largest gains for mid-cap stocks with sparse analyst coverage.

## 16.6 Limitations

1. **Graph construction:** the quality of the graph is critical; noisy or incomplete graphs hurt performance.
2. **Overfitting:** GNNs have many parameters; need regularization and careful validation.
3. **Interpretability:** GNN predictions are hard to explain; SHAP for GNNs is an active area.
4. **Computational cost:** large graphs require GPU and efficient implementations (PyTorch Geometric, DGL).
5. **Non-stationarity:** financial graphs evolve; need temporal models or frequent retraining.

## 16.7 References

- Kipf, T. N. and Welling, M. (2017), "Semi-Supervised Classification with Graph Convolutional Networks," *ICLR*.
- Veličković, P. et al. (2018), "Graph Attention Networks," *ICLR*.
- Battaglia, P. W. et al. (2018), "Relational Inductive Biases, Deep Learning, and Graph Networks," *arXiv*.
- Sawhney, R. et al. (2021), "Deep Attentive Learning for Stock Movement Prediction From Social Media Text and Company Correlations," *EMNLP*.
- Chen, Y. et al. (2021), "Graph Neural Network for Stock Movement Prediction," *IEEE TNNLS*.

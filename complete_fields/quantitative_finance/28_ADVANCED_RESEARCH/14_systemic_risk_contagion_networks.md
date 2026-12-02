---
title: "14 — Systemic Risk Networks, Financial Contagion, and Network Models of Crisis"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/14_systemic_risk_contagion_networks.md
document_type: document
last_reviewed: 2026-11-30
key_result: "there exists a **greatest clearing payment vector** $\\mathbf{p}^*$ that can be computed by iteration. Institutions with $p_i < 1$ are in default; their defaults reduce payments to others, causing cascades."
---
# 14 — Systemic Risk Networks, Financial Contagion, and Network Models of Crisis

## 14.1 Why Networks?

Financial systems are **networks**: banks lend to each other, insurers sell credit protection, firms borrow from banks, households borrow from banks, and derivatives link institutions bilaterally. A shock to one node propagates through the network — this is **contagion**.

Network models make contagion precise: they represent the financial system as a graph $G = (V, E)$ where nodes are institutions and edges are exposures (loans, derivatives, common asset holdings). The goal is to compute the probability and magnitude of cascades.

## 14.2 The Eisenberg–Noe Framework

The canonical model of **financial contagion** is Eisenberg–Noe (2001):

$$L = A \mathbf{p},$$

where $L$ is the vector of liabilities, $A$ is the matrix of mutual liabilities ($A_{ij}$ = liability of $i$ to $j$ as a fraction of $i$'s total liabilities), and $\mathbf{p}$ is the vector of payment fractions ($p_i$ = fraction of liabilities that institution $i$ pays).

The **clearing condition**:

$$p_i = \min\left\{1, \frac{a_i + \sum_j A_{ji} p_j}{l_i}\right\},$$

where $a_i$ is $i$'s external assets, $l_i$ is $i$'s total liabilities, and the sum is over payments received from other institutions.

**Key result:** there exists a **greatest clearing payment vector** $\mathbf{p}^*$ that can be computed by iteration. Institutions with $p_i < 1$ are in default; their defaults reduce payments to others, causing cascades.

### 14.2.1 Worked example

Three banks, each with $100$ external assets and liabilities:

- Bank 1 owes 50 to Bank 2, 50 to Bank 3.
- Bank 2 owes 50 to Bank 1, 50 to Bank 3.
- Bank 3 owes 50 to Bank 1, 50 to Bank 2.

If Bank 1 loses 60 of external assets, it can only pay 40 of its 100 liabilities — it pays 20 to Bank 2 and 20 to Bank 3 (pro-rata). Banks 2 and 3 receive only 20 each instead of 50 — they are short 30 each. If their external assets are insufficient, they default too — contagion.

## 14.3 Contagion Channels

### 14.3.1 Direct contagion (interbank exposures)

**Direct contagion** spreads through bilateral exposures: if Bank A defaults, Bank B loses on its loan to A, weakening B's balance sheet and potentially causing B to default.

**Empirical:** interbank networks are **sparse but highly connected** — a few large banks are hubs; most banks have few connections. This makes the system **robust to random failures** (most banks are small) but **vulnerable to targeted failures** (the hubs).

### 14.3.2 Indirect contagion (common asset holdings)

**Indirect contagion** spreads through **common asset holdings**: if many institutions hold the same asset (e.g., mortgage-backed securities), a decline in that asset's price hurts all of them simultaneously — a **fire sale** externality.

**Empirical:** the 2008 crisis was largely indirect contagion — banks held similar MBS, and when MBS prices fell, all banks were hurt simultaneously.

### 14.3.3 Liquidity contagion

**Liquidity contagion** spreads through **funding markets**: if Bank A cannot roll over its short-term debt, it must sell assets; the fire sale depresses prices, hurting Bank B which holds the same assets or lends to A.

**Empirical:** the 2008 crisis saw a **run on repo** — banks could not roll over repo financing, forcing fire sales.

### 14.3.4 Information contagion

**Information contagion** spreads through **signals**: if Bank A defaults, markets infer that Bank B may also be in trouble (because they are connected or similar), causing Bank B's funding costs to rise even if B is solvent.

## 14.4 Network Models of Systemic Risk

### 14.4.1 Gai–Kapadia model

Gai & Kapadia (2010) model contagion through a random network. Key results:

- **Connectivity matters:** more connections → more contagion, but also more diversification.
- **Heterogeneity matters:** hubs (large banks) are more important than the average bank.
- **Phase transition:** there is a critical connectivity level above which contagion cascades become large.

### 14.4.2 Acemoglu–Ozdaglar–Tahbaz-Salehi model

Acemoglu et al. (2015) show that **network structure determines contagion**:

- **Complete networks** (everyone connected to everyone) are fragile — a single shock spreads to all.
- **Core-periphery networks** (a core of highly connected banks, a periphery of less connected banks) are more robust — shocks are contained in the periphery.
- **Diversification vs. interconnectedness:** more diversification reduces contagion, but more interconnectedness increases it — the net effect depends on the network structure.

### 14.4.3 DebtRank

**DebtRank** (Battiston et al. 2012) measures the impact of a node's distress on the network. It is a linear approximation of contagion — fast to compute and intuitive.

## 14.5 Systemic Risk Measures

### 14.5.1 CoVaR, MES, SRISK

Covered in file 13 (macroprudential). These measures identify **systemically important institutions** — the hubs of the network.

### 14.5.2 Network-based measures

- **Eigenvector centrality:** measures a node's importance in the network.
- **Betweenness centrality:** measures how often a node lies on shortest paths between other nodes.
- **PageRank:** measures a node's importance based on the importance of its neighbors.

### 14.5.3 Contagion index

The **contagion index** measures the expected fraction of the network that defaults given a shock to one node. It is computed by simulating contagion cascades.

## 14.6 Policy Implications

### 14.6.1 Capital requirements

**Higher capital requirements** reduce contagion by increasing banks' ability to absorb losses. But they also reduce lending — a trade-off.

### 14.6.2 Resolution regimes

**Orderly resolution** (bail-in, living wills) can break contagion by preventing fire sales and panic. The **Dodd-Frank Act** and **Bank Recovery and Resolution Directive (BRRD)** create resolution regimes.

### 14.6.3 Central clearing

**Central counterparties (CCPs)** can reduce contagion by netting bilateral exposures and requiring margin. But they also concentrate risk — a CCP failure is a systemic event.

### 14.6.4 Macroprudential policy

**Macroprudential tools** (CCyB, LTV/DTI limits, stress tests) lean against the financial cycle and reduce systemic risk.

## 14.7 The 2008 Crisis as a Network Event

The 2008 crisis was a **network cascade**:

1. **Subprime mortgages** defaulted → MBS prices fell.
2. **Banks holding MBS** lost capital → lending contracted.
3. **Interbank lending froze** → liquidity crisis.
4. **Repo run** → fire sales → further price declines.
5. **Contagion** spread through the network → global crisis.

The network structure — core-periphery with a highly connected core of large banks — made the system fragile. The **Lehman bankruptcy** was the trigger; the **network cascade** was the mechanism.

## 14.8 References

- Eisenberg, L. and Noe, T. H. (2001), "Systemic Risk in Financial Systems," *Management Science* 47(2).
- Gai, P. and Kapadia, S. (2010), "Contagion in Financial Networks," *Proc. R. Soc. A* 466(2120).
- Acemoglu, D., Ozdaglar, A., and Tahbaz-Salehi, A. (2015), "Systemic Risk and Stability in Financial Networks," *AER* 105(2).
- Battiston, S. et al. (2012), "DebtRank: Too Central to Fail?" *Scientific Reports* 2.
- Haldane, A. G. and May, R. M. (2011), "Systemic Risk in Banking Ecosystems," *Nature* 469.
- Brunnermeier, M. K. and Pedersen, L. H. (2009), "Market Liquidity and Funding Liquidity," *RFS* 22(6).

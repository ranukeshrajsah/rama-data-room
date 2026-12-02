---
title: "27 — Causal Discovery in Financial Markets"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/28_ADVANCED_RESEARCH/27_causal_discovery_finance.md
document_type: document
last_reviewed: 2026-11-30
advantage: "makes minimal assumptions. **Disadvantage:** sensitive to test errors; output is a CPDAG, not a unique DAG."
---
# 27 — Causal Discovery in Financial Markets

## 27.1 From Prediction to Causation

Files 07 and 15 covered causal ML for treatment effects and conformal prediction. **Causal discovery** goes further: it learns the **causal graph** — which variables cause which — from observational data, without experimental intervention.

In finance, causal discovery answers questions like:
- Does credit growth cause asset prices, or vice versa?
- Does monetary policy cause inflation, or does inflation cause monetary policy?
- Which macro variables are drivers vs. symptoms of business cycles?

## 27.2 The Causal Discovery Problem

Given observational data $X = (X_1, ..., X_p)$, learn a **directed acyclic graph (DAG)** $G$ representing causal relationships. The DAG encodes:

- **Nodes:** variables (returns, rates, inflation, credit, etc.).
- **Edges:** directed causal relationships ($X_i \to X_j$ means $X_i$ causes $X_j$).
- **Acyclicity:** no feedback loops (though financial systems have feedback — handled via time-lagged variables).

### 27.2.1 The faithfulness assumption

Causal discovery assumes **faithfulness**: observed conditional independencies reflect true causal structure. If $X_i \perp X_j | X_k$, then $X_i$ and $X_j$ are d-separated in the DAG.

### 27.2.2 The Markov condition

The joint distribution factorizes according to the DAG:

$$P(X_1, ..., X_p) = \prod_i P(X_i | \text{Pa}(X_i)),$$

where $\text{Pa}(X_i)$ are the parents of $X_i$.

## 27.3 Algorithms

### 27.3.1 Constraint-based (PC algorithm)

The **PC algorithm** (Spirtes–Glymour–Scheines 2000):

1. Start with complete graph.
2. Test conditional independencies; remove edges for independent pairs.
3. Orient edges using v-structures and acyclicity.
4. Output CPDAG (completed partially directed acyclic graph).

**Advantage:** makes minimal assumptions. **Disadvantage:** sensitive to test errors; output is a CPDAG, not a unique DAG.

### 27.3.2 Score-based (GES, NOTEARS)

**GES (Greedy Equivalence Search):** searches over DAG space using a score (BIC, BDeu) — greedy forward/backward search.

**NOTEARS (Zheng et al. 2018):** continuous optimization — reformulate DAG constraint as $\text{tr}(e^{W \circ W}) - p = 0$ and optimize with gradient descent. Scalable to hundreds of variables.

### 27.3.3 Hybrid methods

Combine constraint-based and score-based approaches for robustness — e.g., use PC to restrict search space, then GES to score.

## 27.4 Financial Applications

### 27.4.1 Macro causal structure

Discover which macro variables are causal drivers:

- **Input:** GDP, inflation, unemployment, interest rates, credit, housing, equity prices (monthly, 1980–2023).
- **Output:** DAG showing e.g., interest rates → housing → GDP; credit → equity prices; inflation → interest rates.
- **Use:** identify leading indicators, understand transmission channels.

### 27.4.2 Lead-lag discovery

For pairs of assets, discover lead-lag relationships: does asset A lead asset B? Time-lagged causal discovery reveals which markets lead which — useful for pairs trading and statistical arbitrage.

### 27.4.3 Event causality

Discover causal relationships around events: does an FOMC announcement cause yield changes, or do yield changes anticipate FOMC? Event-study causal discovery separates announcement effects from anticipation effects.

## 27.5 Worked Example: Macro Causal Graph

**Data:** monthly US data 1980–2023 — GDP growth, CPI inflation, unemployment, fed funds rate, credit growth, housing starts, S&P 500 returns.

**Method:** NOTEARS with Lasso penalty; time-lagged variables (each variable at t, t-1, t-2).

**Resulting DAG (simplified):**
- Fed funds rate → housing starts (lag 6 months) → GDP (lag 12 months).
- Credit growth → S&P 500 (lag 1 month).
- Unemployment → CPI inflation (lag 3 months, negative).
- Housing starts → credit growth (lag 6 months).

**Interpretation:** monetary policy affects housing with a 6-month lag; housing affects GDP with a 12-month lag — consistent with "long and variable lags" (file 03). Credit leads equity by 1 month — a potential trading signal.

## 27.6 Limitations

1. **Observational data:** causal discovery assumes no unobserved confounders — hard to verify.
2. **Non-stationarity:** causal structure may change over time.
3. **Feedback loops:** financial systems have feedback; DAG assumption is violated — use time-lagged variables or SVAR.
4. **Sample size:** need large samples for reliable discovery.
5. **Interpretation:** discovered edges are statistical, not necessarily economically causal.

## 27.7 References

- Spirtes, P., Glymour, C., and Scheines, R. (2000), *Causation, Prediction, and Search*, MIT Press.
- Pearl, J. (2009), *Causality: Models, Reasoning, and Inference*, 2nd ed.
- Zheng, X. et al. (2018), "DAGs with NO TEARS: Continuous Optimization for Structure Learning," *NeurIPS*.
- Runge, J. et al. (2019), "Inferring Causation from Time Series in Earth System Sciences," *Nature Communications*.
- Peters, J., Janzing, D., and Schölkopf, B. (2017), *Elements of Causal Inference*, MIT Press.

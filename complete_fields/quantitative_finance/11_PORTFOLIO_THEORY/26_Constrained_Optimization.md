---
title: "34 — Portfolio Optimization Under Constraints"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/11_PORTFOLIO_THEORY/26_Constrained_Optimization.md
document_type: document
last_reviewed: 2026-11-30
---
# 34 — Portfolio Optimization Under Constraints

## 34.1 Constrained Portfolio Optimization

Real-world portfolio optimization must account for constraints that
reflect investor preferences, regulatory requirements, and practical
limitations. Constraints transform the unconstrained MVO problem into
a constrained optimization problem.

### 34.1.1 Weight constraints

- **Long-only**: $w_i \ge 0$; no short selling.
- **Weight bounds**: $w_{\min} \le w_i \le w_{\max}$; limit position
  sizes.
- **Sum-to-one**: $\mathbf{1}^\top\mathbf{w} = 1$; fully invested.

### 34.1.2 Turnover constraints

- **Max turnover**: $\|\mathbf{w} - \mathbf{w}_0\|_1 \le \tau$; limit
  trading costs.
- **Transaction cost budget**: limit total transaction costs.

### 34.1.3 Sector and industry constraints

- **Sector limits**: $\sum_{i \in \text{sector}} w_i \le s_{\max}$;
  limit sector concentration.
- **Industry limits**: limit exposure to specific industries.

### 34.1.4 Factor constraints

- **Factor exposure limits**: limit exposure to value, momentum,
  quality, low-vol, etc.
- **Factor neutrality**: require zero exposure to certain factors.

### 34.1.5 Tracking error constraints

- **TE limit**: $\text{TE} \le \text{TE}_{\max}$; limit deviation
  from benchmark.
- **Active share limit**: $\text{Active share} \le \text{AS}_{\max}$.

## 34.2 Implementation

### 34.2.1 Quadratic programming

Most constrained portfolio problems are quadratic programs (QP):
minimize $\mathbf{w}^\top\boldsymbol{\Sigma}\mathbf{w}$ subject to
linear constraints. QP solvers (e.g., CVXPY, quadprog) solve these
efficiently.

### 34.2.2 Second-order cone programming

For problems with norm constraints (e.g., tracking error), second-
order cone programming (SOCP) is more appropriate.

### 34.2.3 Mixed-integer programming

For problems with discrete constraints (e.g., minimum position sizes,
number of holdings), mixed-integer programming (MIP) is required;
MIP is computationally intensive.

## 34.3 References

- Markowitz, *Portfolio Selection*, Yale UP, 1959.
- Cornuejols & Tütüncü, *Optimization Methods in Finance*, Cambridge
  UP, 2007.
- Lobo, Fazel, Boyd, "Portfolio optimization with linear and convex
  constraints", *Annals of Operations Research* 152(1), 2007.

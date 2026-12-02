---
title: "Comparative Analysis — Position Sizing Shootout: Kelly Criterion vs Fractional Kelly vs Mean–Variance"
corpus_id: quantitative_finance
corpus_path: complete_fields/quantitative_finance/40_COMPARATIVE_ANALYSIS/11_POSITION_SIZING_SHOOTOUT.md
document_type: document
last_reviewed: 2026-11-30
status: "Deep (expanded)"
scope: "Head-to-head comparison of position sizing / portfolio allocation methods: full Kelly criterion, fractional Kelly, mean–variance optimization, and risk-parity approaches for maximizing long-run growth vs controlling risk."
---
# Comparative Analysis — Position Sizing Shootout: Kelly Criterion vs Fractional Kelly vs Mean–Variance

**Status:** Deep (expanded)
**Scope:** Head-to-head comparison of position sizing / portfolio allocation methods: full Kelly criterion, fractional Kelly, mean–variance optimization, and risk-parity approaches for maximizing long-run growth vs controlling risk.

---

## 1. Theoretical Foundations

| Dimension | Kelly Criterion | Fractional Kelly | Mean–Variance | Risk Parity / HRP |
|-----------|-----------------|------------------|---------------|-------------------|
| Objective | Maximize log growth | Maximize log growth (scaled) | Maximize Sharpe / utility | Equal risk contribution |
| Risk aversion | Implicit (log utility) | Implicit + scaling | Explicit (risk aversion $\gamma$) | Implicit |
| Leverage | Allows >1 (leverage) | Reduced leverage | Limited by constraints | Limited |
| Estimation sensitivity | High (needs accurate edge) | Moderate | High (needs mean/cov) | Moderate |
| Drawdown | Can be severe | Controlled | Controlled | Controlled |
| Long-run focus | Yes (asymptotic) | Yes | No (single period) | No |

**Key distinction:** Kelly maximizes long-run geometric growth rate; mean–variance maximizes single-period utility; fractional Kelly trades growth for reduced volatility/drawdown; risk parity ignores returns and focuses on risk budgeting.

---

## 2. Kelly Criterion

### 2.1 Continuous-Time Kelly

For a portfolio with expected return $\mu$ and variance $\sigma^2$, the Kelly-optimal fraction of wealth invested is

$$f^* = \frac{\mu}{\sigma^2}.$$

For multiple assets:

$$\mathbf{f}^* = \Sigma^{-1} \boldsymbol{\mu},$$

where $\Sigma$ is the covariance matrix and $\boldsymbol{\mu}$ is the vector of expected excess returns.

### 2.2 Properties

- **Maximizes long-run growth rate:** $g(f) = f\mu - \frac{1}{2}f^2\sigma^2$ is maximized at $f^*$.
- **Allows leverage:** $f^* > 1$ when $\mu/\sigma^2 > 1$ — Kelly bets more than 100% of wealth.
- **High sensitivity:** small errors in $\mu$ or $\sigma$ lead to large deviations from optimal $f^*$.
- **Drawdown risk:** Kelly can produce severe drawdowns (50%+) even when optimal.

### 2.3 Discrete-Time Kelly

For a bet with win probability $p$, win amount $b$, loss amount 1:

$$f^* = \frac{bp - q}{b} = p - \frac{q}{b},$$

where $q = 1-p$. For continuous returns, the continuous approximation above is standard.

---

## 3. Fractional Kelly

### 3.1 Method

Scale the Kelly fraction by a factor $\lambda \in (0,1]$:

$$f_{\lambda} = \lambda f^*.$$

### 3.2 Properties

- **Reduced volatility:** $\lambda = 0.5$ (half-Kelly) reduces volatility by ~50% while retaining ~75% of growth rate.
- **Reduced drawdown:** half-Kelly has much smaller drawdowns than full Kelly.
- **Robustness:** less sensitive to estimation error in $\mu$, $\sigma$.
- **Optimal $\lambda$:** depends on risk aversion and estimation uncertainty — typically $\lambda = 0.25$–0.5 in practice.

### 3.3 Empirical Performance

- **Half-Kelly** is the most common choice — balances growth and risk.
- **Quarter-Kelly** for very uncertain estimates or high risk aversion.
- **Full Kelly** only when edge is very certain and risk tolerance is high.

---

## 4. Mean–Variance Optimization

### 4.1 Method

Maximize expected utility:

$$\max_w \left\{ w^\top \mu - \frac{\gamma}{2} w^\top \Sigma w \right\},$$

or equivalently maximize Sharpe ratio $\frac{w^\top \mu}{\sqrt{w^\top \Sigma w}}$ subject to constraints.

### 4.2 Properties

- **Explicit risk aversion:** $\gamma$ controls risk tolerance.
- **Single-period:** doesn't account for long-run growth or compounding.
- **Estimation sensitivity:** highly sensitive to $\mu$ and $\Sigma$ estimates — small errors → extreme weights.
- **Constraints:** typically constrained to $w_i \ge 0$, $\sum w_i = 1$ (no leverage).

### 4.3 Relation to Kelly

For $\gamma = 1$ (log utility) and no constraints, mean–variance coincides with Kelly. For $\gamma > 1$, mean–variance is more conservative than Kelly.

---

## 5. Risk Parity / HRP

### 5.1 Method

Allocate capital so each asset contributes equally to portfolio risk:

$$w_i (\Sigma w)_i = w_j (\Sigma w)_j \ \forall i,j.$$

Or use HRP (hierarchical clustering + recursive bisection) for robust allocation.

### 5.2 Properties

- **Ignores expected returns:** pure risk budgeting.
- **Robust:** doesn't require return forecasts.
- **Diversified:** naturally diversifies across uncorrelated assets.
- **Low growth:** doesn't maximize growth — may underperform Kelly/mean–variance when returns are predictable.

---

## 6. Empirical Evidence

| Finding | Evidence | Source |
|---------|----------|--------|
| Kelly maximizes long-run growth | Mathematical proof | Kelly (1956), Breiman (1961) |
| Full Kelly has high drawdowns | 50%+ drawdowns common | Thorp (2006) |
| Half-Kelly retains ~75% growth | Growth-variance trade-off | MacLean, Thorp, Ziemba (2011) |
| Mean-variance sensitive to estimation | Small errors → extreme weights | Michaud (1989) |
| Risk parity robust but low growth | Doesn't use return info | Qian (2005) |
| Fractional Kelly preferred in practice | Balances growth and risk | Practitioner consensus |

---

## 7. Regime Dependence

| Regime | Best method | Why |
|--------|-------------|-----|
| High-confidence edge, high risk tolerance | Full Kelly | Maximizes growth |
| Moderate confidence, moderate risk | Half-Kelly | Balances growth and risk |
| Low confidence, high risk aversion | Quarter-Kelly or mean-variance | Conservative |
| No return forecasts | Risk parity / HRP | Doesn't need returns |
| Single-period optimization | Mean-variance | Appropriate horizon |
| Long-run growth focus | Kelly / fractional Kelly | Asymptotic optimality |
| Estimation uncertainty | Fractional Kelly / risk parity | Robust to errors |

---

## 8. Recommendation Matrix

| Use case | Primary choice | Fallback | Avoid |
|----------|---------------|----------|-------|
| High-confidence edge, leverage allowed | Full Kelly | Half-Kelly | Mean-variance (too conservative) |
| Moderate edge, moderate risk | Half-Kelly | Quarter-Kelly | Full Kelly (too risky) |
| Uncertain edge, high risk aversion | Quarter-Kelly | Mean-variance | Full Kelly |
| No return forecasts | Risk parity / HRP | Equal weight | Kelly (needs returns) |
| Single-period allocation | Mean-variance | Risk parity | Kelly (long-run focus) |
| Long-run growth maximization | Kelly / fractional Kelly | Mean-variance | Risk parity (low growth) |
| Estimation uncertainty | Fractional Kelly | Risk parity | Full Kelly |
| Drawdown control | Fractional Kelly | Mean-variance | Full Kelly |

**Bottom line:** use fractional Kelly (typically half or quarter) for position sizing when edge estimates are uncertain; mean-variance for single-period allocation with explicit risk aversion; risk parity/HRP when return forecasts are unreliable; full Kelly only when edge is very certain and risk tolerance is high.

**Canonical references:** Kelly (1956) "A New Interpretation of Information Rate"; Breiman (1961) "Optimal Gambling Systems for Favorable Games"; Thorp (2006) "The Kelly Criterion in Blackjack, Sports Betting, and the Stock Market"; MacLean, Thorp, Ziemba (2011) *The Kelly Capital Growth Investment Criterion*; Michaud (1989) "The Markowitz Optimization Enigma"; Qian (2005) "Risk Parity Portfolios".
